import pytest

from tasklist import TaskList


def test_clear_removes_all_pending_tasks():
    tasks = TaskList()
    tasks.add("a")
    tasks.add("b")
    tasks.clear()
    assert tasks.pending() == []


def test_clear_removes_done_tasks():
    tasks = TaskList()
    tasks.add("a")
    tasks.complete("a")
    tasks.clear()
    with pytest.raises(KeyError):
        tasks.remove("a")


def test_clear_on_empty_list_is_a_no_op():
    tasks = TaskList()
    tasks.clear()
    assert tasks.pending() == []


def test_tasks_can_be_added_after_clear():
    tasks = TaskList()
    tasks.add("old")
    tasks.clear()
    tasks.add("new")
    assert [t.title for t in tasks.pending()] == ["new"]
