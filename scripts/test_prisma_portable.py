#!/usr/bin/env python3
"""Boot Convergentia and run prisma portable APPEND/GRANT/REVOKE/RECOVER adversarial probe."""

from guest_env import load_guest

h = load_guest()


def main():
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
