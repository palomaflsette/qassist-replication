"""Token-level metrics for generated answers against the REQuestA references.

Usage: python src/metrics.py results/stage1_no_context/evaluation_pairs.csv
"""
import argparse
import collections
import re
import string

import pandas as pd

ARTICLES = re.compile(r"\b(a|an|the)\b")
PUNCT = set(string.punctuation) | set("\u201c\u201d\u2018\u2019\u2013\u2014")
METRICS = ["exact", "f1", "ref_recall", "ref_contained"]
LENGTHS = ["answer_words", "ref_words"]


def normalize(text):
    # Same normalization as the SQuAD evaluation script.
    text = "" if text is None else str(text).lower()
    text = "".join(" " if ch in PUNCT else ch for ch in text)
    text = ARTICLES.sub(" ", text)
    return " ".join(text.split())


def _overlap(pred, ref):
    p, r = normalize(pred).split(), normalize(ref).split()
    common = sum((collections.Counter(p) & collections.Counter(r)).values())
    return p, r, common


def exact_match(pred, ref):
    return float(normalize(pred) == normalize(ref))


def token_f1(pred, ref):
    p, r, common = _overlap(pred, ref)
    if not p or not r:
        return float(p == r)
    if common == 0:
        return 0.0
    precision, recall = common / len(p), common / len(r)
    return 2 * precision * recall / (precision + recall)


def reference_recall(pred, ref):
    _, r, common = _overlap(pred, ref)
    return common / len(r) if r else 0.0


def contains_reference(pred, ref):
    r = normalize(ref)
    return float(bool(r) and r in normalize(pred))


def score(df, pred, ref):
    out = df.copy()
    pairs = list(zip(out[pred], out[ref]))
    out["exact"] = [exact_match(a, b) for a, b in pairs]
    out["f1"] = [token_f1(a, b) for a, b in pairs]
    out["ref_recall"] = [reference_recall(a, b) for a, b in pairs]
    out["ref_contained"] = [contains_reference(a, b) for a, b in pairs]
    out["answer_words"] = out[pred].map(lambda s: len(str(s).split()))
    out["ref_words"] = out[ref].map(lambda s: len(str(s).split()))
    return out


def summarize(scored, by):
    table = scored.groupby(by)[METRICS + LENGTHS].mean()
    table.insert(0, "n", scored.groupby(by).size())
    overall = scored[METRICS + LENGTHS].mean().to_frame().T
    overall.insert(0, "n", len(scored))
    overall.index = ["all"]
    table = pd.concat([table, overall])
    table.index.name = by
    table[METRICS] = (table[METRICS] * 100).round(1)
    table[LENGTHS] = table[LENGTHS].round(0).astype(int)
    return table.reset_index()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--pred", default="model_answer")
    ap.add_argument("--ref", default="expert_answer")
    ap.add_argument("--source", default="source")
    args = ap.parse_args()

    scored = score(pd.read_csv(args.csv), args.pred, args.ref)
    # REQuestA marks SRS questions with Source == "SRS". Any other value is a Wikipedia domain.
    scored["origin"] = scored[args.source].map(lambda s: "SRS" if str(s) == "SRS" else "Wikipedia")
    print(summarize(scored, "origin").to_markdown(index=False))


if __name__ == "__main__":
    main()
