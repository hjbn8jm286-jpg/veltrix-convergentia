# Chapter-31 driver — CONVERGENTIA (prep)

Date: 2026-12-08  
Status: **driver checklist only** — hybrid/native/charter remain NOT_PASS until AURUM wires product loops.  
See also: `docs/CHAPTER-31-STATUS.md` (CONSOLIDATIO formal BLOCKED).

## Preconditions now true on Convergentia

| Gate | Status |
|------|--------|
| MEMORIA 74/75 | PASS (`MEMORIA_OK`) |
| `veltrix.prisma` abi4 portable | PASS (`PRISMA_PORTABLE_OK`) |
| UNITAS Prisma ref client | PASS (`UNITAS_PRISMA_CLIENT_OK`) |
| `veltrix.persona` abi5 + REVOKE | PASS (`PERSONA_SVC_OK`) |
| UNITAS Persona ref client | PASS (`UNITAS_PERSONA_CLIENT_OK`) |
| `veltrix.hub` + task honesty | PASS (`HUB_SVC_OK`, cancel/resume `E_NOSYS`) |

## Still blocked / external

| Gate | Owner | Note |
|------|-------|------|
| OPERA product backend migration | AURUM | follow `UNITAS-WIRE-GUIDE.md` |
| `persona_file` product path | AURUM | still host-persona on UNITAS tip |
| Meeting / V-Lens Congress | AURUM + host-congressus | do not invent second meeting stack |
| Bridge re-probe | Bridge | IP not permanent |
| VERITAS independent rebuild | VERITAS | no candidate submitted yet |

## Suggested AURUM evidence sequence

1. Guest on Convergentia EFI/BootFS pins from `pins/SOURCES.json` evidence
2. OPERA doc CREATE/READ via `veltrix.prisma` → log `prisma=1`
3. File-subject loop via `veltrix.persona` → log `runtime=veltrix.persona`
4. Hub authority check via `veltrix.hub` AUTHORITY → `host-mcp`
5. File REQ-SYNC under UNITAS deliveries; Hub `bus_post` project `aurum-unitas`

## Non-claims

- Not Chapter-31 PASS
- Not production / Developer Preview
- `production_clearance=false`, `live_market=0`
