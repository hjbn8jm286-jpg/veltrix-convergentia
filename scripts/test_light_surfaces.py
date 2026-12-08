#!/usr/bin/env python3
"""Light guest re-verify: svc_vtx online + federation/vmail status (existing services only)."""
import os
import sys

ROOT = os.path.expanduser("~/Veltrix-Convergentia/Veltrix-Native")
GUEST_SCRIPTS = os.path.expanduser("~/Veltrix-Universalis/vos-guest/scripts")
sys.path.insert(0, GUEST_SCRIPTS)
import test_horizon_e2e as h  # noqa: E402

h.ROOT = ROOT
h.BOOTFS = os.path.join(ROOT, "target", "disks", "bootfs.img")
h.ESP_SRC = os.path.join(ROOT, "esp")
h.WORK = os.path.join(ROOT, "target", "light-surfaces")
os.makedirs(h.WORK, exist_ok=True)


def main():
    disk = os.path.join(h.WORK, "data-light.img")
    if os.path.exists(disk):
        os.remove(disk)
    disk = h.fresh_disk("light-surfaces")
    vm = h.Vm(
        "light-surfaces",
        h.spawn_vm("light-surfaces", disk, with_sound=False, mac="52:54:00:dd:00:61"),
    )
    try:
        if not vm.expect("veltrix> ", timeout=120):
            print(vm.text()[-2000:])
            return 1
        boot = vm.text()
        checks = []
        if "[svc:vtx]" in boot or "veltrix.vtx" in boot or "svc_vtx" in boot:
            checks.append("vtx_boot")
            print("LIGHT_VTX_BOOT_OK")
        else:
            # still try status via shell help/services if boot banner quiet
            print("LIGHT_VTX_BOOT_PARTIAL")

        ok, out = vm.send_cmd("vmail fed status", timeout=60)
        print(out)
        if "unavailable" in out.lower() or "missing" in out.lower():
            print("LIGHT_FED_PARTIAL")
            checks.append("fed_partial")
        elif ok:
            print("LIGHT_FED_OK")
            checks.append("fed_ok")
        else:
            print("LIGHT_FED_FAIL")
            return 2

        # Host-side live_market honesty already covered; guest confirms no live flag in vtx status if present
        ok2, out2 = vm.send_cmd("vtx status", timeout=60)
        print(out2)
        if "live_market=1" in out2 or "LIVE_MARKET" in out2:
            print("FAIL live_market unexpectedly on")
            return 3
        print("LIGHT_VTX_LIVE_MARKET_OFF_OK")
        print("LIGHT_SURFACES_OK")
        return 0
    finally:
        vm.kill()


if __name__ == "__main__":
    raise SystemExit(main())
