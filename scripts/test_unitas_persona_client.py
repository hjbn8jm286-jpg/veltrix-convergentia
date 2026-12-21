#!/usr/bin/env python3
"""Boot Convergentia and run UNITAS persona reference client."""

from guest_env import load_guest

h = load_guest()


def main():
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
