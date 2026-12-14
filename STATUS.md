# STATUS.md

Last updated: 2026-12-15 (Asia/Taipei)

## Done
- Agent office platform v1: conclusion-first dashboard, department seat cards, task CRUD, approval queue, activity log, architecture page.
- 2D pixel-game office: workstations, corridor, pantry, meeting room, lounge; characters walk autonomously, behavior bound to task state.
- Character chat indication: everyday-topic + mood icon bubbles, no fake dialogue.
- Visual fixes: desk/furniture proportions, indoor corridor (not a road), character contrast vs whiteboard, single bubble per character close above the head.
- Data consistency: waiting view lists both waiting tasks and pending decisions; deleting a task removes linked pending decisions.
- OpenAI / Anthropic / Gemini APIs connected and verified with model-list calls.
- GitHub OAuth authorized.

## In progress / pending
- GitHub: select repositories to open, then sync Issue/PR status into the office.
- First real dispatch task across GPT/Claude/Gemini.
- Optional: public read-only showcase version (demo data, controls locked).
- Optional: portability package for Cloudflare (Pages + D1 + Workers).

## Known limits
- API agents cannot see their web-app projects/conversations/memory.
- GitHub sees landed results only, not in-progress thinking.
- Live frontend runs in the Muse environment; this repo holds design, docs, helpers, templates, and data model.
