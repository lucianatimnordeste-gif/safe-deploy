import os, subprocess, sys, tempfile, zipfile
raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
zp = os.path.join(raiz, "safe-deploy-skill.zip")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(os.path.join(raiz, "skill/safe-deploy/SKILL.md"), "safe-deploy/SKILL.md")
    z.write(os.path.join(raiz, "skill/safe-deploy/scripts/safe_deploy.py"), "safe-deploy/scripts/safe_deploy.py")
d = tempfile.mkdtemp()
zipfile.ZipFile(zp).extractall(d)
print(zipfile.ZipFile(zp).namelist())
r = subprocess.run([sys.executable, os.path.join(d, "safe-deploy/scripts/safe_deploy.py"), "rollback", os.path.join(d, "nada.txt")], capture_output=True, text=True)
print("rollback sem backup exit =", r.returncode, r.stdout.strip())
assert r.returncode == 1
