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


def test_default_priority_is_two():
    tasks = TaskList()
    assert tasks.add("a").priority == 2


def test_add_sets_priority():
    tasks = TaskList()
    assert tasks.add("a", priority=1).priority == 1
    assert tasks.add("b", priority=3).priority == 3


@pytest.mark.parametrize("priority", [0, 4, -1, 10])
def test_add_rejects_priority_outside_range(priority):
    tasks = TaskList()
    with pytest.raises(ValueError):
        tasks.add("a", priority=priority)
    assert tasks.pending() == []


def test_pending_orders_by_priority_then_insertion():
    tasks = TaskList()
    tasks.add("low-first", priority=3)
    tasks.add("normal", priority=2)
    tasks.add("high", priority=1)
    tasks.add("normal-later", priority=2)
    tasks.add("high-later", priority=1)
    assert [t.title for t in tasks.pending()] == [
        "high",
        "high-later",
        "normal",
        "normal-later",
        "low-first",
    ]


def test_pending_ordering_ignores_done_tasks():
    tasks = TaskList()
    tasks.add("high", priority=1)
    tasks.add("normal", priority=2)
    tasks.complete("high")
    assert [t.title for t in tasks.pending()] == ["normal"]


def test_remove_deletes_task():
    tasks = TaskList()
    tasks.add("a")
    tasks.add("b")
    tasks.remove("a")
    assert [t.title for t in tasks.pending()] == ["b"]


def test_remove_deletes_only_first_matching_title():
    tasks = TaskList()
    tasks.add("dup", priority=1)
    tasks.add("dup", priority=3)
    tasks.remove("dup")
    assert [t.priority for t in tasks.pending()] == [3]


def test_remove_unknown_raises():
    with pytest.raises(KeyError):
        TaskList().remove("missing")


def test_remove_done_task():
    tasks = TaskList()
    tasks.add("a")
    tasks.complete("a")
    tasks.remove("a")
    with pytest.raises(KeyError):
        tasks.remove("a")


def test_str_of_task_is_its_title():
    tasks = TaskList()
    assert str(tasks.add("write tests")) == "write tests"


def test_complete_ignores_case():
    tasks = TaskList()
    tasks.add("buy milk")
    tasks.complete("Buy milk")
    assert tasks.pending() == []


def test_complete_ignores_case_in_both_directions():
    tasks = TaskList()
    tasks.add("BUY MILK")
    tasks.add("Walk Dog")
    tasks.complete("buy milk")
    tasks.complete("WALK dog")
    assert tasks.pending() == []


def test_complete_unknown_with_different_case_raises():
    tasks = TaskList()
    tasks.add("buy milk")
    with pytest.raises(KeyError):
        tasks.complete("Buy Bread")
    assert [t.title for t in tasks.pending()] == ["buy milk"]


def test_remove_ignores_case():
    tasks = TaskList()
    tasks.add("Buy milk")
    tasks.remove("buy milk")
    assert tasks.pending() == []


def test_remove_ignores_case_in_both_directions():
    tasks = TaskList()
    tasks.add("BUY MILK")
    tasks.add("Walk Dog")
    tasks.remove("buy milk")
    tasks.remove("WALK dog")
    assert tasks.pending() == []


def test_remove_unknown_with_different_case_raises():
    tasks = TaskList()
    tasks.add("buy milk")
    with pytest.raises(KeyError):
        tasks.remove("Buy Bread")
    assert [t.title for t in tasks.pending()] == ["buy milk"]
