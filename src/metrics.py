"""Métricas para comparar respostas geradas com as respostas de referência do REQuestA.

Uso:
    python src/metrics.py results/etapa1_sem_contexto/evaluation_pairs.csv

Normalização e F1 seguem o script oficial do SQuAD (minúsculas, sem pontuação,
sem artigos). É a versão 0: a acurácia semântica do artigo (spaCy, limiar 0,5)
ainda não está aqui, ver docs/pendencias.md.
"""
import argparse
import collections
import re
import string

import pandas as pd

_ARTICLES = re.compile(r"\b(a|an|the)\b")
_PUNCT = set(string.punctuation) | set("“”‘’–—")


def normalize(text) -> str:
    text = "" if text is None else str(text).lower()
    text = "".join(ch if ch not in _PUNCT else " " for ch in text)
    text = _ARTICLES.sub(" ", text)
    return " ".join(text.split())


def exact_match(pred, ref) -> float:
    return float(normalize(pred) == normalize(ref))


def token_f1(pred, ref) -> float:
    p, r = normalize(pred).split(), normalize(ref).split()
    if not p or not r:
        return float(p == r)
    common = collections.Counter(p) & collections.Counter(r)
    n = sum(common.values())
    if n == 0:
        return 0.0
    precision, recall = n / len(p), n / len(r)
    return 2 * precision * recall / (precision + recall)


def token_recall(pred, ref) -> float:
    """Fração das palavras da referência que aparecem na resposta."""
    p, r = normalize(pred).split(), normalize(ref).split()
    if not r:
        return 0.0
    common = collections.Counter(p) & collections.Counter(r)
    return sum(common.values()) / len(r)


def contains_ref(pred, ref) -> float:
    """1 se a referência inteira aparece dentro da resposta."""
    r = normalize(ref)
    return float(bool(r) and r in normalize(pred))


def score_frame(df, pred="resposta_modelo", ref="resposta_especialista") -> pd.DataFrame:
    out = df.copy()
    out["palavras_resposta"] = out[pred].map(lambda s: len(str(s).split()))
    out["palavras_referencia"] = out[ref].map(lambda s: len(str(s).split()))
    out["exata"] = [exact_match(a, b) for a, b in zip(out[pred], out[ref])]
    out["f1"] = [token_f1(a, b) for a, b in zip(out[pred], out[ref])]
    out["recall_ref"] = [token_recall(a, b) for a, b in zip(out[pred], out[ref])]
    out["contem_ref"] = [contains_ref(a, b) for a, b in zip(out[pred], out[ref])]
    return out


def summarize(scored, group=None) -> pd.DataFrame:
    cols = ["exata", "f1", "recall_ref", "contem_ref", "palavras_resposta", "palavras_referencia"]
    if group is None:
        res = scored[cols].mean().to_frame().T
        res.insert(0, "n", len(scored))
        res.insert(0, "grupo", "todas")
        return res
    res = scored.groupby(group)[cols].mean()
    res.insert(0, "n", scored.groupby(group).size())
    return res.reset_index().rename(columns={group: "grupo"})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--pred", default="resposta_modelo")
    ap.add_argument("--ref", default="resposta_especialista")
    ap.add_argument("--source", default="source")
    args = ap.parse_args()

    df = pd.read_csv(args.csv)
    scored = score_frame(df, args.pred, args.ref)
    # No REQuestA, Source = "SRS" para perguntas do documento; o resto é o domínio da Wikipédia.
    scored["origem"] = scored[args.source].map(lambda s: "SRS" if str(s) == "SRS" else "Wikipedia")
    table = pd.concat([summarize(scored, "origem"), summarize(scored)], ignore_index=True)
    for c in ["exata", "f1", "recall_ref", "contem_ref"]:
        table[c] = (table[c] * 100).round(1)
    table["palavras_resposta"] = table["palavras_resposta"].round(0).astype(int)
    table["palavras_referencia"] = table["palavras_referencia"].round(0).astype(int)
    print(table.to_markdown(index=False))


if __name__ == "__main__":
    main()
