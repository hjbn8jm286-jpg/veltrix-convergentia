#!/usr/bin/env python3
"""Boot Convergentia and run UNITAS persona reference client."""
import os
import sys

ROOT = os.path.expanduser("~/Veltrix-Convergentia/Veltrix-Native")
GUEST_SCRIPTS = os.path.expanduser("~/Veltrix-Universalis/vos-guest/scripts")
sys.path.insert(0, GUEST_SCRIPTS)
import test_horizon_e2e as h  # noqa: E402

h.ROOT = ROOT
h.BOOTFS = os.path.join(ROOT, "target", "disks", "bootfs.img")
h.ESP_SRC = os.path.join(ROOT, "esp")
h.WORK = os.path.join(ROOT, "target", "unitas-persona")
os.makedirs(h.WORK, exist_ok=True)


def main():
    disk = os.path.join(h.WORK, "data-unitas-persona.img")
    if os.path.exists(disk):
        os.remove(disk)
    disk = h.fresh_disk("unitas-persona")
    vm = h.Vm(
        "unitas-persona",
        h.spawn_vm("unitas-persona", disk, with_sound=False, mac="52:54:00:dd:00:44"),
    )
    try:
        if not vm.expect("veltrix> ", timeout=120):
            print(vm.text()[-2000:])
            return 1
        boot = vm.text()
        if "[svc:persona] online" not in boot:
            print("FAIL: svc_persona did not announce online")
            print(boot[-2000:])
            return 2
        ok, out = vm.send_cmd("app launch /bin/u_unitas_persona_client", timeout=180)
        print(out)
        if not ok or "[unitas-persona] OK" not in out:
            print("FAIL unitas persona client")
            return 3
        if "runtime=veltrix.persona" not in out:
            print("FAIL missing runtime marker")
            return 4
        print("UNITAS_PERSONA_CLIENT_OK")
        return 0
    finally:
        vm.kill()


if __name__ == "__main__":
    raise SystemExit(main())
