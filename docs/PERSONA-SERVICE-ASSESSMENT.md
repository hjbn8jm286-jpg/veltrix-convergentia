# Persona Service Assessment — CONVERGENTIA

Date: 2026-12-08  
Depends on: Prisma SHM path stable (`veltrix.prisma` abi_rev=2, `PRISMA_SVC_OK`)

## What exists (do not rebuild / do not fork)

| Asset | Location | Class |
|-------|----------|-------|
| `persona-core` | UNIVERSALIS pin → `host-packages/persona-core` | shared core |
| Guest selftest | `/bin/u_persona` (`userspace/apps/src/u_persona.rs`) | native-component |
| Architecture docs | `host-packages/docs/PERSONA-*.md` | design |

No `svc_persona` / `veltrix.persona` in seed registry. Shell-launched `u_persona` intentionally stays out of the init service table (Horizon service-count stability; see PERSONA-ARCHITECTURE).

## Gap vs charter

AURUM still marks `persona_file` / file-subject path as NOT_INTEGRATED. Multi-app callers need a **thin** registered service wrapping `persona-core`, same pattern as `svc_prisma` — not a second Runtime copy, not AURUM-only fork.

## Recommended thin skeleton (next increment)

Mirror Prisma:

1. `svc_persona` — `SYS_SVC_REGISTER("veltrix.persona")`; hybrid heap; PING (`PERSONA` + abi_rev) + STAT only first
2. SHM request blob for path/subject/grant material (do not stuff credentials in 48-byte IPC)
3. Ops later: LOOP / RESUME / GRANT-check (map to existing `persona_core::scenario`); refuse L3/L4
4. `u_persona_svc_probe` as second consumer without embedding core in the probe
5. `v_init` slot only after probe green — **kernel EFI rebuild required** when adding init entry
6. Keep `/bin/u_persona` as self-test; do not remove

## Non-goals for skeleton

- Models / L3 / L4
- Changing Horizon service ABI beyond new name registration
- `production_clearance` or `live_market` claims
- Editing `puritas-maintenance`

## Decision

**Implemented** 2026-12-08 as thin `veltrix.persona` (abi_rev=1): PING / STAT / RUN_LOOP / RESUME. Evidence `PERSONA_SVC_OK` — see `PERSONA-SERVICE-REPORT.md`. SHM multi-app request path and AURUM file-subject wiring remain follow-ups.
