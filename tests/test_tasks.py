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
