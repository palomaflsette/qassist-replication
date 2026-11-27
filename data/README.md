# Data

`REQuestACSV.csv` is REQuestA as a CSV file (separator `;`, encoding cp1252), with 387 question and answer pairs. Its columns are `Id`, `Source`, `Text Passage`, `Question` and `Answer`. In `Source`, "SRS" marks the 189 questions taken from requirements documents. Aerospace, Defence and Security mark the 198 questions taken from Wikipedia.

Large files that are not in the repository:

- `GTv6.obj` and `dexV2.zip` are the authors' original data, at https://github.com/ezzini/QAssist. They are pandas 1.3.5 pickles (Python 3.7 or 3.8).
- `GTv6.parquet.as.json` and `dexV2.parquet.as.json` are Edson's conversions, in the "QAssist Replication" folder on Drive. Each line is one JSON record.

`GTv6` is the file that has the document of each question (`Doc`) and every passage of that document (`CS`). The CSV does not carry this.
