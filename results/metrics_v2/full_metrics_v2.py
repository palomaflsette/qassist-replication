"""Per-answer metrics, judge labels and cost for every condition of the QAssist replication.

Usage (from the repository root):
    python results/metrics_v2/full_metrics_v2.py .

Inputs:
    results/conditions/evaluation_pairs_no_context.csv      C0, prompt v2 (220 of 387 questions so far)
    results/conditions/evaluation_pairs_rag_top3.csv        C1, reranker top 3
    results/conditions/evaluation_pairs_whole_document.csv  C2, whole document
    results/judge/judgments_claude-opus-5-5.csv             judge labels for all conditions, and the
                                                            answers of C3, C4 and the first-prompt C0
    src/metrics.py                                          exact match, token F1, containment

Outputs, written next to this script:
    per_answer_metrics_v2.csv  one row per condition and question
    summary_metrics_v2.csv     one row per condition

Token counts, latency and cost exist only for C0, C1 and C2, because the raw files of C3 and C4
are not in this repository. When they are added, put them in RAW below.
"""
import os
import sys

import pandas as pd

BASE = sys.argv[1] if len(sys.argv) > 1 else "."
sys.path.insert(0, os.path.join(BASE, "src"))
from metrics import score  # noqa: E402

RESULTS = os.path.join(BASE, "results", "conditions")
JUDGE = os.path.join(BASE, "results", "judge")
OUT = os.path.dirname(os.path.abspath(__file__))

PRICE_IN, PRICE_OUT = 0.25, 1.50  # USD per 1M tokens, gemini-3.1-flash-lite, same as run_conditions.ipynb
RAW = {
    "C0_no_context": "evaluation_pairs_no_context.csv",
    "C1_rerank_top3": "evaluation_pairs_rag_top3.csv",
    "C2_whole_document": "evaluation_pairs_whole_document.csv",
}
KEY = ["pergunta", "resposta_especialista"]  # same key the judge notebook uses

judge = pd.read_csv(os.path.join(JUDGE, "judgments_claude-opus-5-5.csv"))
assert not judge.duplicated(["condition"] + KEY).any()

parts = []
for cond, jg in judge.groupby("condition"):
    jg = jg.rename(columns={"label": "judge_label"})
    if cond in RAW:
        raw = pd.read_csv(os.path.join(RESULTS, RAW[cond]))
        raw = raw.drop_duplicates(KEY)
        df = raw.merge(jg[KEY + ["judge_label", "answer_truncated"]], on=KEY, how="left")
        df["condition"] = cond
        df["cost_usd"] = (df["prompt_tokens"] * PRICE_IN + df["output_tokens"] * PRICE_OUT) / 1e6
    else:
        df = jg.copy()
    parts.append(df)

data = pd.concat(parts, ignore_index=True)
data = score(data, "resposta_modelo", "resposta_especialista")
data["origin"] = data["source"].map(lambda s: "SRS" if str(s) == "SRS" else "Wikipedia")

cols = ["condition", "id_requisito", "origin", "source", "pergunta", "resposta_especialista",
        "resposta_modelo", "exact", "f1", "ref_recall", "ref_contained", "answer_words", "ref_words",
        "judge_label", "answer_truncated", "prompt_tokens", "output_tokens", "latency_seconds",
        "cost_usd", "gold_in_top3"]
data[[c for c in cols if c in data.columns]].to_csv(
    os.path.join(OUT, "per_answer_metrics_v2.csv"), index=False)

rows = []
for cond, g in data.groupby("condition"):
    full = (g["judge_label"] == "FULLY_ALIGNED").sum()
    full_or_partial = g["judge_label"].isin(["FULLY_ALIGNED", "PARTIALLY_ALIGNED"]).sum()
    f1_hits = (g["f1"] >= 0.5).sum()
    r = {
        "condition": cond, "n": len(g),
        "exact_pct": g["exact"].mean() * 100, "f1_pct": g["f1"].mean() * 100,
        "contained_pct": g["ref_contained"].mean() * 100,
        "judge_fully_pct": full / len(g) * 100,
        "judge_fully_or_partially_pct": full_or_partial / len(g) * 100,
        "f1_at_least_0_5_pct": f1_hits / len(g) * 100,
        "judge_truncated": int(g["answer_truncated"].fillna(False).sum()),
    }
    if g["cost_usd"].notna().all():
        total = g["cost_usd"].sum()
        r.update({
            "prompt_tokens_mean": g["prompt_tokens"].mean(),
            "output_tokens_mean": g["output_tokens"].mean(),
            "latency_median_s": g["latency_seconds"].median(),
            "usd_per_1k_answers": total / len(g) * 1000,
            "usd_per_1k_correct_judge_fully": total / full * 1000,
            "usd_per_1k_correct_judge_fully_or_partially": total / full_or_partial * 1000,
            "usd_per_1k_correct_f1_0_5": total / f1_hits * 1000,
        })
    rows.append(r)

summary = pd.DataFrame(rows).round(3)
summary.to_csv(os.path.join(OUT, "summary_metrics_v2.csv"), index=False)
print(summary.T.to_string())
