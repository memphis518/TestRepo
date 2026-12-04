from tasklist import TaskList


def test_count_is_zero_for_empty_list():
    assert TaskList().count() == 0


def test_count_includes_added_tasks():
    tasks = TaskList()
    tasks.add("a")
    tasks.add("b", priority=1)
    assert tasks.count() == 2


def test_count_excludes_completed_tasks():
    tasks = TaskList()
    tasks.add("a")
    tasks.add("b")
    tasks.complete("a")
    assert tasks.count() == 1


def test_count_excludes_removed_tasks():
    tasks = TaskList()
    tasks.add("a")
    tasks.add("b")
    tasks.remove("a")
    assert tasks.count() == 1


def test_count_is_zero_when_all_tasks_are_done():
    tasks = TaskList()
    tasks.add("a")
    tasks.complete("a")
    assert tasks.count() == 0
