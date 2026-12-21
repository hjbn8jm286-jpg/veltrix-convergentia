# Running the Convergentia service checks

Use an ARM64 Mac with Python 3, QEMU and the [Veltrix Native firmware](https://github.com/hjbn8jm286-jpg/veltrix-native/blob/convergentia-integration/third_party/README.md).
The checks boot a guest with an interactive shell. They need both the EFI image and the matching boot disk.

From the Convergentia checkout, with [veltrix-native](https://github.com/hjbn8jm286-jpg/veltrix-native) in a sibling directory, run

```bash
export VELTRIX_NATIVE_ROOT="$(cd ../veltrix-native && pwd)"
(cd "$VELTRIX_NATIVE_ROOT" && ./scripts/build.sh --features horizon)
python3 -B scripts/smoke_convergentia_services.py
python3 -B scripts/test_light_surfaces.py
```

If QEMU or its firmware lives elsewhere, set `VELTRIX_QEMU`, `VELTRIX_EFI` and
`VELTRIX_EFI_VARS` to the matching files. The checks use the guest harness from
the selected Native source tree. Each process gets a temporary disk directory.
The Persona check keeps its disk for a cold reboot within that process.

With no override, the runner checks `Veltrix-Native/` inside this repository,
then the sibling checkout, then the historical home directory layout.
`LIGHT_FED_PARTIAL` means the local diagnostic ran with limited federation
capabilities. It does not certify an online federation.
