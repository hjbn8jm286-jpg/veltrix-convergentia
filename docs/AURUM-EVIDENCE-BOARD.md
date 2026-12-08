# AURUM product evidence board — INTEGRATION STANDBY

Date: 2026-12-08  
Owner of product wire: AURUM UNITAS  
Verifier: CONVERGENTIA (read-only against current Pins)  
Rule: **不得仅凭其他工程的 PASS 摘要解除 BLOCKED。**

## Current CONVERGENTIA Pins (must match for applicability)

| Pin | Value |
|-----|--------|
| Native tip | `322b23d` (seed `9ee46c1` + CONSOLIDATIO) |
| CATALOG | `prisma=4,persona=5,hub=2` |
| EFI SHA-256 | `fec828b4a221703e06e39c95c51563e60e1ef81f99f4b537a44594c677a42a2e` |
| BootFS SHA-256 | `61faf39f60075aa1ba28e35a0ef8d8fff20cebf86e05a33d967c5619a86bbaa3` |
| Prisma IPC (this tip) | tags 1=PING … 5=APPEND 6=GRANT 7=REVOKE 8=VERIFY 9=RECOVER 10=STAT; SHM `PRSM` abi_rev=**4** |
| Persona IPC (this tip) | abi_rev=**5** + GRANT_REVOKE tag 7 |
| Hub | abi_rev=**2**; AUTHORITY=`host-mcp`; Native does **not** own task queue |

## Requested from AURUM UNITAS (complete packet)

| ID | Request | Status vs current Pins | Notes |
|----|---------|------------------------|-------|
| A1 | Full source commit for **`9fae462`** | **SEEN** tip exists (`9fae4623059f5824…`) on `aurum-unitas` | Commit message/docs present; **not** accepted as product PASS for Convergentia until A2–A7 verified on **these** pins |
| A2 | Hub **#200** original product log | **SEEN** bus text + `deliveries/UNITAS-SIGILLUM/logs/unitas-native-completion.txt` | Summary claims PASS; **insufficient alone** to clear BLOCKED |
| A3 | Native Prisma actual call evidence | **BLOCKED — pin mismatch** | SIGILLUM ABI table uses different opcode map (STATUS/CREATE/READ/APPEND=4/GRANT=5/…/RESTORE=7) vs Convergentia abi4 (`OPEN_READ=3`,`APPEND=5`,`GRANT=6`,`REVOKE=7`,`RECOVER=9`). EFI/BootFS in #205 (`a0501f70…` / `12ccd1da…`) **≠** current Pins. Need reproduce on Convergentia EFI/BootFS or explicit ABI bridge proof |
| A4 | `persona-file-meet` full business evidence | **BLOCKED — incomplete for this tip** | #205 states Prisma revoke path, **not** independent Persona `GRANT_REVOKE` (abi5). Need full run log + subject/meeting path against current `veltrix.persona` abi5 **or** documented scoped exception |
| A5 | Native VHub actual task evidence | **BLOCKED — authority model clash risk** | #200/#205 claim `authority=opera_tasks+vhub_adapter` / native create-assign-result. Convergentia Hub honesty: AUTHORITY=`host-mcp`, cancel/resume `E_NOSYS`. Need raw logs proving no second task authority vs Host MCP |
| A6 | EFI & BootFS hashes used in product run | **BLOCKED — mismatch** | SIGILLUM/Hub: EFI `a0501f70…` BootFS `12ccd1da…`. Convergentia Pins: EFI `fec828b4…` BootFS `61faf39f…`. **Not applicable** to current image without re-run or hash reconciliation |
| A7 | ABI compatibility matrix (product ↔ Convergentia) | **BLOCKED — needs refresh** | Local draft `docs/ABI-COMPATIBILITY-MATRIX.md` + SIGILLUM `PRISMA-ABI-COMPATIBILITY.md` exist; opcode/layout diverge from abi4/5 CATALOG. Require matrix that maps UNITAS ops → Convergentia tags **or** freeze UNITAS to Convergentia wire guide |

## Formal product rows (unchanged gate semantics)

| # | Required evidence | Status | Owner |
|---|-------------------|--------|-------|
| 1 | OPERA → Native `veltrix.prisma` on **current** Pins | **BLOCKED** | AURUM |
| 2 | `persona_file` → `veltrix.persona` abi5 (or scoped waiver) | **BLOCKED** | AURUM |
| 3 | Product revoke path (Persona and/or Prisma) on current Pins | **BLOCKED** | AURUM |
| 4 | Meeting subject via host MeetingService | **BLOCKED** | AURUM + congressus |
| 5 | VHub task honesty (Host MCP owns queue) | **BLOCKED** | AURUM |

## Applicability verdict (2026-12-08)

**Hub #200 / #205 / SIGILLUM @9fae462 PASS summaries are NOT applicable to clear CONVERGENTIA BLOCKED rows** until A3–A7 are re-proven against current Pins (or Pins are explicitly rolled to a jointly frozen image under new authorization).

Artifacts path observed (read-only): `aurum-unitas/deliveries/UNITAS-SIGILLUM/`.  
VOS handoff: `docs/AURUM-PRODUCT-HANDOFF.md`, `docs/UNITAS-WIRE-GUIDE.md`.
