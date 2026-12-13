Português: [README.pt-BR.md](README.pt-BR.md) | English

# safe-deploy

Replaces a live file only if a check passes. Otherwise the old file comes back by itself.

It came from a real failure: code was changed on a server, looked finished, and was never installed or tested, so "done" was only a claim. The fix is a fixed order: backup, apply, check, and restore automatically when the check fails.

## What it does

- Copies the live file to `file.bak_YYMMDD_HHMMSS` before touching it.
- Applies the new file and runs your check command (`{target}` is the live file path).
- Check fails: restores the backup and exits 1. If there was no old file, removes the new one.
- `rollback` restores the newest backup later.

Python 3.9+, standard library only. It never touches the network.

## Install and use

```
git clone https://github.com/lucianatimnordeste-gif/safe-deploy
cd safe-deploy
python safe_deploy.py deploy app.py app_new.py --check "python -m py_compile {target}"
python safe_deploy.py rollback app.py
```

## Use it with Claude

The skill is one file: `safe-deploy-skill.zip` at the root of this repository.

- **Claude in the browser or desktop app:** Customize > Skills > + Add, upload the ZIP. "Code execution and file creation" must be on in Settings > Capabilities.
- **Claude Code:** unzip and put the `safe-deploy` folder inside `~/.claude/skills/`.

Then tell the agent: "deploy this change with safe-deploy". This setup is a one-time step.

## Test it

```
pip install pytest
python -m pytest tests
```

MIT license.
