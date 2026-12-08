#!/usr/bin/env python3
"""Boot Convergentia and run prisma portable APPEND/GRANT/REVOKE/RECOVER adversarial probe."""
import os
import sys

ROOT = os.path.expanduser("~/Veltrix-Convergentia/Veltrix-Native")
GUEST_SCRIPTS = os.path.expanduser("~/Veltrix-Universalis/vos-guest/scripts")
sys.path.insert(0, GUEST_SCRIPTS)
import test_horizon_e2e as h  # noqa: E402

h.ROOT = ROOT
h.BOOTFS = os.path.join(ROOT, "target", "disks", "bootfs.img")
h.ESP_SRC = os.path.join(ROOT, "esp")
h.WORK = os.path.join(ROOT, "target", "prisma-portable")
os.makedirs(h.WORK, exist_ok=True)


def main():
    disk = os.path.join(h.WORK, "data-prisma-portable.img")
    if os.path.exists(disk):
        os.remove(disk)
    disk = h.fresh_disk("prisma-portable")
    vm = h.Vm(
        "prisma-portable",
        h.spawn_vm("prisma-portable", disk, with_sound=False, mac="52:54:00:dd:00:53"),
    )
    try:
        if not vm.expect("veltrix> ", timeout=120):
            print(vm.text()[-2000:])
            return 1
        boot = vm.text()
        if "[svc:prisma] online" not in boot:
            print("FAIL: svc_prisma missing")
            print(boot[-2000:])
            return 2
        ok, out = vm.send_cmd("app launch /bin/u_prisma_svc_probe", timeout=300)
        print(out)
        if not ok or "[prisma-svc-probe] OK" not in out:
            print("FAIL baseline probe")
            return 3
        ok, out = vm.send_cmd("app launch /bin/u_prisma_portable_probe", timeout=600)
        print(out)
        if not ok or "[prisma-portable] OK" not in out:
            print("FAIL portable adversarial")
            return 4
        print("PRISMA_PORTABLE_OK")
        return 0
    finally:
        vm.kill()


if __name__ == "__main__":
    raise SystemExit(main())
