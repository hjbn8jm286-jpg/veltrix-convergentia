# CONVERGENTIA — INTEGRATION STANDBY

Date entered: 2026-12-08  
Authority: accept CONSOLIDATIO development-side phase close; enter integration standby.  
`production_clearance=false` · `live_market=0`

## Retained (do not regress)

| Asset | Status |
|-------|--------|
| `SMOKE_OK` | retained (`reports/smoke-consolidatio-20261208.txt`) |
| Prisma portable abi4 | retained (`PRISMA_PORTABLE_OK`) |
| UNITAS ref clients abi4/5 | retained |
| Hub honesty (AUTHORITY=`host-mcp`, task cancel/resume `E_NOSYS`) | retained |
| Pins | `pins/SHA256SUMS`, `pins/SOURCES.json` — current tip |

Current pins:

- EFI `fec828b4a221703e06e39c95c51563e60e1ef81f99f4b537a44594c677a42a2e`
- BootFS `61faf39f60075aa1ba28e35a0ef8d8fff20cebf86e05a33d967c5619a86bbaa3`
- CATALOG `prisma=4,persona=5,hub=2`
- Native tip `322b23d` (seed `9ee46c1` + CONSOLIDATIO)

## External waits

1. **AURUM product evidence** — see `docs/AURUM-EVIDENCE-BOARD.md`. Hub summaries alone do **not** clear BLOCKED.  
2. **Bridge** — remain **BRIDGE_BLOCKED**. No mock node. No pointless re-probe. After authorized real node restore: connect → restricted exec → result return → gate close → credential revoke.  
3. **Final integration** (only after deps + explicit authorization): pin all sources → unified candidate image → Ch31 HYBRID → NATIVE → Charter → full historical regression → ≥14400s soak → VERITAS handoff.

## Stop new development

- Do not rebuild existing system services.  
- Do not spend model quota on speculative coding.  
- Do not modify other engineering worktrees.  
- Do not merge into Puritas mainline.  
- Do not claim Chapter-31 / product / clearance PASS early.

Await external dependencies and next-phase authorization.
