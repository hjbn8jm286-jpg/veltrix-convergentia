#!/usr/bin/env python3
"""Boot Convergentia and probe minimal veltrix.hub."""

from guest_env import load_guest

h = load_guest()


def main():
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
