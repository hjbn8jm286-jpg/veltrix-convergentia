# ABI freeze notes — CONVERGENTIA / CONSOLIDATIO

Date: 2026-12-08  
Status: **CONSOLIDATIO baseline freeze** — not a production freeze; `production_clearance=false`.

CONSOLIDATIO may **bump** abi_rev for additive opcodes only. See `docs/CONSOLIDATIO.md`.

## Baseline at CONSOLIDATIO open (protect semantics)

| Service | abi_rev at open | Contract doc |
|---------|-----------------|--------------|
| `veltrix.prisma` | **3** | CREATE/REPLACE/OPEN_READ/VERIFY — tags 1–4/8/10 semantics frozen |
| `veltrix.persona` | **4** | RUN_LOOP/RESUME/GRANT_CHECK/PUT/QUERY — tags 1–6/10 semantics frozen |
| `veltrix.hub` | **2** | PING/AUTHORITY/CATALOG/STAT; AUTHORITY=`host-mcp` |

Hub CATALOG at open: `prisma=3,persona=4,hub=2`.  
Live after Persona revoke + Prisma portable: `prisma=4,persona=5,hub=2`.

## Compatibility rules

1. Bumping abi_rev is a **breaking** consumer change; update CATALOG + wire guide same day.
2. Do not invent parallel Prisma/Persona cores in AURUM.
3. Host MCP remains sole Hub **task** authority.
4. MEMORIA syscalls 74/75 required; AURUM tip `9fed4a6` without them stays blocked for Native path.

## Not frozen

- Prisma portable APPEND/GRANT/REVOKE/RECOVER
- Persona in-store revoke opcode
- Chapter-31 charter PASS
- Bridge IP / VERITAS candidate image
