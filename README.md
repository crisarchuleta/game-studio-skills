# Game Studio Skills for Claude

Two skills that make Claude work like a professional game developer and a professional 3D modeler:

- **game-developer**: Roblox (Luau, Studio, Rojo), Unity and Unreal. Architecture, controls, vehicles, shooters, tycoons, saving, purchases, testing and publishing, plus a long list of bugs that are already solved.
- **game-3d-modeler**: Blender for game assets. Builds from measured references instead of by eye, checks every batch with numbers, and knows how to get models into Roblox, Unity and Unreal without them coming in turned, tiny or broken.

Everything in here was learned the hard way across many real game projects, from published Roblox games to Unreal prototypes.

## Why it saves usage

- Each skill's main file is short. The detailed notes sit in reference files that Claude opens only when the task needs them, so a Roblox question never loads the Unreal notes.
- The bug tables mean Claude looks up a known fix instead of spending turns debugging from scratch.
- Claude is told to ask a few questions once, then work in batches, edit small modules instead of reprinting whole files, and keep a short project notes file so a new chat doesn't have to re-learn your game.
- The 3D modeler comes with three tested Blender scripts (reference setup, mesh check, preview renders), so Claude doesn't write them again every time.

## Install

### Claude on the web, desktop or phone app

1. Download `game-developer.zip` and `game-3d-modeler.zip`.
2. In Claude, open **Settings → Capabilities**. Make sure code execution and file creation is turned on (skills need it).
3. Under **Skills**, choose **Upload skill** and pick each zip, one at a time.
4. Turn both skills on. Claude uses them automatically when you talk about games or 3D models.

Menu names can move a little between app versions.

### Claude Code

Copy the two skill folders into your skills folder:

```
mkdir -p ~/.claude/skills
cp -r skills/game-developer skills/game-3d-modeler ~/.claude/skills/
```

Or install it as a plugin straight from GitHub:

```
/plugin marketplace add crisarchuleta/game-studio-skills
/plugin install game-studio-skills@game-studio-skills
```

## Getting the most out of it

- **Start a game** with: "Use the game-developer skill. Engine: Roblox. Idea: … Like: … (what to keep from it). Must have: …". Claude asks 3 or 4 questions, then builds phase 1.
- **Keep one project notes file** (`PROJECT_NOTES.md`). Paste it, or point Claude at it, at the start of each new chat instead of explaining the game again.
- **Paste the exact error text** from Studio's Output or Unity's Console. Claude checks the known-bug tables first.
- **For models, send reference pictures and real dimensions.** "A dirt bike, 2.1 m long, here are side and front photos" gets a far better result than "make a dirt bike".
- **Ask for a batch, then review once.** "Build all five props, check them, then show me one picture of each" costs much less than five separate rounds.

## What's inside

```
skills/game-developer/
  SKILL.md                         rules, workflow, which reference to read
  references/                      Roblox architecture, gotchas, testing and publishing,
                                   moderation, controls and feel, design and monetization,
                                   original IP, Unity, Unreal, project kickoff
  assets/roblox-rojo-starter/      a Rojo project to copy into a new game
skills/game-3d-modeler/
  SKILL.md                         the measure-don't-eyeball rule, workflow, scripts
  references/                      Blender pipeline, mesh checks, characters and clothing,
                                   hard-surface, engine import
  scripts/                         setup_references.py, mesh_check.py, render_previews.py
```

## Notes

- Platform limits (triangle caps, upload sizes, fees) change. The skills tell Claude to look up current numbers before relying on them.
- These are working rules from real projects, not legal advice. The original-IP rules keep you clear of the obvious problems, nothing more.
