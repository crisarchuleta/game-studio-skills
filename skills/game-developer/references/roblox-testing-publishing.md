# Roblox testing and publishing

## Checks outside Studio

- Compile and analyze every Luau file (`luau-compile`, `luau-analyze`, or `selene`). If the binaries can't be downloaded, a small Luau-to-Lua transpile run through Python's `lupa` does syntax and logic checks.
- **Lune** (`cargo install lune --locked` works when GitHub downloads are blocked): a build script that assembles the place (`lune run tools/build.luau`) and a test script (`lune run tools/test.luau`). Run from the project root.
- Run modules under a mock of the Roblox API with many asserts: lobby builds, map builds, physics numbers, touch layouts (button overlap at several phone sizes).
- **Lune's Roblox emulation can boot the real scripts from the place file** and play every mode through menus, with a scripted second player, simulated latency, gamepad or touch-only. It checks every property against the API. It does not render, play sound or run physics.
- **Emulated raycasts return nil.** Ground, doorway and line-of-sight checks pass headless and mean nothing. Make the raycast function swappable and treat those checks as Studio-only.
- Tune physics with a tiny simulator first (jump arcs, bounce, slide speed). A jump simulator set a race track's three jumps.
- A balance simulator that mirrors the game's formulas and prints progression tables.
- Proof pictures without Studio: dump parts to JSON and render with three.js, Blender or matplotlib, then look at every picture. Renders caught window holes in the wrong wall that tests passed.
- An audit that counts visible plain parts proves a mesh pass is complete.

## Checks in a Studio play test

- **Play once before every publish**, filter Output for "rror", expect zero.
- Test in normal view, not the phone emulator, unless testing phones.
- Server-and-Clients test for bots and multiplayer.
- Command-bar scripts, read in Output:
  - Raycasts: is the ground where the code thinks?
  - `workspace:GetPartBoundsInBox`: anything solid in doorways, aisles, paths?
  - `part:GetNetworkOwner()`: who simulates the vehicle?
  - `ContentProvider:PreloadAsync`: do sounds load?
  - `AssetService:SearchAudio` (sound-effect subtype): find working sound IDs.
- A god-mode flag that also checks `RunService:IsStudio()` so it can never be on live. Show it on the HUD.

## Getting code into Studio

- **Rojo:** `rojo serve`, then Connect in the plugin, into a new empty place.
- **Drag-in:** right-click a service → Insert from File → `.rbxmx`.
- **Bundle import:** one text file of every script, read with `StudioService:PromptImportFileAsync` in the command bar, a one-liner recreates the folders.
- **Update a live place without losing what's in it:** pack the script roots into one `.rbxmx`, import, run a swap script that replaces only those folders. Meshes and data stay. The swap tolerates a missing root.
- **Patch a place file with Lune** when you can't rebuild: open the last `.rbxl`, replace changed module sources, add new modules, write a new filename, compile-check every script. Keep backups.

## When an AI drives Studio on the user's PC

- Save each build under a new filename. Overwriting didn't reliably update.
- Check the clipboard or command text before running it.
- Files only reach the PC through a folder the user connected (Claude desktop app). Per-file copies cap around 25 MB; split bigger files.
- After writing to a shared folder, wait about 10 s before copying. It can serve the old file.
- Opening Studio by name starts a new instance. Click the taskbar to focus the open one.
- Leave the user's other open places alone. Save and remove temporary objects before handing back.
- One session should hold the PC at a time. Access times out when idle; keep the screen awake.
- Hold keys 0.15 to 0.3 s when playtesting; taps are too short for input polling.

## Keeping work safe

- Commit as you go and refresh backups after every merge. Cloud workspaces get wiped without warning.
- Keep tool scripts in the repo, not a scratch folder.
- Chunk very large jobs so they don't run out of memory.

## Publish routine

1. The user's go-ahead for this specific update.
2. Run Studio-only edit-mode scripts (MaterialVariants, SurfaceAppearances) and check printed counts.
3. Turn off test flags (god mode, preview modes, free store). Never publish from a window with temporary test edits.
4. Remove edit-mode preview folders.
5. Play once, zero errors.
6. **File → Publish to Roblox** (or Publish As → experience → place → Overwrite). Note the version number.
7. Check the live place has the change. Give the user a short list to check in a live server.

Who can play is a separate audience setting. Don't change it unless asked.

## Before shipping

- [ ] Studio Access to API Services on, saving works
- [ ] Max Players matches Config
- [ ] Products and passes created, IDs in Config, names right on the dashboard
- [ ] Each store button shows its price
- [ ] Map edges walled
- [ ] Sounds load
- [ ] Keyboard, controller and touch all work with correct glyphs
- [ ] Icon 512×512 and thumbnail 1920×1080 uploaded
- [ ] Played in a live server, with a friend if it has friend features

## Store page videos (check current rules)

Last checked: about 3 uploads a month including rejected ones, no voice-over, music only from Roblox's catalog, no AI or outside footage, about 30 s, 1920×1080.
