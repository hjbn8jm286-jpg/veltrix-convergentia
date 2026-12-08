# UNITAS ↔ veltrix.prisma reference client

Date: 2026-12-08  
Service: `veltrix.prisma` abi_rev=`3` (SHM `PRSM` + subject + REPLACE)  
Guest binary: `/bin/u_unitas_prisma_client`  
Evidence: `reports/unitas-prisma-abi3-20261208.txt` → **`UNITAS_PRISMA_CLIENT_OK`**

## Purpose

Publish a Native-side reference for AURUM UNITAS to replace host-bridge `prisma-opera-bridge` when running on CONVERGENTIA seed (MEMORIA 74/75 present). Does **not** edit `aurum-unitas` trees; AURUM wires against this ABI and files REQ-SYNC evidence under its deliveries.

## Contract (consume)

| Step | IPC | Notes |
|------|-----|--------|
| Lookup | `SYS_SVC_LOOKUP("veltrix.prisma")` | wait ≤5s |
| PING | tag 1 | body `PRISMA` + abi_rev `2` |
| CREATE / OPEN_READ / VERIFY | tags 2 / 3 / 8 | require SHM cap; layout in `PRISMA-SERVICE-REPORT.md` |
| Marker | guest log | `prisma=1 backend=veltrix.prisma` (vs OPERA host `prisma=0`) |

Probe path: `/data/unitas-opera.prsm` (demo only). Production passwords must stay in SHM, never in IPC bytes.

## Pins

- Convergentia Native seed: `9ee46c1` lineage under `~/Veltrix-Convergentia`
- EFI SHA-256 (this increment): `c1a3cc93203d0139b13c4c32145e198da35266e71365186f1648836a8221ae3b`
- BootFS SHA-256: `9d76f43e9a971196dc2dc3d98599c1534565cdca9f6b985e4cdbab6ae3f295bc`
- Still `production_clearance=false`, `live_market=0`

## AURUM next (their side)

1. Point OPERA doc backend at this client pattern when guest is Convergentia.
2. Keep `aurum-opera-doc-v1` honesty on trees without `veltrix.prisma`.
3. Hub `bus_post` project `aurum-unitas` when REQ-SYNC-PRISMA evidence lands.
