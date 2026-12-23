import pytest
from sqlbench.core import TASKS, VISIBLE, answer, load, score


@pytest.mark.parametrize("task", TASKS)
def test_reference_matches_hand_calculated_answer(task):
    assert answer(load(VISIBLE), TASKS[task]["reference"]) == pytest.approx(TASKS[task]["answer"])


@pytest.mark.parametrize("task", TASKS)
def test_a_different_correct_query_is_accepted(task):
    assert score(task, TASKS[task]["alternative"])


@pytest.mark.parametrize("task,name", [(t, n) for t in TASKS for n in TASKS[t]["faulty"]])
def test_every_planted_error_is_caught(task, name):
    assert not score(task, TASKS[task]["faulty"][name])


def test_invalid_or_writing_sql_fails():
    assert not score("net_revenue", "SELEC nothing")
    assert not score("net_revenue", "DELETE FROM payments")
