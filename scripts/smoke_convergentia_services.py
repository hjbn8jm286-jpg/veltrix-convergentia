#!/usr/bin/env python3
"""Sequential smoke: prisma → portable → unitas-prisma → persona → unitas-persona → hub."""
import os
import subprocess
import sys

SCRIPTS = os.path.expanduser("~/Veltrix-Convergentia/scripts")
ORDER = [
    ("test_prisma_svc.py", "PRISMA_SVC_OK"),
    ("test_prisma_portable.py", "PRISMA_PORTABLE_OK"),
    ("test_unitas_prisma_client.py", "UNITAS_PRISMA_CLIENT_OK"),
    ("test_persona_svc.py", "PERSONA_SVC_OK"),
    ("test_unitas_persona_client.py", "UNITAS_PERSONA_CLIENT_OK"),
    ("test_hub_svc.py", "HUB_SVC_OK"),
]


def main():
    fails = []
    for name, marker in ORDER:
        path = os.path.join(SCRIPTS, name)
        print(f"=== {name} ===", flush=True)
        p = subprocess.run([sys.executable, "-B", path], capture_output=True, text=True)
        sys.stdout.write(p.stdout)
        sys.stderr.write(p.stderr)
        if p.returncode != 0 or marker not in (p.stdout + p.stderr):
            fails.append(name)
            print(f"FAIL {name}", flush=True)
        else:
            print(f"PASS {name}", flush=True)
    if fails:
        print("SMOKE_FAIL", ",".join(fails))
        return 1
    print("SMOKE_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
