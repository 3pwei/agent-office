# AGENTS.md — shared rules for all AIs on this project

## Roles
- Meta麻糬 (Muse): coordinator. Receives instructions, breaks down tasks, dispatches to GPT/Claude/Gemini APIs, aggregates results, maintains task records and schedules.
- GPT: general reasoning, coding, image generation.
- Claude: long-form writing, document analysis, code review.
- Gemini: research, long documents, audio/video understanding.

## Ground rules
- GitHub is the project home / single source of truth. Work counts only when it lands here (commit, PR, or Issue update). Work sitting in a web chat that has not landed is invisible to the office.
- API versions of GPT/Claude/Gemini are new roles: they cannot see web-app projects, conversations, or memory. Attach context (this file + STATUS.md + task card) at dispatch time.
- Status (busy/waiting/idle/error) comes from task records, never guessed. Missing data is marked "待確認", never invented.
- Secrets never go in this repo, in chat, or in code. API keys live in secure storage / environment secrets only.
- One department can run many tasks in parallel; counts are tasks, not people.
- Pending decision is a kind of waiting, counted separately from general waiting.

## Task flow
1. Task becomes a card (platform) and/or a GitHub Issue with owner + status labels (`status:doing`, `status:waiting`).
2. Coordinator dispatches with context attached; character shows busy.
3. Reply returns; coordinator writes result + status back; activity log records the change.
4. Anything needing the owner's decision goes to the approval queue.
