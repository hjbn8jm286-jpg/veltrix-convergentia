#!/usr/bin/env python3
"""Boot Convergentia seed image and probe veltrix.prisma via u_prisma_svc_probe."""
import os
import sys

ROOT = os.path.expanduser("~/Veltrix-Convergentia/Veltrix-Native")
GUEST_SCRIPTS = os.path.expanduser("~/Veltrix-Universalis/vos-guest/scripts")
sys.path.insert(0, GUEST_SCRIPTS)
import test_horizon_e2e as h  # noqa: E402

h.ROOT = ROOT
h.BOOTFS = os.path.join(ROOT, "target", "disks", "bootfs.img")
h.ESP_SRC = os.path.join(ROOT, "esp")
h.WORK = os.path.join(ROOT, "target", "prisma-svc")
os.makedirs(h.WORK, exist_ok=True)


def main():
    disk = os.path.join(h.WORK, "data-prisma-svc.img")
    if os.path.exists(disk):
        os.remove(disk)
    disk = h.fresh_disk("prisma-svc")
    vm = h.Vm("prisma-svc", h.spawn_vm("prisma-svc", disk, with_sound=False, mac="52:54:00:dd:00:41"))
    try:
        if not vm.expect("veltrix> ", timeout=120):
            print(vm.text()[-2000:])
            return 1
        # confirm service came up in init log
        boot = vm.text()
        if "[svc:prisma] online" not in boot:
            print("FAIL: svc_prisma did not announce online")
            print(boot[-2000:])
            return 2
        ok, out = vm.send_cmd("app launch /bin/u_prisma_svc_probe", timeout=180)
        print(out)
        if not ok or "[prisma-svc-probe] OK" not in out:
            print("FAIL probe")
            return 3
        print("PRISMA_SVC_OK")
        return 0
    finally:
        vm.kill()


if __name__ == "__main__":
    raise SystemExit(main())
