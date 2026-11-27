# Open tasks (27 Nov 2026, after the checkpoint with Prof. Juliana)

Course deadlines: paper by the end of 4 Dec, peer review from 5 to 8 Dec, final submission on 11 Dec. The final presentation is likely to be on Monday 14 Dec, online, still to be confirmed with the class.

## Done so far

- Reproduction of the paper's retrieval notebook (Edson). The reranker reached 83.0% recall@3, against 90.1% in the paper.
- Stage 1 run on all 387 questions (Edson): the LLM with no context, Gemini `gemini-3.1-flash-lite`, temperature 0.
- Judge notebook with Cohen's kappa (Edson). Written, still to be tested with real labels.
- Contexts for the two main conditions (Paloma), with `notebooks/prepare_contexts.ipynb`. For each of the 387 questions the file `contexts.jsonl` holds the whole document and the reranker's top 3 passages.
- Token-level metrics and a first look at stage 1: `src/metrics.py` and `results/stage1_no_context`.

## What the contexts run showed

| Origin | Questions | Gold passage in the top 3 | Paper |
|---|---|---|---|
| SRS | 189 | 86.8% | 90.1% |
| Wikipedia | 198 | 94.9% | 96.5% |
| All | 387 | 91.0% | |

- This is our own implementation of the reranker (BM25 picks 10 candidates, then the `ms-marco-MiniLM-L-12-v2` cross-encoder). It is not the same run as the 83.0% above, which came from the authors' notebook. We still have to understand the difference before choosing which number goes in the paper.
- 22 of the 25 misses on SRS questions happen before the reranker: the gold passage is not among the 10 BM25 candidates. With 10 candidates the ceiling is 88.4% on SRS. A run with more candidates is a cheap next test.
- The top 3 has 441 words on average and the whole document 9,057, about 20 times more (29 times on SRS questions). These are words, not measured tokens.
- The largest SRS has about 25,500 words, so every document fits in the model's context window.
- For the 198 Wikipedia questions, the document in the authors' data is the Wikipedia article (94 different articles), not the SRS. This follows the paper's design, which answers from both sources.

## What stage 1 showed

Without context the model writes 368 words on average against 15 in the reference, so exact match is 0% and F1 is 4.6. The prompt has to ask for a short, objective answer before the other conditions are run. Details in `results/stage1_no_context`.

## Agreed at the checkpoint

- One retriever only, the reranker. No comparison between retrievers.
- LLM as a judge with three categories, checked against our own labels with Cohen's kappa. One kappa only, the weighted one, since the categories are ordered. G-Eval was mentioned by Prof. Juliana and stays as possible future work.
- The judge will be a different, stronger model than the generator, on the same platform.
- **Requested by Prof. Juliana:** take a small sample of the answers with very low metrics and check by hand whether the answer is wrong or the metric failed. This has to appear in the analysis and in the conclusions.

## Still open

- How many answers to label for the judge. The plan said about 60 and we are considering fewer because of the deadline. The low-metric sample above can be part of the labelled set.
- Whether "with and without the external knowledge base" is still a separate condition. At the checkpoint the concern behind it turned out to be the manual check of low-metric answers. To confirm with Prof. Juliana.
- Final wording of the prompt. A proposal is in `prompts/v1_zero_shot.txt`.
- What counts as a partial match for generated text.
- Whether to report SRS and Wikipedia questions separately. The split is already in `contexts.jsonl`.

## Next steps

| Who | Task | Target date |
|---|---|---|
| Edson | Generation notebook reading `contexts.jsonl` with the single prompt | |
| Edson | Tokens and latency recorded on every call | |
| Edson | Run whole document and RAG top 3 on Gemini | |
| Paloma | Paper: structure, introduction and related work (QAR-23) | 1 Dec |
| Paloma | Judge rubric and semantic metric (QAR-19) | 30 Nov |
| Paloma | ALBERT on the same top 3, last in the queue, dropped if time runs out | 30 Nov |
| Both | Label the sample for the judge, each one separately (QAR-21) | 2 Dec |
| Both | Manual check of the low-metric answers | 3 Dec |
| Paloma | Method and results sections (QAR-24, QAR-25) | 4 Dec |
| Both | Update Jira and share the board with Prof. Juliana | 27 Nov |
