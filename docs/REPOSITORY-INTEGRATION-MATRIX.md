# Repository Integration Matrix (draft)

Status key: `seed` | `reference` | `protected` | `product` | `audit` | `blocked-merge`

| ID | Tree | HEAD | Role in CONVERGENTIA | Merge policy |
|----|------|------|----------------------|--------------|
| CONV-NATIVE | `~/Veltrix-Convergentia/Veltrix-Native` | `9ee46c1` | Integration trunk | Active writes on `convergentia-integration` only |
| UNI-GUEST | `vos-guest` | `9ee46c1` | Seed origin | No write-back of integration commits without explicit export |
| UNI-HOST | `~/Veltrix-Universalis` | `13929d8` | prisma-core / persona-core source | Archive/copy into `host-packages`; no force-push |
| PURITAS-MAINT | `puritas-maintenance` | `3059e68` | Protected maintenance tip | **No direct edits**; future merge needs auth + full gates |
| AURUM-VOX | `aurum-vox` | `9fed4a6` | Current AURUM OS tip | Reference; missing MEMORIA → do not treat as Prisma-ready |
| CONFLUENTIA | `aurum-confluentia` | `0342f36` | SYNCHRONIA evidence | Product; dirty deliveries OK in place; do not overwrite |
| UNITAS | `aurum-unitas` | `9b5adda` | UNITAS product | Product; interface via docs/Hub |
| HORIZON | `horizon-0.3.0` | `12237cc` | Desktop baseline | Cherry-pick only with ABI audit |
| SOVEREIGNTY | `sovereignty-0.4.0` | `0780fc4` | Federation/domain component | Cherry-pick only with ABI audit |
| CONGRESSUS | `congressus-0.0.6` | `a004ec6` | V-Lens host meeting | Dirty; API reuse only |
| MERCATUS | `vtx-mercatus` | `5365c00` | VTX economy | Dirty; ledger authority reuse, no second ledger |
| FEDERATION | `phase6-treaty` | `3320691` | RSFA/SBA/Treaty | Read-only glue |
| BRIDGE | Bridge repo | `5126c4f` | SBA / external exec | Read-only; MedCore untouchable |
| VERITAS | `~/Veltrix-Veritas` | n/a | Independent acceptance | No interference |
| INTEGRATION-OLD | `vos-puritas-integration` | `3059e68`+dirty | Historical candidate | Diff only |

## Incremental intake order

1. MEMORIA (present on seed)  
2. Prisma system service  
3. Persona system service  
4. Identity / Capability  
5. Service discovery  
6. SDK/ABI freeze notes — **draft** `ABI-FREEZE-NOTES.md` (working freeze)  
7. Native VHub minimal — **PASS** discovery (`HUB_SVC_OK`); Host MCP remains authority  
8. Federation/Bridge glue  
9. V-Lens meeting interface  
10. VTX resource face  
11. Unified candidate image + Chapter-31 HYBRID/NATIVE  
