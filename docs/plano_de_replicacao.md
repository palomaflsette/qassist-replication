# Plano de replicação

Aprovado na apresentação de planejamento de 13/11/2026, com os acréscimos da Profa. Juliana.

## Motivação

O artigo é de 2023, antes da adoção ampla de LLMs. Hoje o maior documento de requisitos do conjunto cabe inteiro na janela de contexto de um modelo. A pergunta passa a ser se ainda compensa buscar passagens.

## Perguntas de pesquisa

- **RQ1.** Em que medida LLM + RAG melhora a qualidade da resposta em relação ao LLM com o documento inteiro no prompt?
- **RQ2.** Qual a relação custo-benefício do RAG em comparação com o documento inteiro? Espelha a RQ3 do artigo.

## Condições

| Condição | Contexto que o modelo recebe | Papel |
|---|---|---|
| Sem contexto | Nenhum | Teste de contaminação, não é baseline |
| Documento inteiro | Todas as passagens do documento da pergunta | Lado "LLM sozinho" da RQ1 |
| RAG top-3 | As 3 passagens do reordenador do artigo | Lado "LLM + RAG" da RQ1 |
| Com e sem base externa | As condições acima, sem e com o artigo da Wikipédia | Mede o quanto o modelo já sabe de cor |
| ALBERT no top-3 | As mesmas 3 passagens | Referência que liga a replicação ao artigo |

## Decisões

- Um único buscador: o reordenador (BM25 seguido de cross-encoder), o melhor do artigo.
- Um único LLM gerador, temperatura 0, modelo e data registrados.
- Um único prompt zero-shot, igual em todas as condições. Só o bloco de contexto muda. A resposta é pedida como o trecho mais curto.
- Métricas do artigo mais um juiz (LLM-as-a-judge), calibrado com uma amostra rotulada de forma independente pelos dois, com kappa de Cohen.
- Validação manual: amostra sorteada mais os casos em que métrica e juiz discordam, com prioridade para a condição sem a base externa.
- Resultados separados por perguntas do SRS e da Wikipédia.
- Como o reordenador reproduzido ficou 7 pontos abaixo do artigo, reportar também o resultado nas perguntas em que o top-3 trouxe a passagem correta.
- RQ2: tokens de entrada e de saída, latência e custo por resposta correta, por condição.

## Fora do escopo

Outros buscadores, GraphRAG, comparação entre vários LLMs, teste de abstenção, few-shot, chain-of-thought e self-consistency. Os três últimos ficam como trabalho futuro, também porque aumentam muito o número de tokens.
