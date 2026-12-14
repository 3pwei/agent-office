# Architecture

## Layers

```
Owner (phone / web)
  ↓ view office, give instructions, decide approvals
Office UI (2D pixel scene + task/approval/activity/architecture tabs)
  ↓ reads/writes task records
Coordinator (Meta麻糬 in Muse): dispatch log, schedules, memory
  ↓ API dispatch with context attached
GPT / Claude / Gemini APIs (their own clouds)
GitHub (project home): repos, Issues, PRs — status source once repos are selected
```

## Provider Registry (borrowed concept, original implementation)

- Each provider has a manifest: id, name, role, connection state, capabilities.
- Capabilities are declared honestly: `available`, `platform` (provided by the office itself), `planned`, `unavailable`. Unsupported features are shown as unavailable, never faked.
- The UI reads manifests; it does not assume every provider behaves the same.
- Secrets never appear in manifests or browser responses.

Canonical capability keys: `chat`, `projects`, `sessions`, `approvals`, `issues`, `prs`.

## Status derivation

- Task statuses: `in_progress`, `scheduled`, `waiting`, `error`, `done`.
- Department state: error > pending decision (waiting) > busy (any in-progress) > waiting > idle.
- Pending decision = approval queue items awaiting the owner; a kind of waiting, counted separately.
- Character behavior maps from department state; animation never invents work.
- GitHub mapping (planned): Issue `status:doing` = busy; `status:waiting` or PR awaiting review = waiting; no open task = idle.

## Data model

- `tasks`: id, providerId, title, status, nextStep, waitingReason, externalRef, sourceLabel, note, timestamps.
- `approvals`: id, providerId, taskId (nullable), title, detail, status (pending/decided), decisionNote, timestamps.
- `activity`: id, providerId, kind, message, timestamp. Append-only.
- Deleting a task removes its linked pending approvals and logs it (no orphans).

See `data/snapshot.example.json`.

## Dispatch helpers

`providers/` contains minimal CLI helpers (models list + ask) for each API, reading keys from environment variables. In the Muse environment the same helpers run with secure-vault surrogate credentials instead of env keys.
