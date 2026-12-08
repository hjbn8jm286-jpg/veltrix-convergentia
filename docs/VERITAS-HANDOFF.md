# VERITAS Handoff Template — CONVERGENTIA

## Status

Prep phase. **No candidate image submitted for independent VERITAS rebuild yet.**

Development smoke (not VERITAS): `reports/smoke-services-20261208.txt` → `SMOKE_OK` covering Prisma / UNITAS Prisma / Persona / UNITAS Persona / Hub. Pins: `pins/SHA256SUMS`, `pins/SOURCES.json` evidence block. Chapter-31 driver checklist: `docs/CHAPTER-31-DRIVER.md` (still NOT_PASS for charter).

## When ready, provide

1. Final integration commit SHA on `convergentia-integration`
2. Source pin file `pins/SOURCES.json`
3. EFI SHA-256 + BootFS SHA-256 + `SHA256SUMS`
4. Reproducible build script + toolchain versions
5. Development-side FULL-REGRESSION + LONG-SOAK reports (separate from VERITAS)
6. Explicit list of **not integrated** features
7. Rollback instructions to seed `9ee46c1` / PURITAS tip `3059e68`

## Already-open VERITAS items (carry forward)

Do not mark closed by development review:

- VRT-DEF-010 zeroize
- VRT-DEF-012 remote_persisted ≠ remote_delivered
- ScreenLens real loop P0 / related P1s
- No claim of Developer Preview or production

## Isolation

VERITAS continues in `~/Veltrix-Veritas`. CONVERGENTIA must not write that tree.
