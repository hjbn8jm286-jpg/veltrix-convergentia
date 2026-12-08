# Known Limitations — CONVERGENTIA Prep

- No unified ecosystem production image; QEMU HVF only.
- `production_clearance=false`, `live_market=0`.
- AURUM Native tip `9fed4a6` cannot host Native Prisma/Persona (no 74/75).
- Chapter-31 hybrid/native/charter all NOT_PASS on SYNCHRONIA evidence.
- Native `veltrix.hub` minimal surface live (PING/STAT/AUTHORITY); Host MCP remains sole task authority — no Native task queue.
- CONGRESSUS / MERCATUS trees dirty — not merged.
- Bridge IP `192.168.64.3` re-probed 2026-12-08: **no route / SSH closed** — do not claim Bridge PASS until re-verified.
- Hardware anti-rollback for Prisma witnesses **not** claimed.
- VERITAS open defects remain open (VRT-DEF-010, VRT-DEF-012, ScreenLens P0, …).
- MEMORIA runtime PASS on seed `9ee46c1` used guest build artifacts (HEAD-matched); fresh rebuild under `~/Veltrix-Convergentia/Veltrix-Native/target` deferred (~12Gi free).
- `veltrix.prisma` abi_rev=3 SHM + payload + subject + REPLACE live; true APPEND/GRANT/REVOKE/RECOVER (portable) still absent — REPLACE recreates container.
- UNITAS reference clients PASS (Prisma + Persona); AURUM product OPERA/`persona_file` not yet migrated off host-bridge (their tree — see `UNITAS-WIRE-GUIDE.md`).
- `veltrix.persona` abi_rev=5 grant store (`PGRANT1`) live with GRANT_REVOKE (tag 7); product AURUM wire still pending.
- Kernel EFI **embeds** `v_init` — bootfs-only updates do not change init service list; rebuild kernel when changing `v_init`.
- AURUM SYNCHRONIA still on host-bridge Prisma until UNITAS product wires `UNITAS-PRISMA-CLIENT.md`.
- UNITAS HEAD `9b5adda` ≠ CONFLUENTIA `0342f36` — pin both; do not assume identical trees.
