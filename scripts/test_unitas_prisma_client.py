#!/usr/bin/env python3
"""Boot Convergentia and run UNITAS reference client against veltrix.prisma."""

from guest_env import load_guest

h = load_guest()


def main():
    disk = h.fresh_disk("unitas-prisma")
    vm = h.Vm(
        "unitas-prisma",
        h.spawn_vm("unitas-prisma", disk, with_sound=False, mac="52:54:00:dd:00:42"),
    )
    try:
        if not vm.expect("veltrix> ", timeout=120):
            print(vm.text()[-2000:])
            return 1
        boot = vm.text()
        if "[svc:prisma] online" not in boot:
            print("FAIL: svc_prisma did not announce online")
            print(boot[-2000:])
            return 2
        ok, out = vm.send_cmd("app launch /bin/u_unitas_prisma_client", timeout=180)
        print(out)
        if not ok or "[unitas-prisma] OK" not in out:
            print("FAIL unitas client")
            return 3
        if "prisma=1" not in out or "backend=veltrix.prisma" not in out:
            print("FAIL missing native backend marker")
            return 4
        print("UNITAS_PRISMA_CLIENT_OK")
        return 0
    finally:
        vm.kill()


if __name__ == "__main__":
    raise SystemExit(main())
