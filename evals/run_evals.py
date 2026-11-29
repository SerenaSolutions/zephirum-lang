# SPDX-License-Identifier: Apache-2.0
import subprocess, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
env = {"PYTHONPATH": str(root / "docker"), "PATH": "/usr/local/bin:/usr/bin:/bin"}
r = subprocess.run([sys.executable, "-m", "pytest", "docker/tests", "-q"], cwd=root, env=env)
sys.exit(r.returncode)
