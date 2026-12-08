# CONSOLIDATIO — Status Board

Date opened: 2026-12-08  
Program: VELTRIX OS — CONVERGENTIA consolidation  
Phase: **INTEGRATION STANDBY** (dev close accepted) — see `docs/INTEGRATION-STANDBY.md`  
`production_clearance=false` · `live_market=0`

## Frozen baseline (protect)

| Asset | Version / pin | Evidence |
|-------|---------------|----------|
| Seed HEAD | `9ee46c1` | worktree `convergentia-integration` |
| MEMORIA | SYS 74/75 | `MEMORIA_OK` |
| `veltrix.prisma` | abi **4** (portable ops) | `PRISMA_SVC_OK` / `PRISMA_PORTABLE_OK` |
| `veltrix.persona` | abi **5** (GRANT_REVOKE) | `PERSONA_SVC_OK` |
| `veltrix.hub` | abi **2** | `HUB_SVC_OK`, AUTHORITY=`host-mcp` |
| UNITAS ref clients | present | Prisma/Persona client OK |
| EFI SHA-256 | `fec828b4a221703e06e39c95c51563e60e1ef81f99f4b537a44594c677a42a2e` | `pins/SHA256SUMS` |
| BootFS SHA-256 | `61faf39f60075aa1ba28e35a0ef8d8fff20cebf86e05a33d967c5619a86bbaa3` | `pins/SHA256SUMS` |

### Compatibility rule

Additive opcodes only via **new `abi_rev`**. Never redefine existing tag semantics. Update Hub CATALOG + wire guide the same day.

## Gate board

| Gate | Status |
|------|--------|
| Baseline freeze | **OPEN→PASS** this packet |
| Persona GRANT_REVOKE | PASS (abi5) |
| Prisma portable APPEND/GRANT/REVOKE/RECOVER | PASS (abi4) |
| AURUM product wire evidence | **BLOCKED** — #200/#205/@9fae462 seen but **not pin-applicable** (`docs/AURUM-EVIDENCE-BOARD.md`) |
| Bridge | **BRIDGE_BLOCKED** — await authorized real node; no mock; no spam re-probe |
| VTX / VHub honesty | PASS — hub task E_NOSYS; VTX IPC 17–19 freeze + `live_market=0`; light guest `LIGHT_SURFACES_OK` |
| V-Lens meeting adapter contract | DRAFT — `docs/VLENS-MEETING-ADAPTER.md` (no second MeetingService) |
| Unified candidate worktree | OPENED — `candidate/INTAKE.md` (cherry-pick log; no blind merge) |
| Chapter-31 HYBRID/NATIVE/Charter | **BLOCKED** — `docs/CHAPTER-31-STATUS.md` |
| Full same-image regression | BLOCKED |
| 14400s soak | BLOCKED |
| VERITAS submit | BLOCKED |

## Red lines

No new strategic system services; no `puritas-maintenance` edits; no AURUM product-tree edits; no MedCore/VERITAS writes; no fake Chapter-31 PASS; ref client ≠ product PASS.
