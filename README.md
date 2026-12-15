<!-- Information classification (ISO/IEC 27001) Public. Academic work for INF2005, PUC-Rio. -->

# QAssist replication

Course project for INF2005 (AI for Software Engineering) at PUC-Rio, 2026.2, by Edson Moraes and Paloma Sette.

We replicate *AI-based Question Answering Assistance for Analyzing Natural-language Requirements* (Ezzini, Abualhaija, Arora and Sabetzadeh, ICSE 2023). The authors' artifact is at https://github.com/ezzini/QAssist, under the MIT license, and the REQuestA questions in `data/` come from it.

QAssist answers questions about requirements documents in two steps. A retriever picks the most relevant passages, then a reader model (ALBERT) extracts the answer from them. We replace the reader with an LLM (`gemini-3.1-flash-lite`, temperature 0) and compare how much context it needs.

- **RQ1.** How does answer quality change between no context, the top 3 reranked passages, the whole document and the external domain corpus?
- **RQ2.** What does each option cost in tokens, latency and cost per correct answer?

## Conditions

| Id | Context given to the model | Prompt | Questions |
|---|---|---|---|
| C0 | None | First prompt (all 387) and prompt v2 (220 so far) | 387 |
| C1 | Top 3 passages from BM25 (10 candidates) reranked by `ms-marco-MiniLM-L-12-v2` | v2 | 387 |
| C2 | Whole SRS, or the whole Wikipedia article for Wikipedia questions | v2 | 387 |
| C3 | BM25 top 10 over the SRS plus the domain corpus | different from v2 | 387 |
| C4 | Whole SRS plus the domain corpus | different from v2 | 387 |

C3 and C4 ran with a prompt different from the one used in C1 and C2, so their gap to C1 cannot be attributed to the domain corpus alone.

## Results

| Condition | Exact match | F1 | Judge, fully aligned | US$ per 1,000 questions | US$ per 1,000 correct answers |
|---|---|---|---|---|---|
| C0, first prompt | 0.5 | 23.3 | 9.0 | 0.08 | 0.86 |
| C1 | 20.2 | 62.4 | 80.9 | 0.21 | 0.25 |
| C2 | 20.2 | 63.0 | 82.4 | 3.08 | 3.73 |
| C3 | 12.1 | 55.9 | 73.1 | 5.33 | 7.29 |
| C4 | 12.9 | 55.7 | 74.7 | 16.56 to 162.82 | 22.18 to 218.03 |

Quality values are percentages over the 387 questions. A correct answer is one the judge labels fully aligned. Costs use list prices (US$0.25 per million input tokens and US$1.50 per million output tokens). The C4 range goes from all input at the cached price to all input at the full price, because the run did not record how many tokens came from the cache. The costs of C0 (first prompt), C3 and C4 come from the run logs and not from files in this repository.

## Repository layout

```
data/                   REQuestA questions and contexts.jsonl (top 3 passages and whole document for each question)
docs/                   replication plan and differences between the paper and its artifact (written on 27 Nov 2026)
notebooks/              prepare_contexts (retrieval and reranking), run_conditions (generation), judge_claude (LLM judge)
prompts/                prompt_v2.txt (generation) and judge_prompt_v1.txt (judge)
results/conditions/     raw answers of C0 (prompt v2), C1 and C2, with tokens and latency per call
results/judge/          judge labels for every answer of every condition, including C3 and C4
results/metrics_v2/     metrics script, per-answer metrics and summary per condition
results/stage1_no_context/  first C0 run (first prompt)
src/                    exact match, token F1 and containment
```

## Reproducing the metrics

```
pip install -r requirements.txt
python results/metrics_v2/full_metrics_v2.py .
```

The script rebuilds `per_answer_metrics_v2.csv` and `summary_metrics_v2.csv` from the raw answers and the judge labels.

## Judge

The judge is Claude Opus 5.5 (`claude-opus-5-5`), run on 3 and 4 December 2026 with the rubric in `prompts/judge_prompt_v1.txt`. It receives the question, the source passage, the reference answer and the candidate answer. It does not see the condition or the metrics. Answers longer than 300 words are cut before judging, which happened to 3 answers, all in C4.

The judge was not validated against human labels. We planned to annotate 40 answers with two people and compute weighted kappa, but the annotation was not done, so the judge labels are a second signal next to the lexical metrics and not ground truth.

## Known gaps

- The raw files of C3 and C4, with tokens and latency per call, are not in this repository. Their answers and judge labels are in `results/judge/` and `results/metrics_v2/`.
- C0 with prompt v2 covers 220 of the 387 questions.
- Each condition ran once.

The notebooks ran on Google Colab and read the API keys from Colab secrets. No key is stored in this repository.
