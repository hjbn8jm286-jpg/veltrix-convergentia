# Unified candidate intake — CONSOLIDATIO

Date opened: 2026-12-08  
Location: `~/Veltrix-Convergentia/candidate/` (**does not overwrite seed**)  
Disk note: full git worktree clone deferred (≈12Gi free); this intake records verified increments for future cherry-pick only.

## Gate check (required before merge)

| Gate | Status |
|------|--------|
| Persona GRANT_REVOKE abi5 | PASS |
| Prisma portable abi4 | PASS |
| AURUM handoff published | PASS (docs/Hub); **product evidence still PENDING** |
| Bridge status explicit | **BRIDGE_BLOCKED** (formal) |

## Source

| Field | Value |
|-------|--------|
| Seed branch | `convergentia-integration` |
| Seed commit | `9ee46c1cce782a1d7013b942907c3cf4b82b7b20` |
| Working tree | dirty with CONSOLIDATIO increments (services/docs/probes) |
| Deps | `prisma-core` → Universalis pin symlink; `persona-core` Convergentia |
| ABI CATALOG | `prisma=4,persona=5,hub=2` |
| Security boundary | EL0 services; AUTHORITY=`host-mcp`; `live_market=0`; `production_clearance=false` |
| EFI SHA-256 | `fec828b4a221703e06e39c95c51563e60e1ef81f99f4b537a44594c677a42a2e` |
| BootFS SHA-256 | see `../pins/SHA256SUMS` |

## Verified increments (cherry-pick only these themes)

1. `svc_persona` abi5 + GRANT_REVOKE + cold probe  
2. `prisma-core` portable append/grant/revoke/recover + `svc_prisma` abi4  
3. Hub CATALOG + task-queue honesty probes  
4. Docs: CONSOLIDATIO, AURUM handoff, Bridge BLOCKED, VTX freeze, V-Lens meeting adapter  

## Explicit exclusions

- No blind merge of foreign branches  
- No `puritas-maintenance` writes  
- No AURUM product-tree edits  
- No Chapter-31 PASS claim  

## Rollback

Revert to seed `9ee46c1` EFI + BootFS pins in `pins/SHA256SUMS` prior to CONSOLIDATIO packs; drop dirty working-tree increments.

## Next

When AURUM product evidence lands **or** rows are formally BLOCKED, open a real `git worktree` under this directory and cherry-pick listed increments into an isolated branch for Chapter-31 prep.

## Worktree opened

| Field | Value |
|-------|--------|
| Path | `candidate/native` |
| Branch | `consolidatio-candidate` |
| HEAD | `322b23d` |
| Base | cherry-picked tip of CONSOLIDATIO Native commit (not blind merge) |

Meta docs backup: `backups/consolidatio-meta-20261208T0903Z.tgz`  
Universalis prisma-core tip: `e434ff0`
