# VTX freeze notes — CONSOLIDATIO

Date: 2026-12-08  
Service: `veltrix.vtx` (existing ledger; no new stack)

## Frozen IPC (budget / meter / resource)

| Tag | Op | Status |
|-----|-----|--------|
| 17 | `VTX_OP_METER_SYNC` | frozen semantics |
| 18 | `VTX_OP_BUDGET_SET` | frozen semantics |
| 19 | `VTX_OP_RESOURCE_LOG` | frozen semantics |

Reuse `svc_vtx.rs` + `u_vtx_test` / mercatus probes already on seed. Do not redefine tags.

## Market honesty

- `VTX_LIVE_MARKET_ENABLED = false` in `crates/vtx`
- Guest / CONSOLIDATIO: `live_market=0`
- Isolated test environment only (`VTX-TEST-ISOLATED`)

## Evidence

Host unit: `cargo test -p veltrix-vtx --test vtx_suite` asserts `!VTX_LIVE_MARKET_ENABLED`.  
Guest scripts: `Veltrix-Native/scripts/test_vtx.sh` (when disk allows full guest run).
