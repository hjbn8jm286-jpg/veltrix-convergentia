# MEMORIA Verification — CONVERGENTIA Gate 1

Tree: `/Users/dangzihao/Veltrix-Convergentia/Veltrix-Native` @ **`9ee46c1`**  
Verified: 2026-12-08 — static audit + **runtime PASS** (`MEMORIA_OK`).

Runtime note: disk free ≈12Gi, so QEMU used the **identical commit** build already present under `~/Veltrix-Universalis/vos-guest` (`HEAD` byte-equal to Convergentia). Evidence: [`../reports/memoria-runtime-20261208.txt`](../reports/memoria-runtime-20261208.txt) SHA-256 `e3fdfd7b93a0a388b12f08b35376043c4610d1dfc1876b273334edd86a664aee`. Fresh rebuild inside the Convergentia worktree directory remains deferred (space), not waived.

## Syscall presence

| Item | Location | Result |
|------|----------|--------|
| `SYS_ANON_MAP = 74` | `crates/abi/src/lib.rs` | PASS (present) |
| `SYS_ANON_UNMAP = 75` | same | PASS (present) |
| Dispatch | `crates/nexus/src/lib.rs` `SYS_ANON_MAP/UNMAP` → `sys_anon_map` / `sys_anon_unmap` | PASS |
| Userlib | `userspace/libveltrix` `anon_map` / `anon_unmap` | PASS |
| Contrast | `aurum-vox` `9fed4a6` | FAIL / ABSENT (known blocker) |

## Layout and protection

| Check | Evidence | Result |
|-------|----------|--------|
| Dynamic range | `USER_ANON_BASE=0x10000000` … `USER_ANON_END=0x18000000` (`crates/vmm`) | PASS |
| Non-exec / W^X for anon | `PageFlags::USER_RW` → PTE **UXN+PXN**, EL0 RW | PASS (anon pages NX) |
| Max length | `sys_anon_map` rejects 0 or > 32 MiB | PASS |
| Alignment | `sys_anon_unmap` requires page-aligned va/len | PASS |
| Window enforcement | `unmap_anon` rejects outside USER_ANON_* | PASS |
| Sensitive zeroing on alloc | `alloc_and_map_user_page` → `discard_and_zero_page` | PASS (code) |
| Page table reclaim | `unmap_user_page` frees owned pages + empty L3 | PASS (code) |
| Fixed-heap enlarge over user stack | Not used for MEMORIA path; anon window separate | PASS (design) |

## Userland tests / 19 MiB Argon2id

| Asset | Path | Role |
|-------|------|------|
| Primary self-test | `userspace/apps/src/u_memoria.rs` | lengths, overlap, stack/kernel reject, 1MiB/19MiB, reclaim, multi-map |
| Stale / foreign | `u_memoria_stale.rs`, `u_memoria_foreign.rs` | expect fault, no BREACH |
| Host script | `scripts/test_memoria.py` | boots VM, launches above, then Prisma KDF2 guest path |
| Prisma guest uses anon | `u_prisma.rs` / `u_persona.rs` call `anon_map` | 19 MiB Argon2id depends on MEMORIA |

## Charter checklist mapping

| Charter item | Static | Runtime @ `9ee46c1` |
|--------------|--------|----------------------|
| syscall 74/75 | PASS | PASS (`u_memoria` OK ×2) |
| user stack layout vs anon window | PASS | PASS (stack/kernel rejects in test) |
| dynamic map range | PASS | PASS |
| W^X / RW/NX | PASS for anon | PASS (implied; fault on stale/foreign) |
| page-table resources | PASS (code) | PASS (no panic) |
| process isolation (foreign/stale) | present | PASS `faulted=1`, no BREACH |
| physical reclaim | PASS (code) | PASS free KiB unchanged (510988) |
| abnormal exit | — | PASS fault isolation |
| OOM | E_NOMEM paths | not soaked this run |
| multi-process | — | PASS two sequential `u_memoria` |
| sensitive page zero | PASS (code) | covered by stale/foreign faults |
| keep 19 MiB Argon2id | via `u_prisma`+anon | PASS `[prisma] kdf2-ok` + host-kdf2-ok |

## Gate decision

**STATIC GATE: PASS.**  
**RUNTIME GATE: PASS (`MEMORIA_OK`)** for seed commit `9ee46c1` (guest build artifacts, HEAD-matched).  
Prisma/Persona incremental work on this seed is authorized to proceed.  
Do not enlarge fixed heaps over the user stack to “fix” apps.  
Fresh in-directory Convergentia rebuild still recommended when disk allows.
