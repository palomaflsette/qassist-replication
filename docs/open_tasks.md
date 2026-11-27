# Open tasks (27 Nov 2026)

Course deadlines: experiments and writing by 4 Dec, peer review from 5 to 8 Dec, final submission on 11 Dec, final presentation on 14 Dec.

## Done so far

- Reproduction of the paper's retrieval notebook (Edson). The reranker reached 83.0% recall@3, against 90.1% in the paper.
- Generation notebook on Colab (Edson): Gemini `gemini-3.1-flash-lite`, temperature 0, prompts in English.
- Stage 1 run on all 387 questions (Edson): the LLM with no context at all. In our plan this is the contamination check.
- Judge notebook with Cohen's kappa (Edson). It is written but cannot run yet, because there are no human labels.
- Authors' data converted to JSON, and REQuestA exported to CSV (Edson).
- Token-level metrics and a first look at stage 1: `src/metrics.py` and `results/stage1_no_context`.

## What stage 1 showed

| Question origin | n | Exact | F1 | Reference contained in the answer | Words in the answer | Words in the reference |
|---|---|---|---|---|---|---|
| SRS | 189 | 0% | 3.3 | 18.0% | 347 | 11 |
| Wikipedia | 198 | 0% | 5.9 | 3.5% | 389 | 20 |
| All | 387 | 0% | 4.6 | 10.6% | 368 | 15 |

Two things follow from this:

1. The current prompt asks for open text and the model writes 368 words on average, while the reference has 15. With answers this long the paper's metrics measure nothing. The prompt has to ask for the shortest span, as agreed with Prof. Juliana.
2. Without context the model answers with confidence and gets it wrong. Asked "What is the focus of research in CWE?", it wrote about Common Weakness Enumeration. The reference is about collaborative working environments.

## What is missing before the experiment matches the plan

1. **One short prompt.** Each condition has its own prompt today. A proposal is in `prompts/v1_zero_shot.txt`.
2. **Whole document.** `REQuestACSV.csv` does not say which document a question came from. Its `Source` column only holds "SRS" or the domain. The original data (`GTv6`) has `Doc` and `CS`, and `CS` holds every passage of the document. The whole-document context comes from there.
3. **RAG with the reranker.** Retrieval is currently TF-IDF over the 387 gold passages. The plan calls for the paper's reranker (BM25 followed by the `ms-marco-MiniLM-L-12-v2` cross-encoder) over the passages of the document, with the top 3 per question saved to a file.
4. **Tokens and latency per call.** Without them there is no RQ2.
5. **With and without the external knowledge base.** Requested by Prof. Juliana.
6. **Metrics.** Exact match and F1 are in `src/metrics.py`. Semantic accuracy (spaCy, threshold 0.5) is missing. The paper's partial match compares the position of the extracted span, which does not exist for generated text, so we need our own definition.
7. **Judge.** A rubric that fits short answers, a decision on the judge model, and double labelling of about 60 answers. The draft instruction in `notebooks/judge_kappa.ipynb` and its three labels (`FULLY_ALIGNED`, `PARTIALLY_ALIGNED`, `DIVERGENT`) were translated from Portuguese on 27 Nov. Nothing had been judged with the Portuguese version.
8. **ALBERT as the reference**, through the Hugging Face pipeline, on the same top 3.
9. **Full runs, analysis and the paper.**

## Paloma's tasks, in order

| # | Task | Jira | Target date |
|---|---|---|---|
| 1 | Create the repository and push this structure | | 27 Nov |
| 2 | Agree on the single prompt with Edson | | 27 Nov |
| 3 | Whole-document context and reranker top 3, saved to files the generation notebook only has to read | QAR-15 | 29 Nov |
| 4 | ALBERT through Hugging Face (closes the reproduction and gives the reference) | A7 | 30 Nov |
| 5 | Judge rubric and semantic metric | QAR-19 | 30 Nov |
| 6 | Overleaf structure, introduction and related work | QAR-23 | 1 Dec |
| 7 | Double labelling of about 60 answers, with Edson | QAR-21 | 2 Dec |
| 8 | Method and results sections of the paper | QAR-24, QAR-25 | 4 Dec |

## To settle with Edson

- Generator model (`gemini-3.1-flash-lite`?) and judge model. A judge that is the same model as the generator may favour its own answers.
- Who prepares the contexts (item 3) and who runs the conditions on Gemini.
- Final wording of the prompt.
- What counts as a partial match for generated text.
- The nine Jira tickets with no assignee (QAR-15, 18, 20, 21, 22, 24, 25, 26 and 27).
