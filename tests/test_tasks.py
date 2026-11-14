import pytest

from tasklist import TaskList


def test_add_and_pending():
    tasks = TaskList()
    tasks.add("write tests")
    assert [t.title for t in tasks.pending()] == ["write tests"]


def test_complete_removes_from_pending():
    tasks = TaskList()
    tasks.add("a")
    tasks.complete("a")
    assert tasks.pending() == []


def test_complete_unknown_raises():
    with pytest.raises(KeyError):
        TaskList().complete("missing")


def test_default_priority():
    tasks = TaskList()
    task = tasks.add("default")
    assert task.priority == 2


def test_custom_priority():
    tasks = TaskList()
    task1 = tasks.add("high", priority=1)
    task2 = tasks.add("low", priority=3)
    assert task1.priority == 1
    assert task2.priority == 3


@pytest.mark.parametrize("invalid_priority", [0, 4, -1, 10])
def test_invalid_priority_raises_value_error(invalid_priority):
    tasks = TaskList()
    with pytest.raises(ValueError):
        tasks.add("bad", priority=invalid_priority)


def test_pending_ordering_by_priority_and_addition_order():
    tasks = TaskList()
    tasks.add("medium 1", priority=2)
    tasks.add("high 1", priority=1)
    tasks.add("low 1", priority=3)
    tasks.add("high 2", priority=1)
    tasks.add("medium 2", priority=2)

    pending = tasks.pending()
    assert [t.title for t in pending] == [
        "high 1",
        "high 2",
        "medium 1",
        "medium 2",
        "low 1",
    ]
