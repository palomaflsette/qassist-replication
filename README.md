# QAssist replication

Course project for INF2005 (AI for Software Engineering) at PUC-Rio, 2026.2, by Edson Moraes and Paloma Sette.

We replicate *AI-based Question Answering Assistance for Analyzing Natural-language Requirements* (Ezzini, Abualhaija, Arora and Sabetzadeh, ICSE 2023). The authors' artifact is at https://github.com/ezzini/QAssist, under the MIT license.

## What changes in the replication

QAssist answers questions about requirements documents in two steps. A retriever picks the most relevant passages, then a reader model (ALBERT) highlights the answer inside them. We replace the reader with an LLM and ask two questions:

- **RQ1.** How much does LLM + RAG (the top 3 passages from the reranker) improve answer quality over an LLM that receives the whole document in the prompt?
- **RQ2.** What does each option cost in tokens, latency and cost per correct answer?

The full plan is in [docs/replication_plan.md](docs/replication_plan.md).

## Status on 27 Nov 2026

| Condition | Status |
|---|---|
| LLM with no context (contamination check) | Run on all 387 questions. See [results/stage1_no_context](results/stage1_no_context/README.md) |
| LLM with the whole document | Context ready for all 387 questions. Generation to do |
| LLM + RAG (reranker top 3) | Context ready for all 387 questions. Generation to do |
| With and without the external knowledge base (Wikipedia) | To do |
| ALBERT on the same top 3 (reference) | To do |
| LLM judge and Cohen's kappa | Notebook written. Final rubric and human labels missing |

What is still missing, and who is doing what, is in [docs/open_tasks.md](docs/open_tasks.md).

## Layout

```
data/        input data (REQuestA) and notes on the large files
docs/        plan, open tasks, and differences between the paper and its artifact
notebooks/   Colab notebooks
prompts/     the single prompt, versioned
results/     one folder per run
src/         shared code (only the metrics so far)
```

## Running what exists

```
pip install -r requirements.txt
python src/metrics.py results/stage1_no_context/evaluation_pairs.csv
```

The notebooks were written by Edson and run on Google Colab. They read the Gemini key from the Colab secret `GEMINI_API_KEY`. No key is stored in this repository.

Their text and variable names were translated to English on 27 Nov. The logic and the generation prompts are the same as before. The translated versions were checked locally with a fake Gemini client and still need a first run on Colab.
