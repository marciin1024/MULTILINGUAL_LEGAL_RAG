# Multilingual Legal RAG Benchmark (PL/EN/IT): what actually moves quality

> **Not legal advice.** This repository, its dataset and its demo are a research
> benchmark. Nothing here is a legal interpretation of the EU AI Act.

**The question this project answers:** for multilingual legal question answering
over the EU AI Act, which choice moves quality most — the retriever (BM25, dense,
hybrid), a reranker, the chunking, letting the model follow cross-references with
a tool, or the language of the question?

_Status: phase 0 (setup). Results will appear here once they are produced by
scripts in this repository._

## Quick start

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync            # installs Python 3.11 and all dependencies from uv.lock
uv run pytest      # runs the test suite
```

## Repository layout

```
src/aiact/     Python package (ingestion, retrieval, generation, evaluation)
config/        YAML configuration: every path, model name and seed
tests/         unit tests
NOTES.md       decision log
```

## Licence and sources

- Code: MIT (see `LICENSE`).
- EU AI Act texts: Regulation (EU) 2024/1689, © European Union, reused under
  Commission Decision 2011/833/EU. Source and version details: `data/SOURCES.md`
  (added in phase 1).
