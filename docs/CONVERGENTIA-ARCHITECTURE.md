# CONVERGENTIA — Architecture

## Mission

System-level upgrade of VOS while preserving the independent microkernel, native desktop, and all valid historical engineering. Co-developed with **AURUM IV — UNITAS**, using AURUM’s real requirements to harden **generic** OS infrastructure — not an AURUM-only fork.

Highest goals: unify system baseline, native services, identity/permissions, subject runtime, and ecosystem interfaces; preserve per-application sovereignty.

## Roles

| Role | Owner | Trees |
|------|-------|-------|
| VOS system integration | Cursor (this program) | `~/Veltrix-Convergentia` |
| AURUM IV product (VITA/OPERA) | AURUM UNITAS track | `aurum-unitas` / `aurum-confluentia` |
| Independent acceptance | VERITAS | `~/Veltrix-Veritas` |

VOS owns: Native Prisma, Native Persona, common identity, minimal Native VHub, resource/capability plumbing, service compatibility.  
AURUM owns: VITA/OPERA product logic, private/professional boundaries, file-subject meeting UX, Chapter-31 business loop.  
Neither side re-implements the other’s core.

## Seed and strategy

```text
UNIVERSALIS guest 9ee46c1  -->  convergentia-integration (Native)
UNIVERSALIS host 13929d8   -->  host-packages (prisma-core, persona-core)
AURUM SYNCHRONIA/UNITAS    -->  interop contracts + Chapter-31 driver
puritas-maintenance 3059e68 -->  protected tip (merge only with explicit auth)
```

Incremental integration only. Each capability: source commit → dependency note → diff/ABI/security audit → authorization → build → regression → update matrices → rollback plan.

## Runtime honesty levels

| Level | Meaning |
|-------|---------|
| `native-live` | Runs inside VOS guest with real syscall/service path |
| `native-component` | Present in tree / linked; not full product loop |
| `host-bridge` | Host-side library or bridge; not Native completion |
| `external-execution` | Authorized out-of-guest executor (e.g. Linux Bridge) |
| `not-integrated` | Absent or stub; must not be registered as complete |

Name presence ≠ capability complete.

## Protected inheritances

GENESIS DAY, HORIZON, SOVEREIGNTY, PURITAS, V-Kernel, native desktop, V-Federation, Bridge, V-Mail, VTX, V-Lens, AURUM IV, Romantica, VOS SDK. No unauthorized regression; no replacement of still-valid architecture by cosmetic redesign.

## Red lines

No VOS rewrite; no MedCore edits; no AURUM private-domain leakage via global services; no dirty-tree overwrite; no VERITAS interference; no blind merges; no duplicate cores; no Git replacement; no fake native/unified image/tests; keep `production_clearance=false`, `live_market=0`.

## Delivery track

Docs in `docs/`; evidence in `reports/`; pins in `pins/SOURCES.json`. Hub SHARED/manual + bus handoffs stay authoritative for cross-AI state. Engineering Center may index this line later without duplicating bodies.
