# Federation / Treaty inventory — CONSOLIDATIO (docs + smoke only)

Date: 2026-12-08  
Rule this round: **no new federation stacks**; glue = docs + smoke against services already on seed.

## Already on Convergentia seed

| Surface | Binary / service | Notes |
|---------|------------------|--------|
| Federation svc | `veltrix.federation` / `/bin/svc_federation` | v_init slot; Treaty HPKE path for V-Mail |
| V-Mail | `svc_vmail`, `u_vmail_*` | SMTP still `E_NOSYS`; Treaty opaque storage |
| Fed UI / agent | `u_fed_gui`, `u_fed_agent` | Probes federation as system-wide comms |
| Shell | `v_shell` `vmail fed *` | Live status / HPKE send via federation svc |
| Bridge | MedCore Bridge scripts | **read-only**; node `192.168.64.3` = `BRIDGE_BLOCKED` |
| External pin | `Documents/ChatGPT/veltrix-federation` `phase6-treaty` | read-only source |

## This round

- Inventory only (this file).
- Bridge honesty: `docs/BRIDGE-STATUS.md` — do not inherit historical PASS.
- When Bridge returns: re-verify using existing scripts; never edit MedCore.

## Non-claims

No new RSFA/Treaty service; no Native rewrite of federation; `production_clearance=false`.
