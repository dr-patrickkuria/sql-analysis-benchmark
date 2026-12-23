# Scoring AI-generated SQL

![Scoring AI-generated SQL](cover.png)

Can a scorer tell a correct query from one that happens to give the right number?

## Why it matters

A query can return the right number for the wrong reason. If a benchmark checks only the data an author can see, that query passes. This matters when AI systems write the SQL and people trust the result.

## Result

Checking answers on visible data caught 7 of 9 planted errors. Adding a dataset the author never sees caught all 9, and still accepted 5 of 5 correct queries written a different way.

| Planted errors caught | |
|---|---|
| Visible and unseen data | 9 of 9 |
| Visible data only | 7 of 9 |

## Run it

```bash
pip install -e ".[test]"
pytest
python run.py
```

`run.py` repeats the experiment with a fixed seed and writes `results.json`.

## How it works

1. Write five questions about customers, payments and contacts, with answers worked out by hand.
2. Give each question a reference query and a correct query written a different way.
3. Plant nine faulty queries with real mistakes: duplicate joins, future information, wrong denominators and counted reversals.
4. Score every query on visible data and on a second dataset the author never sees.

## Where it could be used

- Testing SQL written by AI models
- Checking analyst queries in training or hiring
- A pattern for building larger benchmarks

## What is in the repository

| File | Purpose |
|---|---|
| `src/sqlbench/core.py` | The method and the experiment |
| `tests/` | Small cases worked out by hand, and cases that should fail |
| `run.py` | Repeats the experiment with a fixed seed |
| `results.json` | The figures reported above |
| `CITATION.cff` | How to cite this work |

## Limits

Five tasks show the method. A benchmark used to compare models would need many more.

All data is simulated. This repository contains no employer or customer data.

## Author

Dr. Patrick Kuria, data scientist and researcher. [Portfolio](https://dr-patrickkuria.github.io)
