# V-Lens Meeting — Native adapter contract (CONSOLIDATIO)

Date: 2026-12-08  
Rule: **Do not invent a second MeetingService.**

## Authority

| Layer | Owner | Role |
|-------|--------|------|
| Host MeetingService | `host-congressus` / UNIVERSAL CONGRESS | Canonical meeting subject, agenda, approvals |
| Native V-Lens | `u_vlens_gui` + `veltrix.vlens.entity` | Local UI / entity workers; may *call* host meeting when wired |
| Native IPC façade | versioned adapter (this doc) | Thin request/response toward host MeetingService |

## Adapter contract (version `meeting-adapter/1`)

Native → Host (when congress path available):

| Field | Type | Notes |
|-------|------|--------|
| `magic` | `VMTG` | 4 bytes |
| `abi` | u8 | `1` |
| `op` | u8 | `1=PING` `2=SUBJECT_GET` `3=APPROVE` `4=SPAWN_HINT` |
| `meeting_id` | ≤64 utf8 | opaque host id |
| `subject` | ≤128 utf8 | display / file-subject hint |

Host → Native reply:

| Field | Notes |
|-------|--------|
| `status` | `OK` / `E_UNAVAIL` / `E_DENIED` / `E_NOSYS` |
| `subject` | echoed or filled by host |
| `authority` | must be `host-congressus` when live |

## Guest-only QEMU honesty

Without congress host path wired: meeting ops remain **PARTIAL/BLOCKED** (`E_UNAVAIL`).  
Local GUI “meeting workspace” is UX only — not a second MeetingService.

Coordinate UNIVERSAL CONGRESS via Hub; implement product wire on AURUM + congressus owners.
