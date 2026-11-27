# Replicação do QAssist (INF2005, PUC-Rio, 2026.2)

Edson Moraes e Paloma Sette. Disciplina INF2005 (AI for Software Engineering), Profa. Juliana.

Estudo original: Ezzini, Abualhaija, Arora e Sabetzadeh. *AI-based Question Answering Assistance for Analyzing Natural-language Requirements*. ICSE 2023. Artefato dos autores: https://github.com/ezzini/QAssist (licença MIT).

## O que estamos replicando

O QAssist responde perguntas sobre documentos de requisitos em duas partes: um buscador escolhe as passagens mais relevantes e um leitor (ALBERT) grifa a resposta dentro delas. A replicação troca o leitor por um LLM e faz duas perguntas:

- **RQ1.** Em que medida LLM + RAG (as 3 passagens do reordenador) melhora a qualidade da resposta em relação ao LLM com o documento inteiro no prompt?
- **RQ2.** Qual a relação custo-benefício das duas formas (tokens, latência, custo por resposta correta)?

O plano completo está em [docs/plano_de_replicacao.md](docs/plano_de_replicacao.md).

## Situação em 27/11/2026

| Condição | Situação |
|---|---|
| LLM sem contexto (teste de contaminação) | Rodada nas 387 perguntas. Ver [results/etapa1_sem_contexto](results/etapa1_sem_contexto/README.md) |
| LLM com o documento inteiro | A fazer |
| LLM + RAG (top-3 do reordenador) | A fazer |
| Com e sem a base externa (Wikipédia) | A fazer |
| ALBERT no mesmo top-3 (referência) | A fazer |
| Juiz (LLM-as-a-judge) e kappa | Notebook escrito, falta rubrica final e rotulagem |

A lista do que falta, com responsáveis, está em [docs/pendencias.md](docs/pendencias.md).

## Estrutura

```
data/        dados de entrada (REQuestA) e instruções para os arquivos grandes
docs/        plano, pendências e diferenças entre artigo e artefato
notebooks/   notebooks do Colab (os do Edson estão em notebooks/edson)
prompts/     prompt único, versionado
results/     saídas das rodadas, uma pasta por condição
src/         código compartilhado (por enquanto, as métricas)
```

## Como rodar o que já existe

```
pip install -r requirements.txt
python src/metrics.py results/etapa1_sem_contexto/evaluation_pairs.csv
```

Os notebooks em `notebooks/edson` rodam no Google Colab e precisam da chave `GEMINI_API_KEY` nos Secrets do Colab. Nenhuma chave fica no repositório.
