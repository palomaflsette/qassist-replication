# Replication plan

Approved at the planning presentation on 13 Nov 2026, with the additions Prof. Juliana asked for.

## Motivation

The paper is from 2023, before LLMs were in wide use. Today the largest requirements document in the dataset fits in a model's context window. The question becomes whether retrieving passages is still worth it.

## Research questions

- **RQ1.** How much does LLM + RAG improve answer quality over an LLM that receives the whole document in the prompt?
- **RQ2.** How does the cost of RAG compare with the cost of sending the whole document? This mirrors RQ3 of the paper.

## Conditions

| Condition | Context the model receives | Role |
|---|---|---|
| No context | None | Contamination check, not a baseline |
| Whole document | Every passage of the question's document | The "LLM alone" side of RQ1 |
| RAG top 3 | The 3 passages from the paper's reranker | The "LLM + RAG" side of RQ1 |
| With and without the external base | The conditions above, without and with the Wikipedia article | Shows how much the model already knows |
| ALBERT on the top 3 | The same 3 passages | Reference that ties the replication to the paper |

## Decisions

- One retriever: the reranker (BM25 followed by a cross-encoder), the best one in the paper.
- One generator LLM, temperature 0, with the model name and date recorded.
- One zero-shot prompt, the same in every condition. Only the context block changes. The answer is requested as the shortest span.
- The paper's metrics plus an LLM judge, calibrated on a sample that the two of us label independently, with Cohen's kappa.
- Manual validation: a random sample plus the cases where the metric and the judge disagree, starting with the condition without the external base.
- Results reported separately for SRS questions and Wikipedia questions.
- Our reproduced reranker is 7 points below the paper, so we also report results on the questions where the top 3 contains the gold passage.
- RQ2: input and output tokens, latency and cost per correct answer, per condition.

## Out of scope

Other retrievers, GraphRAG, comparing several LLMs, abstention tests, few-shot, chain-of-thought and self-consistency. The last three are left as future work, also because they raise the token count a lot.
