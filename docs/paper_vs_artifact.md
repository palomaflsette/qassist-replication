# Differences between the paper and its artifact

Read from the authors' repository (https://github.com/ezzini/QAssist), in `IR_notebook.ipynb` and `MRC_notebook.ipynb`.

## How the reader was evaluated

The paper describes the reader receiving the passages selected by the passage retriever, that is, the reranker's top 3. `MRC_notebook.ipynb` does something else:

1. `gt.json` is built from the gold passage (`C`) of each question. It keeps 374 of the 387 questions, because 13 answers do not appear verbatim in their passage.
2. `gt.json` is the only thing indexed in Elasticsearch. The search pool contains gold passages only, not whole documents.
3. The retriever there is Haystack's BM25 over that pool, not the reranker evaluated in RQ1.
4. The metrics come from two paths. `eval_on_file` runs the reader straight on the gold passage, which gives the top-n accuracy. `pipeline.eval` runs BM25 plus the reader, with `add_isolated_node_eval=True`.

So the reader's numbers do not come from the end-to-end pipeline with the reranker's top 3. They come from the reader on the gold passage, or on BM25 over a pool made only of gold passages.

Still to check in Haystack 1.5: whether `calculate_metrics()` defaults to the integrated mode, and whether the `Reader` table mixes rows from the integrated and isolated modes.

## Other differences

- **Model.** The paper names ALBERT-large v1.0. The code loads `ahotrod/albert_xxlargev1_squad2_512`.
- **Semantic accuracy.** The paper describes a 0.5 threshold on similarity. The function the code calls (`similarityAccuracyV2`) takes the mean of the spaCy similarities. A thresholded version exists in the notebook but is not the one used.
- **Environment.** The paper names Python 3.7.13. `requirements.txt` installs torch wheels built for Python 3.8.
- **Haystack.** `requirements.txt` pins a Haystack commit, and the run needs a local Elasticsearch 7.9.2 server.

## Data layout (`GTv6`)

One row per question. The columns the notebooks use are `Doc` (document), `Q` (question), `A` (answer), `C` (gold passage), `CS` (all passages of the document), `dom` (domain) and `P` (Wikipedia page). This was checked on a sample of the converted file. The full file still needs a pass.
