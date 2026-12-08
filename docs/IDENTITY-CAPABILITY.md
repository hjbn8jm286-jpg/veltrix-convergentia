# Identity & Capability — CONVERGENTIA notes

Date: 2026-12-08  
Status: design/binding notes for OS services; not a new identity stack.

## Principles

1. **Capability grant ≠ subject registration ≠ process identity.**  
2. Prisma/Persona cores already encode subject/grant rules — VOS services wrap them; do not re-implement.  
3. AURUM private/professional domains (VITA vs OPERA) stay product-side; OS services must not leak cross-domain by default.  
4. Host Hub (`host-mcp`) remains task authority; `veltrix.hub` only discovers.

## Binding today

| Layer | Mechanism |
|-------|-----------|
| Process | EL0 pid + spawn grants (`SPAWN_GRANT_SVC_*`) |
| Service | `SYS_SVC_REGISTER` / `LOOKUP` name |
| Prisma object | password + partition + witness `.auth` (KDF2) |
| Persona | VID session + grant/revoke in `persona-core` |
| Hub task | Host MCP only |

## Discovery

`veltrix.hub` OP_CATALOG returns static ABI directory:  
`prisma=4,persona=5,hub=2` — not a live health probe of peers.

`veltrix.persona` GRANT_CHECK (ephemeral) + GRANT_PUT/QUERY (VFS `PGRANT1` store).

## Next (not started)

- Cap-bound client tokens for multi-app Prisma/Persona beyond SHM transfer
- Optional Hub read-only mirror of Host task status (still sourced from Host)
