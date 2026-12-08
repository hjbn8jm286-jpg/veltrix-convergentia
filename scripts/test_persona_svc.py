#!/usr/bin/env python3
"""Boot Convergentia seed image and probe veltrix.persona abi5 + cold revoke persist."""
import os
import sys

ROOT = os.path.expanduser("~/Veltrix-Convergentia/Veltrix-Native")
GUEST_SCRIPTS = os.path.expanduser("~/Veltrix-Universalis/vos-guest/scripts")
sys.path.insert(0, GUEST_SCRIPTS)
import test_horizon_e2e as h  # noqa: E402

h.ROOT = ROOT
h.BOOTFS = os.path.join(ROOT, "target", "disks", "bootfs.img")
h.ESP_SRC = os.path.join(ROOT, "esp")
h.WORK = os.path.join(ROOT, "target", "persona-svc")
os.makedirs(h.WORK, exist_ok=True)


def boot_and_shell(name, disk, mac):
    vm = h.Vm(name, h.spawn_vm(name, disk, with_sound=False, mac=mac))
    if not vm.expect("veltrix> ", timeout=120):
        print(vm.text()[-2000:])
        vm.kill()
        return None
    boot = vm.text()
    if "[svc:persona] online" not in boot:
        print("FAIL: svc_persona did not announce online")
        print(boot[-2000:])
        vm.kill()
        return None
    if "CONVERGENTIA_PERSONA_BOOT" not in boot:
        print("FAIL: v_init missing CONVERGENTIA_PERSONA_BOOT (stale EFI?)")
        print(boot[-2000:])
        vm.kill()
        return None
    return vm


def main():
    disk = os.path.join(h.WORK, "data-persona-svc.img")
    if os.path.exists(disk):
        os.remove(disk)
    disk = h.fresh_disk("persona-svc")

    vm = boot_and_shell("persona-svc", disk, "52:54:00:dd:00:43")
    if vm is None:
        return 2
    try:
        ok, out = vm.send_cmd("app launch /bin/u_persona_svc_probe", timeout=180)
        print(out)
        if not ok or "[persona-svc-probe] OK" not in out:
            print("FAIL probe")
            return 3
        if "grant-revoke-ok" not in out or "store-query-revoked-ok" not in out:
            print("FAIL revoke evidence missing")
            return 3
    finally:
        vm.kill()

    # Cold relaunch same disk — revoked grant must still DENY.
    vm2 = boot_and_shell("persona-svc-cold", disk, "52:54:00:dd:00:44")
    if vm2 is None:
        return 4
    try:
        ok, out = vm2.send_cmd("app launch /bin/u_persona_revoke_cold_probe", timeout=120)
        print(out)
        if not ok or "[persona-revoke-cold] OK" not in out:
            print("FAIL cold revoke persist")
            return 5
    finally:
        vm2.kill()

    print("PERSONA_SVC_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
