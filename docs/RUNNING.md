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

## Local two-node federation

The default check boots a new disk with no identity. To verify live delivery,
use the updated Native checkout and a local [Foedus](https://github.com/hjbn8jm286-jpg/veltrix-foedus)
checkout. Use the Foedus Python environment with its test dependencies and have
`nats-server` and `openssl` on PATH. After building the Horizon image above, run

```bash
export VF_FED_ROOT="$(cd ../veltrix-foedus && pwd)"
(cd "$VF_FED_ROOT/vault-sidecar" && cargo build --locked --release)
(cd "$VELTRIX_NATIVE_ROOT" && cargo build --locked --release -p veltrix-tls --target aarch64-apple-darwin --example tls13_gateway)
python3 -B scripts/test_light_surfaces.py --online
```

Build the gateway and guest in the same checkout so they use matching test
certificates. The suite needs loopback port 18443. It uses two temporary HTTP
nodes, NATS, a separate recipient process and a guest that reboots with its test
disk. Look for `FEDERATION_E2E_OK`. The fresh disk can still report
`LIGHT_FED_PARTIAL` before configuration. MLS remains a separate unsupported
capability.
