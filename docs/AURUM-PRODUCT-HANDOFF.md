# AURUM product handoff — CONSOLIDATIO

Date: 2026-12-08  
From: Veltrix OS / Convergentia (VOS)  
To: UNITAS / AURUM product owners  
`production_clearance=false` · `live_market=0`

## Gate (read carefully)

**Reference client PASS ≠ product PASS.**

Convergentia shipped Native services + UNITAS *reference* EL0 clients. AURUM product trees (`aurum-unitas`, `aurum-confluentia`, etc.) are **not** modified by this program. Product wire evidence must come from AURUM deliveries.

## Frozen consume package

| Item | Location |
|------|----------|
| Wire guide | `docs/UNITAS-WIRE-GUIDE.md` |
| ABI freeze | `docs/ABI-FREEZE-NOTES.md` |
| Pins | `pins/SHA256SUMS`, `pins/SOURCES.json` |
| Persona report | `docs/PERSONA-SERVICE-REPORT.md` (abi**5** + GRANT_REVOKE) |
| Prisma report | `docs/PRISMA-SERVICE-REPORT.md` (abi**4** portable ops) |
| Hub CATALOG | `prisma=4,persona=5,hub=2` · AUTHORITY=`host-mcp` |

## Required AURUM evidence (their deliveries)

| # | Evidence |
|---|----------|
| 1 | OPERA doc path → Native `veltrix.prisma` (`prisma=1\|backend=veltrix.prisma`) |
| 2 | `persona_file` → `veltrix.persona` (abi5 SHM + store) |
| 3 | Revoke path exercised in product (Persona GRANT_REVOKE and/or Prisma REVOKE) |
| 4 | Meeting subject uses existing host MeetingService (no second MeetingService) |
| 5 | VHub task honesty: cancel/resume remain Host MCP; Native hub is directory only |

## Explicit non-actions (VOS)

- Do **not** edit `aurum-unitas` / `aurum-confluentia` / other unhanded trees from Convergentia.
- Do **not** edit `puritas-maintenance`.
- Do **not** claim Chapter-31 or product PASS from ref-client logs alone.
