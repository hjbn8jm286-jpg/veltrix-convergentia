#!/usr/bin/env python3
"""Boot Convergentia seed image and probe veltrix.prisma via u_prisma_svc_probe."""

from guest_env import load_guest

h = load_guest()


def main():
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
