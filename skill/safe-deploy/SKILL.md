---
name: safe-deploy
description: Publishes a changed file safely: backup first, apply, run a check, and restore the backup automatically if the check fails. Use whenever code or config is changed on a server or in a live project, so a bad change never stays live.
---

# safe-deploy: backup, check, automatic rollback

Standard library Python only. Script: `scripts/safe_deploy.py`.

## Rule
Code is not "ready" until it is installed AND the check passed. Never replace a live file by hand.

## Steps
1. Write the new version to a separate file (never edit the live file in place).
2. Pick a check that proves it works: a syntax check, the test suite, or a health command. `{target}` in the command becomes the live file path.
3. Run: `python scripts/safe_deploy.py deploy TARGET NEW_FILE --check "python -m py_compile {target}"`
4. Exit 0 = deployed, the backup `TARGET.bak_YYMMDD_HHMMSS` stays next to it. Exit 1 = the old file was already restored; say so and fix the new version.
5. To undo a deploy later: `python scripts/safe_deploy.py rollback TARGET` (restores the newest backup).
6. Report only what the check proved. Do not say "done" without the exit code.

## Limits
- One file per call. For several files, call it once per file with a check for each.
- The check is trusted shell text written by the user; never build it from untrusted input.
