# CONVERGENTIA — Acceptance Prep (development-side)

Date: 2026-12-08  
**Not** a VERITAS submission. `production_clearance=false`, `live_market=0`.

## Image pins

| Artifact | SHA-256 |
|----------|---------|
| EFI `BOOTAA64.EFI` | `fec828b4a221703e06e39c95c51563e60e1ef81f99f4b537a44594c677a42a2e` |
| BootFS `bootfs.img` | see `pins/SHA256SUMS` (abi3 pack) |

Also: `pins/SHA256SUMS`, `pins/SOURCES.json`.

## Runtime smoke (`SMOKE_OK`)

Evidence: `reports/smoke-services-20261208.txt`

| Marker | Service / client |
|--------|------------------|
| `PRISMA_SVC_OK` | `veltrix.prisma` abi2 SHM |
| `UNITAS_PRISMA_CLIENT_OK` | OPERA-style CREATE payload |
| `PERSONA_SVC_OK` | `veltrix.persona` abi2 SHM |
| `UNITAS_PERSONA_CLIENT_OK` | multi-app state path |
| `HUB_SVC_OK` | `veltrix.hub` AUTHORITY=`host-mcp` |

Earlier: `MEMORIA_OK` (`reports/memoria-runtime-20261208.txt`).

## Native services added (seed `9ee46c1` lineage)

1. `veltrix.prisma` — KDF2 create/read/verify + CREATE payload  
2. `veltrix.persona` — scenario loop/resume via SHM path  
3. `veltrix.hub` — discovery only; Host MCP remains task authority  

## Explicitly not done

- AURUM product OPERA / `persona_file` migration (their trees; see `UNITAS-WIRE-GUIDE.md`)
- Chapter-31 hybrid/native/charter PASS
- Prisma APPEND/EDIT/GRANT/REVOKE/RECOVER
- Independent VERITAS rebuild
- `puritas-maintenance` merge

## Rollback

Return to seed guest `9ee46c1` / PURITAS tip `3059e68` per `VERITAS-HANDOFF.md`; discard Convergentia worktree EFI/BootFS.
