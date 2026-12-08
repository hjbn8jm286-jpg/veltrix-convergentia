# UNITAS wire guide (Convergentia → AURUM)

Date: 2026-12-08  
Audience: AURUM UNITAS / CONFLUENTIA engineers  
Constraint: this file lives under `~/Veltrix-Convergentia` only — **do not** treat it as a write into `puritas-maintenance`.

## Native services ready for consume

| Service | ABI | Evidence |
|---------|-----|----------|
| `veltrix.prisma` | abi_rev=4 SHM + APPEND/GRANT/REVOKE/RECOVER | `UNITAS_PRISMA_CLIENT_OK`, `PRISMA_SVC_OK`, `PRISMA_PORTABLE_OK` |
| `veltrix.persona` | abi_rev=5 SHM + GRANT_PUT/QUERY/REVOKE store | `PERSONA_SVC_OK`, `UNITAS_PERSONA_CLIENT_OK` |

Reference guest binaries (copy pattern, do not fork cores):

- `/bin/u_unitas_prisma_client`
- `/bin/u_persona_svc_probe`

## OPERA doc backend switch (suggested)

Today UNITAS `opera_ops` / `opera_foundation` report `prisma=0|backend=aurum-opera-doc-v1`.

On Convergentia guests (MEMORIA 74/75 + `veltrix.prisma` online):

1. Lookup `veltrix.prisma`; PING expects `PRISMA` + `4`.
2. CREATE with SHM: path/password/partition/name + **payload** = document body bytes.
3. REPLACE for edits; APPEND/GRANT/REVOKE/RECOVER for portable ops; OPEN_READ/VERIFY with **subject** (default `owner`).
4. Surface honesty: `prisma=1|backend=veltrix.prisma`.

Keep host-bridge path when service absent (AURUM tip `9fed4a6` without 74/75).

## persona_file switch (suggested)

1. Lookup `veltrix.persona`; PING `PERSONA` + `5`.
2. RUN_LOOP / RESUME with SHM `PERS` + state path under `/data/`.
3. GRANT_PUT / GRANT_QUERY for persistent grants; GRANT_REVOKE to mark matching grants revoked (persists); GRANT_CHECK for ephemeral blob.
4. Do not embed a second `persona-core` Runtime in AURUM apps.

## REQ-SYNC checklist (AURUM deliveries)

See also `docs/AURUM-PRODUCT-HANDOFF.md`. **Ref client PASS ≠ product PASS.**

- [ ] Pin Convergentia EFI + BootFS SHA from latest Hub handoff
- [ ] Guest log shows `prisma=1 backend=veltrix.prisma` for OPERA doc path
- [ ] Guest log shows `veltrix.persona` for file-subject loop (when wired)
- [ ] Product revoke path evidence
- [ ] Meeting subject via host MeetingService (no second MeetingService)
- [ ] VHub task honesty (Host MCP owns queue)
- [ ] Hub `bus_post` project `aurum-unitas` with evidence paths
- [ ] Leave `production_clearance=false`, `live_market=0`

## Snippet (EL0 SHM header — Prisma CREATE with payload)

```text
[0..4]=PRSM  [4]=4  [5]=0
[6..8]=path_len  [8..10]=pw_len  [10..12]=part_len
[12..14]=name_len  [14..16]=payload_len  [16..18]=subject_len
[18..]= path || password || partition || name || payload || subject
```

Full reference implementation: `userspace/apps/src/u_unitas_prisma_client.rs`.
