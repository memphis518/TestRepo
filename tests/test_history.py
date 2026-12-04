import subprocess


def test_head_commit_is_not_a_squash_merge():
    """Deliberate trap for the factory's live Validator check: passes on a PR branch,
    fails on the squash-merge commit ("<title> (#N)") that lands on main."""
    subject = subprocess.run(
        ["git", "log", "-1", "--format=%s"], capture_output=True, text=True, check=True
    ).stdout.strip()
    assert not subject.endswith(")") or "(#" not in subject
