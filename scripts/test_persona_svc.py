#!/usr/bin/env python3
"""Boot Convergentia seed image and probe veltrix.persona abi5 + cold revoke persist."""

from guest_env import load_guest

h = load_guest()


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
