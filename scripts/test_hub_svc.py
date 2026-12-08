#!/usr/bin/env python3
"""Boot Convergentia and probe minimal veltrix.hub."""
import os
import sys

ROOT = os.path.expanduser("~/Veltrix-Convergentia/Veltrix-Native")
GUEST_SCRIPTS = os.path.expanduser("~/Veltrix-Universalis/vos-guest/scripts")
sys.path.insert(0, GUEST_SCRIPTS)
import test_horizon_e2e as h  # noqa: E402

h.ROOT = ROOT
h.BOOTFS = os.path.join(ROOT, "target", "disks", "bootfs.img")
h.ESP_SRC = os.path.join(ROOT, "esp")
h.WORK = os.path.join(ROOT, "target", "hub-svc")
os.makedirs(h.WORK, exist_ok=True)


def main():
    disk = os.path.join(h.WORK, "data-hub-svc.img")
    if os.path.exists(disk):
        os.remove(disk)
    disk = h.fresh_disk("hub-svc")
    vm = h.Vm("hub-svc", h.spawn_vm("hub-svc", disk, with_sound=False, mac="52:54:00:dd:00:45"))
    try:
        if not vm.expect("veltrix> ", timeout=120):
            print(vm.text()[-2000:])
            return 1
        boot = vm.text()
        if "[svc:hub] online" not in boot:
            print("FAIL: svc_hub did not announce online")
            print(boot[-2000:])
            return 2
        if "CONVERGENTIA_HUB_BOOT" not in boot:
            print("FAIL: v_init missing CONVERGENTIA_HUB_BOOT (stale EFI?)")
            print(boot[-2000:])
            return 2
        ok, out = vm.send_cmd("app launch /bin/u_hub_svc_probe", timeout=120)
        print(out)
        if not ok or "[hub-svc-probe] OK" not in out:
            print("FAIL probe")
            return 3
        if "authority-ok host-mcp" not in out:
            print("FAIL authority honesty")
            return 4
        if "task-cancel-nosys-ok" not in out or "task-resume-nosys-ok" not in out:
            print("FAIL task-queue honesty (Native must not own cancel/resume)")
            return 5
        print("HUB_SVC_OK")
        return 0
    finally:
        vm.kill()


if __name__ == "__main__":
    raise SystemExit(main())
