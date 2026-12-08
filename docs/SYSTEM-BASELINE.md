# CONVERGENTIA — SYSTEM BASELINE

Verified: 2026-12-08 (local). Do not substitute historical tags for these HEADs.

## Integration workspace

| Item | Value |
|------|--------|
| Root | `/Users/dangzihao/Veltrix-Convergentia` |
| Native | `Veltrix-Native` branch `convergentia-integration` @ **`9ee46c1`** |
| Seed | `vos-guest` worktree from UNIVERSALIS guest (clean checkout; origin untracked reports left in place) |
| Host packages | `host-packages/{prisma-core,persona-core,docs}` archived from UNIVERSALIS **`13929d8`** |
| Owner | Cursor session (VOS system integration) |
| Flags | `production_clearance=false`, `live_market=0` |

## Source pins (actual)

| Project | Path | HEAD | Policy |
|---------|------|------|--------|
| PURITAS maintenance tip | `~/Veltrix-Puritas/Veltrix-Native` `puritas-maintenance` | `3059e68` | **Do not modify** |
| Puritas checkout | same repo | `aurum-vox` **`9fed4a6`** | Clean; **no 74/75** → Native Prisma/Persona BLOCKED |
| HORIZON | `~/Veltrix-Horizon-Continue/Veltrix-Native` | `12237cc` | Clean |
| SOVEREIGNTY | `~/Veltrix-Sovereignty/Veltrix-Native` | `0780fc4` | Clean |
| UNIVERSALIS host | `~/Veltrix-Universalis` | `13929d8` | Clean |
| UNIVERSALIS guest | `~/Veltrix-Universalis/vos-guest` | **`9ee46c1`** | Seed; untracked reports only |
| vos-puritas-integration | `.../vos-puritas-integration` | `3059e68` + dirty | Diff reference only |
| AURUM CONFLUENTIA | `~/Veltrix-Puritas/aurum-confluentia` | **`0342f36`** | SYNCHRONIA tip / Hub #170 |
| AURUM UNITAS | `~/Veltrix-Puritas/aurum-unitas` | **`9b5adda`** | Actual tip at pin time (ahead of historical `0342f36`) |
| CONGRESSUS | `~/Veltrix-Congressus/Veltrix-Native` | `a004ec6` | Dirty (~76); read-only |
| MERCATUS | `~/Veltrix-Mercatus/Veltrix-Native` | `5365c00` | Dirty (~29); read-only |
| Federation | `.../veltrix-federation` | `phase6-treaty` `3320691` | Read-only |
| Bridge | `.../Veltrix-Bridge` | `feature/windows-avalonia` `5126c4f` | Read-only; no MedCore edits |
| GENESIS DAY | `~/Veltrix-Genesis-Day/Veltrix-Native` | `5365c00` | Historical baseline |
| VERITAS | `~/Veltrix-Veritas` | non-git | Do not disturb |
| CONVERGENTIA | this workspace | `9ee46c1` | Active integration |

Machine-readable copy: [`../pins/SOURCES.json`](../pins/SOURCES.json).

## Hub #170 / SYNCHRONIA truth

Source: Hub handoff #170 + `~/Veltrix-Puritas/aurum-confluentia/reports/aurum-synchronia.txt` (tree @ `0342f36`).

**PASS (with runtime honesty):**

- `vlens_congress` = PASS | `host-congressus`
- `bridge_exec` = PASS | `external-execution` | host `192.168.64.3`
- `vtx_lifecycle` = PASS | `native-live` | `live_market=0`
- `vhub_task` = PASS | `host-mcp` authority; Native `veltrix.hub` minimal discovery PASS (`HUB_SVC_OK`) — not a task queue
- `prisma_docs` = PASS | `host-bridge`
- OPERA relation / encrypt / archive / vita isolation = PASS | `native-live` (on AURUM tree)

**NOT_PASS / NOT_INTEGRATED:**

- `persona_file=NOT_INTEGRATED`
- `hybrid_full_loop=NOT_PASS`
- `native_full_loop=NOT_PASS`
- `chapter31_charter=NOT_PASS`
- Native-on-AURUM Prisma/Persona = BLOCKED (`9fed4a6` lacks MEMORIA 74/75)

## VERITAS open items (do not close via local review)

From SHARED “VERITAS 独立复测阶段记录” (2026-12-08, kimi):

- Scope: independent retest workspace; not full ecosystem clearance
- Open: **VRT-DEF-010** (zeroize), **VRT-DEF-012** (`remote_persisted != remote_delivered`), ScreenLens P0 / related P1
- No unified production image; QEMU HVF prototypes only
- Development-side pass ≠ VERITAS independent pass

## Historical references (not pin replacements)

- Persona host build note: `060a4c2`; guest/native notes: `1aa7d5e`; later records `13929d8` / `9ee46c1`
- AURUM SYNCHRONIA charter cite: `0342f36` (still CONFLUENTIA HEAD; UNITAS has moved to `9b5adda`)

## Gates

- MEMORIA static + runtime: **PASS** (`MEMORIA_OK`) — [`MEMORIA-VERIFICATION.md`](MEMORIA-VERIFICATION.md).
- Prisma system service MVP: **PASS** (`PRISMA_SVC_OK`) — [`PRISMA-SERVICE-REPORT.md`](PRISMA-SERVICE-REPORT.md); evidence `reports/prisma-svc-runtime-20261208.txt`.
- Next: Prisma SHM multi-app request path; then Persona system service.
