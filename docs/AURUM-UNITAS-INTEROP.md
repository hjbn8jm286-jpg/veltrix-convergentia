# AURUM IV — UNITAS ↔ CONVERGENTIA Interop

## Pins

| Side | Path | HEAD (2026-12-08) |
|------|------|-------------------|
| VOS CONVERGENTIA Native | `~/Veltrix-Convergentia/Veltrix-Native` | `9ee46c1` |
| AURUM CONFLUENTIA | `~/Veltrix-Puritas/aurum-confluentia` | `0342f36` |
| AURUM UNITAS | `~/Veltrix-Puritas/aurum-unitas` | `9b5adda` |
| AURUM Native tip (blocked) | `~/Veltrix-Puritas/Veltrix-Native` `aurum-vox` | `9fed4a6` (no 74/75) |

## Responsibility split

| Concern | Owner |
|---------|-------|
| Native MEMORIA (74/75), Prisma EL0/service, Persona system runtime | VOS / CONVERGENTIA |
| Common identity + Capability binding | VOS |
| Minimal Native VHub task surface + Host Hub authority sync | VOS |
| VITA / OPERA product logic, dual-mode UX, Chapter-31 business closure | AURUM IV |
| Private/professional key domains (VITA vs OPERA) | AURUM IV (must remain isolated) |
| Host CONGRESSUS meeting until Native V-Lens complete | AURUM + existing MeetingService (honest `host-congressus`) |
| Bridge external execution | Bridge node + Host Bridge gate (not claimed as Native) |

## REQ-SYNC status (from Hub #170 / synchronia report)

| Req | Result | Runtime | CONVERGENTIA action |
|-----|--------|---------|---------------------|
| REQ-SYNC-VLENS-001 | PASS | host-congressus | Expose reusable meeting API; do not invent a second meeting stack |
| REQ-SYNC-BRIDGE-001 | PASS | external-execution @ 192.168.64.3 | Re-verify IP/gate each use; never label as Native |
| REQ-SYNC-PRISMA/PERSONA-001 | Native path live on Convergentia; AURUM product wire open | host still on AURUM tip `9fed4a6`; Convergentia `veltrix.prisma` abi2+payload + `veltrix.persona` abi2 SHM | Ref clients PASS (`UNITAS_PRISMA_CLIENT_OK`, `UNITAS_PERSONA_CLIENT_OK`); wire guide `docs/UNITAS-WIRE-GUIDE.md` |
| Chapter-31 hybrid/native/charter | NOT_PASS | — | Drive after Persona file subject + Prisma native path |
| Native veltrix.hub | MINIMAL PASS (`HUB_SVC_OK`) | host-mcp authority | Native discovery only; AUTHORITY=`host-mcp`; no second task queue |

## ABI notes for joint work

- `AURUM_OP_OPERA = 29`, surface `28` — defined on AURUM trees (`crates/abi`); do not collide with VTX ops **17–19** (IPC authority frozen).
- MEMORIA: `SYS_ANON_MAP=74`, `SYS_ANON_UNMAP=75` on Convergentia/Universalis guest; **absent** on `aurum-vox` `9fed4a6`.
- AURUM must not ship a parallel Prisma/Persona runtime; VOS must not hard-code AURUM-only service semantics into generic cores.

## Handoff protocol

1. VOS publishes service registry row + ABI version + evidence path.
2. AURUM wires UNITAS against that version and files REQ-SYNC evidence under its deliveries.
3. Both sides Hub `bus_post` with project `convergentia` / `aurum-unitas`; no silent HEAD moves without pin update.
