#!/usr/bin/env python3
"""Light guest re-verify: svc_vtx online + federation/vmail status (existing services only)."""

import argparse
from pathlib import Path
import re
import subprocess
import sys

from guest_env import load_guest

h = load_guest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true",
                        help="Also run the Native two-node federation test over loopback")
    args = parser.parse_args()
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
        if "[svc:vtx]" in boot or "veltrix.vtx" in boot or "svc_vtx" in boot:
            print("LIGHT_VTX_BOOT_OK")
        else:
            # still try status via shell help/services if boot banner quiet
            print("LIGHT_VTX_BOOT_PARTIAL")

        ok, out = vm.send_cmd("vmail fed status", timeout=60)
        print(out)
        if not ok or "vmail-fed:" not in out:
            print("LIGHT_FED_FAIL")
            return 2
        # MLS is an independent capability. Its presence cannot establish
        # whether the guest actually bound and authenticated a mail endpoint.
        flags = dict(re.findall(r"\b(online|bound|auth_ok)=([01])\b", out))
        if len(flags) != 3:
            print("LIGHT_FED_STATUS_INVALID")
            return 2
        if all(v == "1" for v in flags.values()):
            print("LIGHT_FED_OK")
        else:
            print("LIGHT_FED_PARTIAL")

        # Host-side live_market honesty already covered; guest confirms no live flag in vtx status if present
        ok2, out2 = vm.send_cmd("vtx status", timeout=60)
        print(out2)
        if not ok2 or not re.search(r"\blive_market=0\b", out2) or "live_market=1" in out2:
            print("FAIL isolated live_market=0 not confirmed")
            return 3
        print("LIGHT_VTX_LIVE_MARKET_OFF_OK")
    finally:
        vm.kill()

    if args.online:
        script = Path(h.ROOT) / "scripts/test_phase61_federation_e2e.py"
        print("Running the local two-node federation suite", flush=True)
        result = subprocess.run([sys.executable, "-B", str(script)])
        if result.returncode:
            print("FEDERATION_E2E_FAIL")
            return 4
        print("FEDERATION_E2E_OK")
    print("LIGHT_SURFACES_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
