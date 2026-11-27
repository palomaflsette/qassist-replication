# Dados

- `REQuestACSV.csv`: o REQuestA em CSV (separador `;`, codificação cp1252), com 387 pares de pergunta e resposta. Colunas: `Id`, `Source`, `Text Passage`, `Question`, `Answer`. Em `Source`, "SRS" marca as 189 perguntas de documentos de requisitos; Aerospace, Defence e Security marcam as 198 perguntas da Wikipédia.

Arquivos grandes, que não entram no repositório:

- `GTv6.obj` e `dexV2.zip`: dados originais dos autores, em https://github.com/ezzini/QAssist. São pickles do pandas 1.3.5 (Python 3.7/3.8).
- `GTv6.parquet.as.json` e `dexV2.parquet.as.json`: as conversões feitas pelo Edson, na pasta "QAssist Replication" do Drive.

O `GTv6` é o arquivo que tem o documento de cada pergunta (`Doc`) e todas as passagens do documento (`CS`). O CSV não tem essa informação.
