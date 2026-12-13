"""safe-deploy: replace a file only if a check passes, otherwise restore the backup.

Usage:
  python safe_deploy.py deploy TARGET NEW_FILE --check "python -m py_compile {target}"
  python safe_deploy.py rollback TARGET
Standard library only.
"""
import argparse
import glob
import os
import shutil
import subprocess
import sys
from datetime import datetime


def backup(target, now=None):
    now = now or datetime.now()
    path = "%s.bak_%s" % (target, now.strftime("%y%m%d_%H%M%S"))
    shutil.copy2(target, path)
    return path


def latest_backup(target):
    found = sorted(glob.glob(glob.escape(target) + ".bak_*"))
    return found[-1] if found else None


def deploy(target, new_file, check, now=None):
    """Return (ok, message). On a failed check the old file is restored."""
    if not os.path.isfile(new_file):
        return False, "new file not found: %s" % new_file
    bak = backup(target, now) if os.path.exists(target) else None
    shutil.copy2(new_file, target)
    code = subprocess.run(check.replace("{target}", '"%s"' % target), shell=True).returncode
    if code == 0:
        return True, "deployed; backup: %s" % bak
    if bak:
        shutil.copy2(bak, target)
        return False, "check failed (exit %d); restored %s" % (code, bak)
    os.remove(target)  # there was no old file: undo means removing the new one
    return False, "check failed (exit %d); removed new file (there was no old one)" % code


def rollback(target):
    bak = latest_backup(target)
    if not bak:
        return False, "no backup found for %s" % target
    shutil.copy2(bak, target)
    return True, "restored %s" % bak


def main(argv=None):
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("deploy")
    d.add_argument("target")
    d.add_argument("new_file")
    d.add_argument("--check", required=True, help="shell command; {target} is replaced by the path")
    r = sub.add_parser("rollback")
    r.add_argument("target")
    a = p.parse_args(argv)
    ok, msg = deploy(a.target, a.new_file, a.check) if a.cmd == "deploy" else rollback(a.target)
    print(msg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
