import os
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import safe_deploy as s

OK = '%s -c "import sys; sys.exit(0)"' % sys.executable
BAD = '%s -c "import sys; sys.exit(3)"' % sys.executable


def w(path, text):
    with open(path, "w") as f:
        f.write(text)


def r(path):
    with open(path) as f:
        return f.read()


def test_passing_check_keeps_new_and_leaves_backup(tmp_path):
    t, n = str(tmp_path / "app.txt"), str(tmp_path / "new.txt")
    w(t, "old"); w(n, "new")
    ok, _ = s.deploy(t, n, OK)
    assert ok and r(t) == "new" and r(s.latest_backup(t)) == "old"


def test_failing_check_restores_old(tmp_path):
    t, n = str(tmp_path / "app.txt"), str(tmp_path / "new.txt")
    w(t, "old"); w(n, "broken")
    ok, msg = s.deploy(t, n, BAD)
    assert not ok and r(t) == "old" and "restored" in msg


def test_failing_check_without_old_file_removes_new(tmp_path):
    t, n = str(tmp_path / "app.txt"), str(tmp_path / "new.txt")
    w(n, "broken")
    ok, _ = s.deploy(t, n, BAD)
    assert not ok and not os.path.exists(t)


def test_target_placeholder_is_replaced(tmp_path):
    t, n = str(tmp_path / "app.txt"), str(tmp_path / "new.txt")
    w(t, "old"); w(n, "new")
    chk = '%s -c "import sys; sys.exit(0 if open(sys.argv[1]).read()==\'new\' else 1)" {target}' % sys.executable
    assert s.deploy(t, n, chk)[0]


def test_missing_new_file_changes_nothing(tmp_path):
    t = str(tmp_path / "app.txt")
    w(t, "old")
    ok, _ = s.deploy(t, str(tmp_path / "nope"), OK)
    assert not ok and r(t) == "old"


def test_rollback_uses_newest_backup(tmp_path):
    t, n = str(tmp_path / "app.txt"), str(tmp_path / "new.txt")
    w(t, "v1"); w(n, "v2")
    t0 = datetime(2026, 12, 12, 23, 0)
    s.deploy(t, n, OK, t0)
    w(n, "v3")
    s.deploy(t, n, OK, t0 + timedelta(seconds=5))
    assert r(t) == "v3"
    assert s.rollback(t)[0] and r(t) == "v2"
    assert not s.rollback(str(tmp_path / "other"))[0]
