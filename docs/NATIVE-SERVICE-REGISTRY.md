# Native Service Registry (draft)

Honesty: rows marked `host-*` / `external-*` / `not-integrated` are **not** native-complete.

| Service | Name / path | Runtime (now) | On Convergentia seed `9ee46c1` | Notes |
|---------|-------------|----------------|--------------------------------|-------|
| MEMORIA | `SYS_ANON_MAP/UNMAP` 74/75 | native-live | Present @ `9ee46c1` | Runtime `MEMORIA_OK` 2026-12-08; evidence `reports/memoria-runtime-20261208.txt` |
| Prisma guest selftest | `/bin/u_prisma` + `prisma-core` | native-component | Present; KDF2 in MEMORIA suite | Keep as self-test |
| Prisma host CLI | Universalis `prisma` @ `13929d8` | host-bridge | Archived core + CLI | AURUM SYNCHRONIA still uses this |
| Prisma system svc | `veltrix.prisma` / `/bin/svc_prisma` | native-live (abi_rev=3) | **PASS** `PRISMA_SVC_OK` abi3 2026-12-08 | subject + REPLACE; SHM `PRSM` |
| UNITAS Prisma client | `/bin/u_unitas_prisma_client` | native-component (reference) | **PASS** abi3 2026-12-08 | CREATE/REPLACE/READ; `UNITAS-WIRE-GUIDE.md` |
| Persona selftest | `/bin/u_persona` + `persona-core` | native-component | Present | Keep as self-test |
| Persona system svc | `veltrix.persona` / `/bin/svc_persona` | native-live (abi_rev=5) | **PASS** `PERSONA_SVC_OK` abi5 2026-12-08 | GRANT_REVOKE + cold DENY; see PERSONA-SERVICE-REPORT |
| UNITAS Persona client | `/bin/u_unitas_persona_client` | native-component (reference) | **PASS** abi4 2026-12-08 | path + grant store |
| VTX | `veltrix.vtx` | native-live on AURUM | Inherit; ops 17–19 frozen for IPC | `live_market=0` |
| V-Mail | native mail stack | native-component | Present in history; not revalidated this prep | — |
| V-Lens Entity | entity IPC | native-component | Historical | — |
| V-Lens Congress | MeetingService | host-congressus | Reuse; Native meeting UNIMPLEMENTED unless proven | Hub #170 PASS on host |
| VHub | `veltrix.hub` / `/bin/svc_hub` | native-live (minimal) + host-mcp authority | **PASS** `HUB_SVC_OK` 2026-12-08 | AUTHORITY=`host-mcp`; not a task queue — `VHUB-SERVICE-REPORT.md` |
| Federation | RSFA/SBA | native-live (AURUM matrix) | Glue later | — |
| Bridge | Host Bridge + Linux node | external-execution | `192.168.64.3` last PASS; re-probe each use | Never claim Native |
| svc lookup | `SYS_SVC_REGISTER/LOOKUP` 24/25 | native-live | Present | Discovery must expose version/ABI/health |

## Registration rules

1. Do not register a service as `native-live` without evidence on the **same** candidate image.  
2. Do not treat string presence in bootfs as completion.  
3. Capability grant ≠ subject registration ≠ process identity.  
