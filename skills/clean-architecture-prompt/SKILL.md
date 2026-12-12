---
name: clean-architecture-prompt
description: Architecture-first prompt for AI-built websites/apps — clean folder structure, separated logic, explicit state management, so adding features doesn't collapse the codebase. Use before any new VQ tool/site build and when refactoring a messy one.
---

# Clean Architecture Prompt

Source: Instagram reel DeUqqRqN4CN (@himanshu.exploresss, Himanshu Kumar, 2026-10-10) — "two developers, same tools/speed; one's structure stayed solid, other's fell apart; same prompt fixed it." The reel's exact prompt is DM-gated (not public), so this skill is our own equivalent built from standard practice, not a copy.

## Honest verdict
- Sach: structure decided up-front (folders, logic separation, state ownership) is what survives feature growth; retrofitting is the expensive part.
- Aadha sach: no single prompt "fixes" a collapsed codebase by itself — it works only if the agent then refactors file-by-file and tests after each move. Prompt = plan, not magic.
- DM-gated prompt = engagement bait; nothing in it can be unique IP — this is textbook separation of concerns.

## The prompt (paste before building / refactoring)
```
Before writing any code, design the architecture and show it to me:
1. Folder structure: pages/routes, components, lib (pure logic), services (API/IO),
   state, styles, assets, tests. One responsibility per folder, one per file.
2. Separation: UI components never fetch data or hold business rules.
   Business logic lives in lib/ as pure, testable functions.
   All network/storage access goes through services/ with one interface per backend.
3. State: name every piece of state, who owns it, where it lives
   (local / shared store / URL / server), and how it updates. No duplicated state.
4. Contracts: define data shapes/types at boundaries before implementing.
5. Growth test: show where the next 3 likely features would slot in
   without touching unrelated files. If a feature needs edits everywhere, redesign.
6. Then build in this order: contracts -> lib logic + tests -> services -> state -> UI.
   After each layer, run tests. Never put logic in a component "temporarily".
For an existing messy codebase: first map current files to the target structure,
list violations (logic in UI, duplicated state, god files >400 lines),
then refactor one module at a time, tests green after every move. No big-bang rewrite.
```

## VQ application
- New tools/apps (apps.visionquantech.com, Astryx projects): run prompt first; single-file tools still keep internal sections: CONFIG / STATE / LOGIC (pure) / IO / RENDER / EVENTS, in that order.
- Client builds ($99 founding): architecture note in repo README = professionalism proof in handover.
- Pair with root-cause-fix skill for bugs, engineering-mastery for depth.
- Gate: god file, logic-in-UI, or duplicated state found in review = NEEDS-FIX before deploy (standing engineering bar).
