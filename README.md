# Agent Office

A 2D pixel-game style management platform for multiple AI agents, built with Muse (Meta麻糬) as coordinator.

Reference architecture: [eliautobot/my-virtual-office](https://github.com/eliautobot/my-virtual-office) — design concepts only (Provider Registry, capability manifests, status normalization, approval queue). This is an original implementation; no AGPL code or assets from that project are included.

## What it does

- **Departments, not employees**: Meta麻糬 (coordinator), GPT, Claude, Gemini each form a department that can run many projects in parallel. Counts are tasks, not people.
- **2D pixel office**: workstations, corridor, pantry, meeting room, lounge. Characters walk around on their own; behavior follows real task state (busy = typing at desk, waiting = meeting room, idle = wandering, pending decision = meeting room with a yellow speech bubble).
- **Chat indication**: characters meet and exchange speech bubbles with everyday-topic icons (racket/ball, dumbbell, coffee/cake, music, books, games, weather, travel, pets) mixed with mood icons (heart, happy face, scared face). No fake dialogue text.
- **Task management**: task cards per department with status, next step, waiting reason, external reference (GitHub Issue/PR).
- **Approval queue**: decisions waiting on the owner, in one place.
- **Activity log**: every status change leaves a trace.

## Status rules

- Busy / waiting / idle / error are derived from task records, never guessed from conversation.
- "Pending decision" is a kind of waiting (waiting for the owner to decide), counted separately from general waiting to avoid double counting.
- One bubble per character at a time, close above the head: yellow bubble with "!" = pending decision, white "…" bubble = waiting, red bubble = error, icon bubble = chatting.

## Providers

| Provider | Connection | Notes |
|---|---|---|
| Meta麻糬 (Muse) | platform | Coordinator: dispatch, aggregate, schedules, memory |
| GPT (OpenAI API) | connected, verified | Dispatch via API; web-app projects are not visible |
| Claude (Anthropic API) | connected, verified | Dispatch via API; web-app projects are not visible |
| Gemini (Google API) | connected, verified | Dispatch via API; web-app projects are not visible |
| GitHub | authorized, repos pending selection | Issue labels + PR review state will drive status |

API keys are **never** stored in this repo. See `.env.example`.

## Layout

- `docs/ARCHITECTURE.md` — system design and provider contract
- `docs/DESIGN-DECISIONS.md` — UI/UX decisions and why
- `providers/` — minimal dispatch helpers for OpenAI / Anthropic / Gemini (env-key versions)
- `data/snapshot.example.json` — sanitized example of the office data model
- `templates/github-office-template/` — AGENTS.md / STATUS.md / Issue template for managing projects on GitHub
- `AGENTS.md`, `STATUS.md` — shared rules and current status for all AIs working on this repo

## Hosting note

The live office currently runs in the Muse environment (hosted page + its own database). The frontend is portable (e.g. Cloudflare Pages + D1 + Workers for dispatch); the coordinator role (memory, schedules, conversation context) stays with Muse unless reimplemented.
