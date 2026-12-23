# Scoring AI-generated SQL

![Scoring AI-generated SQL](cover.png)

Can a scorer tell a correct query from one that happens to give the right number?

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

The method is in `src/sqlbench/core.py`, with a short note on each function. The tests in `tests/` check it against small cases worked out by hand and against cases that should fail.

## Limits

Five tasks show the method. A benchmark used to compare models would need many more.

All data is simulated. This repository contains no employer or customer data.
