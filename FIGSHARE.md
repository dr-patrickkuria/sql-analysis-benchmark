# Figshare entry

Copy these into the Figshare form.

**Title:** Scoring AI-generated SQL: Python code and simulated experiment

**Item type:** Software

**Authors:** Patrick Kuria

**Categories (choose the closest):** Data engineering and data science; Statistical data science

**Keywords:** benchmark, sql, llm evaluation, evaluation, testing, python, simulated data

**Licence:** MIT

**Description:**

Can a scorer tell a correct query from one that happens to give the right number? This item contains a tested Python implementation and a repeatable experiment that answers the question on simulated data.

Checking answers on visible data caught 7 of 9 planted errors. Adding a dataset the author never sees caught all 9, and still accepted 5 of 5 correct queries written a different way.

Limitation: Five tasks show the method. A benchmark used to compare models would need many more.

Contents: source code in src, tests in tests, run.py to repeat the experiment with a fixed seed, results.json with the reported figures, and cover.png. Requires Python 3.10 or later; the packages needed are listed in pyproject.toml. All data is simulated, and no employer or customer data is included.

**Files:** upload cover.png and a zip of this repository.
