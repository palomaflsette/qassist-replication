# Diferenças entre o artigo e o artefato

Lidas no repositório dos autores (https://github.com/ezzini/QAssist), nos notebooks `IR_notebook.ipynb` e `MRC_notebook.ipynb`.

## Como o leitor foi avaliado

O artigo descreve o leitor recebendo as passagens escolhidas pelo buscador de passagens (top-3 do reordenador). No `MRC_notebook.ipynb` não é isso que acontece:

1. O arquivo `gt.json` é montado com a passagem correta (`C`) de cada pergunta. Ficam 374 das 387 perguntas, porque 13 respostas não aparecem literalmente na passagem.
2. Esse `gt.json` é a única coisa indexada no Elasticsearch. O acervo de busca tem só passagens-gabarito, e não os documentos inteiros.
3. O buscador usado ali é um BM25 do Haystack sobre esse acervo, e não o reordenador avaliado na RQ1.
4. As métricas saem de dois caminhos: `eval_on_file` roda o leitor direto sobre a passagem correta (de onde vem a acurácia top-n), e `pipeline.eval` roda BM25 mais leitor, com `add_isolated_node_eval=True`.

Conclusão: os números do leitor não vêm do pipeline de ponta a ponta com o top-3 do reordenador. Vêm do leitor sobre a passagem correta ou sobre um BM25 num acervo só de passagens corretas.

A conferir no Haystack 1.5: se `calculate_metrics()` usa o modo integrado por padrão e se a tabela `Reader` mistura linhas dos modos integrado e isolado.

## Outras diferenças

- **Modelo.** O artigo cita ALBERT-large v1.0. O código carrega `ahotrod/albert_xxlargev1_squad2_512`.
- **Acurácia semântica.** O artigo descreve um limiar de 0,5 sobre a similaridade. A função chamada no código (`similarityAccuracyV2`) calcula a média das similaridades do spaCy. A versão com limiar existe no notebook, mas não é a usada.
- **Ambiente.** O artigo cita Python 3.7.13. O `requirements.txt` usa pacotes do torch para Python 3.8.
- **Haystack.** O `requirements.txt` fixa um commit do Haystack, e a execução depende de um servidor Elasticsearch 7.9.2 local.

## Estrutura dos dados (`GTv6`)

Pelo uso no `IR_notebook.ipynb`, a tabela tem uma linha por pergunta, com as colunas `Doc` (documento), `Q` (pergunta), `A` (resposta), `C` (passagem correta), `CS` (todas as passagens do documento), `dom` (domínio) e `P` (artigo da Wikipédia). A conferir abrindo o arquivo.
