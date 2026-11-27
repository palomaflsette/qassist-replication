# Etapa 1: LLM sem contexto

Rodada pelo Edson em 26/11/2026 com `notebooks/edson/gerar_pares_avaliacao.ipynb`: modelo `gemini-3.1-flash-lite`, temperatura 0, as 387 perguntas do REQuestA, sem nenhuma passagem no prompt. Saída em `evaluation_pairs.csv`.

No plano, essa condição é o teste de contaminação: mede o que o modelo responde de memória.

## Métricas

Geradas com `python src/metrics.py results/etapa1_sem_contexto/evaluation_pairs.csv`.

| Origem | n | Exata (%) | F1 | Recall da referência (%) | Referência contida (%) | Palavras na resposta | Palavras na referência |
|---|---|---|---|---|---|---|---|
| SRS | 189 | 0 | 3,3 | 54,9 | 18,0 | 347 | 11 |
| Wikipédia | 198 | 0 | 5,9 | 61,7 | 3,5 | 389 | 20 |
| Todas | 387 | 0 | 4,6 | 58,4 | 10,6 | 368 | 15 |

## Leitura

- As respostas têm em média 368 palavras e as referências, 15. O F1 fica perto de zero pelo tamanho, e não necessariamente pelo conteúdo. Antes de rodar as outras condições, o prompt precisa pedir o trecho mais curto.
- O recall alto (58%) com F1 baixo confirma isso: boa parte das palavras da referência aparece em algum lugar de um texto 25 vezes maior.
- Sem contexto, o modelo interpreta siglas pelo sentido mais comum. Em "What is the focus of research in CWE?", respondeu sobre Common Weakness Enumeration; a referência trata de collaborative working environment.
