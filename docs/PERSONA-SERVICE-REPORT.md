# Persona Service Report — CONVERGENTIA / CONSOLIDATIO

Date: 2026-12-08  
Service: `veltrix.persona` abi_rev=**5**

## Implemented

| Item | Status |
|------|--------|
| RUN_LOOP / RESUME | SHM path |
| GRANT_CHECK | ephemeral single-grant ALLOW/DENY |
| GRANT_PUT | append grant into VFS store (`PGRANT1`) |
| GRANT_QUERY | query against store |
| GRANT_REVOKE | mark matching grants revoked via `revoke_matching`; persist; never delete entity/process |
| Runtime | **`PERSONA_SVC_OK`** — abi5 revoke + cold-disk DENY |
| UNITAS ref | **`UNITAS_PERSONA_CLIENT_OK`** (abi5 PUT/QUERY/REVOKE) |

### IPC

| Tag | Op | Notes |
|-----|-----|--------|
| 1 | PING | `PERSONA` + `5` |
| 2 | RUN_LOOP | path SHM |
| 3 | RESUME | path SHM |
| 4 | GRANT_CHECK | ephemeral blob |
| 5 | GRANT_PUT | path + grant @128 |
| 6 | GRANT_QUERY | path + query @128 |
| 7 | GRANT_REVOKE | path + subject/target/part/action @128 → `OK` / `E_NONE` |
| 10 | STAT | `online` |

Tags 1–6/10 semantics unchanged from abi4; abi_rev bumped for additive REVOKE.

### Grant store

File magic `PGRANT1` + `count` u32 + ≤32×51-byte records. Missing file = empty store (QUERY → DENY).  
REVOKE sets `revoked=1` in matching records (subject+target+action) and rewrites the store.

## Evidence

- BootFS/EFI: `pins/SHA256SUMS` (refresh after pack)
- Cold relaunch: `u_persona_revoke_cold_probe` on same data disk
- `production_clearance=false`, `live_market=0`

## Remaining

- AURUM `persona_file` product wire (their evidence)
