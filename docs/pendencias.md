# Pendências da replicação (27/11/2026)

Prazos da disciplina: experimentos e escrita até 04/12, revisão em pares de 05 a 08/12, entrega final em 11/12, apresentação em 14/12.

## Já feito

- Reprodução do notebook de busca do artigo (Edson): reordenador com 83,0% de recall@3 contra 90,1% no artigo.
- Notebook de geração no Colab (Edson): Gemini `gemini-3.1-flash-lite`, temperatura 0, prompts em inglês.
- Etapa 1 rodada nas 387 perguntas (Edson): LLM sem nenhum contexto. No plano, essa é a condição de teste de contaminação.
- Notebook do juiz com kappa de Cohen (Edson): escrito, ainda sem rótulos humanos para rodar.
- Dados dos autores convertidos para JSON e REQuestA em CSV (Edson).
- Métricas por tokens e análise da etapa 1: `src/metrics.py` e `results/etapa1_sem_contexto`.

## O que a etapa 1 mostrou

| Origem da pergunta | n | Exata | F1 | Referência contida na resposta | Palavras na resposta | Palavras na referência |
|---|---|---|---|---|---|---|
| SRS | 189 | 0% | 3,3 | 18,0% | 347 | 11 |
| Wikipédia | 198 | 0% | 5,9 | 3,5% | 389 | 20 |
| Todas | 387 | 0% | 4,6 | 10,6% | 368 | 15 |

Duas conclusões:

1. O prompt atual pede texto aberto e o modelo escreve em média 368 palavras, contra 15 da referência. Com respostas assim, as métricas do artigo não medem nada. O prompt precisa pedir o trecho mais curto, como combinado com a Profa. Juliana.
2. Sem contexto, o modelo responde com segurança e erra. Exemplo: para "What is the focus of research in CWE?", ele respondeu sobre *Common Weakness Enumeration*; a referência fala de *collaborative working environment*.

## O que falta para o experimento bater com o plano

1. **Prompt único e curto.** Hoje cada condição tem um prompt diferente. Proposta em `prompts/v1_zero_shot.txt`.
2. **Documento inteiro.** O `REQuestACSV.csv` não diz de qual documento cada pergunta veio (a coluna `Source` só traz "SRS" ou o domínio). O dado original (`GTv6`) tem as colunas `Doc` e `CS`, e `CS` guarda todas as passagens do documento. O contexto de documento inteiro sai daí.
3. **RAG com o reordenador.** Hoje a busca é TF-IDF sobre as 387 passagens-gabarito. O plano pede o reordenador do artigo (BM25 seguido do cross-encoder `ms-marco-MiniLM-L-12-v2`) sobre as passagens do documento, com o top-3 de cada pergunta salvo em arquivo.
4. **Tokens e latência por chamada.** Sem isso não há RQ2.
5. **Com e sem a base externa.** Condição pedida pela Profa. Juliana.
6. **Métricas.** Exata e F1 já estão em `src/metrics.py`. Falta a semântica (spaCy, limiar 0,5). A "parcial" do artigo compara a posição do trecho extraído, o que não existe em texto gerado: precisa de uma definição nossa.
7. **Juiz.** Rubrica adaptada a respostas curtas, modelo do juiz definido e rotulagem dupla de cerca de 60 respostas.
8. **ALBERT como referência**, pelo pipeline do Hugging Face, no mesmo top-3.
9. **Rodadas completas, análise e artigo.**

## Tarefas da Paloma, em ordem

| # | Tarefa | Jira | Prazo sugerido |
|---|---|---|---|
| 1 | Criar o repositório e subir este esqueleto | | 27/11, antes da daily |
| 2 | Fechar o prompt único com o Edson | | 27/11 |
| 3 | Contexto de documento inteiro e top-3 do reordenador, em arquivos que o notebook do Edson só lê | QAR-15 | 29/11 |
| 4 | ALBERT pelo Hugging Face (fecha a A7 e entrega a referência) | A7 | 30/11 |
| 5 | Rubrica do juiz e métrica semântica | QAR-19 | 30/11 |
| 6 | Estrutura no Overleaf, introdução e trabalhos relacionados | QAR-23 | 01/12 |
| 7 | Rotulagem dupla de cerca de 60 respostas, junto com o Edson | QAR-21 | 02/12 |
| 8 | Seção de método e de resultados do artigo | QAR-24, QAR-25 | 04/12 |

## Decisões para fechar com o Edson

- Modelo gerador (`gemini-3.1-flash-lite`?) e modelo do juiz. Usar o mesmo modelo para gerar e julgar enviesa o juiz a favor das próprias respostas.
- Quem prepara os contextos (item 3) e quem roda as condições no Gemini.
- Texto final do prompt.
- Definição de acerto parcial para texto gerado.
- Os nove tickets sem responsável no Jira (QAR-15, 18, 20, 21, 22, 24, 25, 26 e 27).
