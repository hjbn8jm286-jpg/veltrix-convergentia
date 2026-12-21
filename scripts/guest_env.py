"""Locate an already built Veltrix Native guest and its matching QEMU helper."""
import importlib.util
import os
from pathlib import Path
import tempfile

PROJECT = Path(__file__).resolve().parents[1]


def load_guest():
    override = os.environ.get("VELTRIX_NATIVE_ROOT")
    roots = [Path(override).expanduser()] if override else [
        PROJECT / "Veltrix-Native",
        PROJECT.parent / "veltrix-native",
        Path.home() / "Veltrix-Convergentia" / "Veltrix-Native",
    ]
    for root in roots:
        root = root.resolve()
        if (root / "target/disks/bootfs.img").is_file() and (root / "esp/EFI/BOOT/BOOTAA64.EFI").is_file():
            break
    else:
        raise SystemExit("Build veltrix-native with --features horizon and set VELTRIX_NATIVE_ROOT to its root.")

    helper = root / "scripts/test_horizon_e2e.py"
    if not helper.is_file():
        helper = Path.home() / "Veltrix-Universalis/vos-guest/scripts/test_horizon_e2e.py"
    if not helper.is_file():
        raise SystemExit("Cannot find scripts/test_horizon_e2e.py in the Native checkout.")

    spec = importlib.util.spec_from_file_location("test_horizon_e2e", helper)
    guest = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(guest)
    guest.ROOT = str(root)
    guest.BOOTFS = str(root / "target/disks/bootfs.img")
    guest.ESP_SRC = str(root / "esp")
    # Reboots within one test share a disk. Independent runs never share disks.
    guest.run_directory = tempfile.TemporaryDirectory(prefix="convergentia-", dir=root / "target")
    guest.WORK = guest.run_directory.name
    return guest
