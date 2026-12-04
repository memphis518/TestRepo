from tasklist import TaskList


def test_the_public_api_stays_small():
    """Each change alone fits; two changes that each add a method do not (live Validator check)."""
    public = [name for name in dir(TaskList) if not name.startswith("_")]
    assert len(public) <= 5, public
