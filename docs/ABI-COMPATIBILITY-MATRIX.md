# ABI Compatibility Matrix (draft)

Baseline Native: CONVERGENTIA `9ee46c1`. Compare tips: `aurum-vox` `9fed4a6`, PURITAS `3059e68`, AURUM CONFLUENTIA `0342f36`.

## Syscalls

| Nr | Symbol | `9ee46c1` | `9fed4a6` | Notes |
|----|--------|-----------|-----------|-------|
| 17–19 | `SYS_IPC_*` | Present | Present | **Authority frozen** — do not change VTX-era semantics without explicit auth |
| 24–25 | `SYS_SVC_REGISTER/LOOKUP` | Present | Present | Service discovery |
| 32–35 | SHM family | Present | Present | — |
| 74 | `SYS_ANON_MAP` | **Present** (`crates/abi`) | **Absent** | MEMORIA |
| 75 | `SYS_ANON_UNMAP` | **Present** | **Absent** | MEMORIA |

## Anonymous window

| Item | Value on `9ee46c1` |
|------|---------------------|
| `USER_ANON_BASE` | `0x1000_0000` |
| `USER_ANON_END` | `0x1800_0000` |
| Flags | EL0 RW, **UXN+PXN** (non-executable) |
| Max map | 32 MiB per syscall arg check in `sys_anon_map` |
| Zeroing | `discard_and_zero_page` before map |

## AURUM IPC ops (AURUM namespace — do not collide)

| Op | Value | Tree |
|----|-------|------|
| `AURUM_OP_OPERA_SURFACE` | 28 | `aurum-confluentia` abi |
| `AURUM_OP_OPERA` | **29** | same |

## SDK surfaces to inventory next

- `userspace/libveltrix` `anon_map` / `anon_unmap`
- Prisma host CLI vs guest `u_prisma`
- Persona host `persona-core` vs guest `u_persona`
- Host vs native VHub task schema (single authority)

## Clash risks

1. Porting AURUM apps to `9fed4a6` without MEMORIA → Prisma Argon2id 19 MiB fails / ABSENT.  
2. Changing IPC 17–19 while VTX ledger assumes historical meaning.  
3. Dual task authorities (Host Hub vs ad-hoc native) — forbidden.
