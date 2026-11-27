# Stage 1: LLM with no context

Run by Edson on 26 Nov 2026 with `notebooks/generate_answers.ipynb`: model `gemini-3.1-flash-lite`, temperature 0, the 387 REQuestA questions, no passage in the prompt. The output is `evaluation_pairs.csv`.

In our plan this condition is the contamination check. It shows what the model answers from memory. The notebook calls this stage `calibration`.

The column names and the stage label in the file were renamed to English after the run (`etapa` = `calibracao` became `stage` = `calibration`). Questions and answers are untouched.

## Metrics

Produced with `python src/metrics.py results/stage1_no_context/evaluation_pairs.csv`.

| Origin | n | Exact (%) | F1 | Reference recall (%) | Reference contained (%) | Words in the answer | Words in the reference |
|---|---|---|---|---|---|---|---|
| SRS | 189 | 0 | 3.3 | 54.9 | 18.0 | 347 | 11 |
| Wikipedia | 198 | 0 | 5.9 | 61.7 | 3.5 | 389 | 20 |
| All | 387 | 0 | 4.6 | 58.4 | 10.6 | 368 | 15 |

## Reading the numbers

- Answers average 368 words and references 15. F1 is close to zero because of length, not necessarily because of content. The prompt has to ask for the shortest span before the other conditions are run.
- High recall (58%) with low F1 points the same way: many reference words show up somewhere in a text 25 times longer.
- Without context the model reads acronyms in their most common sense. For "What is the focus of research in CWE?" it answered about Common Weakness Enumeration. The reference is about collaborative working environments.
