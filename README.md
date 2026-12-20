# Named Entity Recognition with NLTK

A minimal named entity recognition pipeline using NLTK's classic chunk-based NER.

## What it does

Takes a sentence and extracts named entities — people, organisations and geopolitical entities — through the standard three-stage NLTK pipeline:

```
word_tokenize  →  pos_tag  →  ne_chunk
```

Given:

> "Barack Obama was the 44th President of the United States and he lives in Washington."

it produces a parse tree tagging `Barack Obama` as a PERSON and `United States` / `Washington` as GPEs.

## Setup

```bash
pip install nltk
```

Download the required NLTK corpora on first run:

```python
import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
nltk.download('maxent_ne_chunker')
nltk.download('words')
```

## Running it

```bash
python main.py
```

## Notes

`ne_chunk` returns an `nltk.Tree`. Iterate over subtrees with a `label()` to pull out individual entities programmatically.
