# Project kickoff and handoff

## Questions that work

Ask 3 or 4, multiple choice, only ones that change the build:

- Engine and delivery: "One place file, drag-in model files, or a Rojo project?"
- Controls: "Hold-to-rotate or tap for air tricks?" "Triggers for gas and brake?"
- Scope: "One map done well first, or a rough version of everything?"
- Reference: "What does the reference game do that you want to keep, and what do you want different?"
- For an existing game: "Have you run it in Studio yet, and what felt wrong?"

## Order of work

1. Questions.
2. Tooling check: Studio, Rojo, Lune, Blender, Git, a writable folder. List working and blocked.
3. Core loop in one paragraph, 3 to 5 pillars. Example pillars from a published dirt-bike tycoon: open world and ride together, fun bike feel first, the tycoon makes you faster and faster opens bigger jumps, one rider and one bike with lots of looks, phones work.
4. Phases, one at a time, commit after each: core loop, progression and saving, UI, rewards and monetization, art.
5. Test, and say how.
6. A "check these yourself" list.

## Scope

- A single great area beats an empty open world.
- The first milestone for anything movement-based is a movement test course.
- Expose every vehicle and character stat in one Config module.

## Every project gets

- `README.md`: install steps, controls, and the manual tasks only the user can do (asset uploads, game passes, turning on Studio API access).
- `PROJECT_NOTES.md` or `CLAUDE.md` (template below) so any new chat or agent continues without the old conversation.
- Its own empty folder and repo. Never start a project inside another.

## Project notes template

```markdown
# <Game name>

<One paragraph: what the game is and its core loop.>

## Pillars
1.
2.
3.

## Layout
<Where things live. Which files are generated and must not be hand-edited.>

## Commands
<Build, test, sync, one line each.>

## Current state
<What works, how it was tested (outside engine / play test / live), what's open.>

## Decisions
<Each decision with the reason, so nobody re-litigates it.>

## Feel values the user approved
<Exact numbers, so "make it feel like before" is easy.>
```

## A good handoff covers

1. What the project is, with a table of where everything lives.
2. Setup in one command.
3. How to open it and what to switch on before pressing Play.
4. A test plan to follow top to bottom, and a test report to fill in.
5. Rules for fixing: fix in the source, never only in Studio. Server stays in charge. Numbers go in Config. Don't rename things scripts look up by name. One line per fix in a changes log.
6. Likely trouble spots, most likely first, with where to look.
7. What to hand back.
8. What not to do: don't publish, don't create passes or products, don't spend money.

Say plainly whether the code has ever run in the engine.

## When a project lives in two places

(For example a PC folder and a Git mirror.)

- Name the source of truth.
- After any sync, write a dated note: what came in, what changed locally, what isn't on the other side yet.
- Back up a file with local edits before replacing it.
- When two systems do the same job, retire one and say so.
- List anything that exists only inside the Studio place. A file mirror doesn't back it up.

## Roblox delivery formats

| Format | When |
| --- | --- |
| Rojo project (`default.project.json` + `src/`) | Ongoing work, version control |
| Drag-in `.rbxmx` files (Shared, Server, Client) | User installs by hand, no plugins |
| One `.rbxlx` place file | User wants one file to open |

Shipping Rojo source alongside a place file covers both.

## Writing a build prompt for another AI or a new chat

Include: engine, idea in two sentences, the reference game and what to keep, must-haves, the project notes file, the rules in this skill, and "ask me 3 or 4 multiple-choice questions first, then build phase 1 without waiting".
