# Prisma Service Report — CONVERGENTIA (incremental)

Date: 2026-12-08  
Native seed: `9ee46c1`  
Host package pin: UNIVERSALIS `13929d8` → `host-packages/prisma-core`

## What exists (do not rebuild)

| Layer | Asset | Runtime class |
|-------|--------|----------------|
| Core library | `prisma-core` (no_std-capable portable/seal/vid/witness) | shared core |
| Host CLI | `~/Veltrix-Universalis/target/debug/prisma` | host-bridge |
| Guest probe | `/bin/u_prisma` (`userspace/apps/src/u_prisma.rs`) | native-component → proven on seed |
| AURUM OPERA docs path | host-bridge via `prisma-opera-bridge` | host-bridge (SYNCHRONIA) |

Charter requires a **unified native information service** callable by multiple apps; CONVERGENTIA adds thin `veltrix.prisma` without forking core.

## Security posture (inherit)

- KDF 2 = `KDF_DEPLOY_CANDIDATE` (19 MiB Argon2id, t=2, p=1)
- `KDF_TEST_ONLY` (id=1) refused unless `OpenPolicy::allow_test_kdf`
- Container create refuses TEST_ONLY by default
- Witness / `.auth` present; **not** hardware anti-rollback — keep limitation language
- VRT-DEF-010 (zeroize) remains VERITAS OPEN — do not claim closed

## Runtime evidence on seed (via MEMORIA suite)

From `reports/memoria-runtime-20261208.txt` (`MEMORIA_OK`):

- Guest create/open: `[vid] pop-ok` `[prisma] kdf2-ok` `[prisma] OK` (twice)
- Host→guest portable: `[prisma] host-kdf2-ok`
- EFI SHA-256 `4730b65954877b04448010508c0ff0c8ef4273d7662d15ecedd8e7263513b3f8`
- BootFS SHA-256 (pre-SHM MVP): `9a03862035673aa5f904a3cb0574f44549c4ff5f1ab7a0575a43139a6df6a885`

## Implemented (2026-12-08) — thin `veltrix.prisma`

| Item | Status |
|------|--------|
| `userspace/apps/src/svc_prisma.rs` | Done — registers `veltrix.prisma`, hybrid anon_map allocator |
| `u_prisma_svc_probe` | Done — second consumer (no embedded prisma_core) |
| `v_init` slot 10 | Done — requires **kernel rebuild** when changing init list (EFI embeds `v_init`) |
| mkbootfs | Includes `svc_prisma` + probe |
| Runtime abi1 | **`PRISMA_SVC_OK`** — `reports/prisma-svc-runtime-20261208.txt` |
| Runtime abi3 | **`PRISMA_SVC_OK`** — `reports/prisma-abi3-runtime-20261208.txt` |
| Runtime abi4 portable | **`PRISMA_PORTABLE_OK`** — `reports/prisma-portable-runtime-20261208.txt` |

### IPC tags live now (abi_rev=4)

| Tag | Op | Result |
|-----|-----|--------|
| 1 | PING | `PRISMA` + abi_rev=`4` |
| 2 | CREATE | SHM → KDF2 create/overwrite (+ `.auth`) |
| 3 | OPEN_READ | SHM; subject-aware read; bytes at `[2048..]` |
| 4 | REPLACE | like CREATE but requires existing path (`E_MISSING` else) |
| 5 | APPEND | portable `append_named` (APPEND rights) |
| 6 | GRANT | portable `grant` (name=grantee; payload=rights u32) |
| 7 | REVOKE | portable `revoke` (+ witness); content ≠ resurrect rights |
| 8 | VERIFY | integrity + wrong-password reject |
| 9 | RECOVER | primary or `.bak` + `.auth` (dual-file best-effort) |
| 10 | STAT | `online` |

Tags 1–4/8/10 semantics unchanged from abi3; abi_rev bumped for additive portable ops.

### SHM request layout (abi_rev=4)

Page-sized object recommended (≥4096):

- `[0..4]` magic `PRSM`
- `[4]` abi_rev = `4`
- `[5]` flags (unused=0)
- `[6..8]` path_len · `[8..10]` password_len · `[10..12]` partition_len · `[12..14]` name_len
- `[14..16]` payload_len (CREATE/REPLACE/APPEND; GRANT/REVOKE rights LE)
- `[16..18]` subject_len (OPEN_READ/VERIFY/APPEND/GRANT/REVOKE; `0` = `owner`)
- `[18..]` path \|\| password \|\| partition \|\| name \|\| payload \|\| subject
- `[2048..]` OPEN_READ response (max 1024)

Limitation: container + `.auth` dual-file; crash mid-write not single-atomic. `.bak` kept best-effort for RECOVER.

### Evidence pins

- abi4 portable: `reports/prisma-portable-runtime-20261208.txt` → `PRISMA_PORTABLE_OK`
- Host charter unit: `prisma-core` `portable_append_grant_revoke_recover_charter`
- BootFS / EFI: `pins/SHA256SUMS`
- Still `production_clearance=false`, `live_market=0`

## Remaining vs charter Ch.6

1. True portable APPEND / GRANT / REVOKE / RECOVER (REPLACE is recreate-edit only)
2. AURUM product OPERA wire on their trees (`UNITAS-WIRE-GUIDE.md`)
3. Do not ship a second Prisma core inside AURUM

## Next incremental steps

1. AURUM UNITAS deliveries: REQ-SYNC evidence against abi3
2. Optional portable APPEND when core exposes no_std path
3. Persona grant-check ops beyond scenario loop

## Non-goals this increment

- Migrating production/user data
- Claiming hardware anti-rollback
- Merging into `puritas-maintenance`
- Building AURUM-specific Prisma fork
