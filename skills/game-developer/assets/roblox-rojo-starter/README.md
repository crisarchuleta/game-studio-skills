# Roblox Rojo starter

Copy this folder into a new, empty folder or repo to start a Roblox game.

## After copying

1. Rename the project in `default.project.json` and set `Config.GameName`.
2. Add a `PROJECT_NOTES.md` from the template in the game-developer skill (`references/project-kickoff.md`).
3. Check the Rojo version in `aftman.toml` against the current release.

## Layout

| Path | Appears in Studio as |
| --- | --- |
| `src/server` | `ServerScriptService.Server` |
| `src/client` | `StarterPlayer.StarterPlayerScripts.Client` |
| `src/shared` | `ReplicatedStorage.Shared` |
| `assets/` | not synced (Blender sources and exports) |

`init.server.luau` is a Script, `init.client.luau` is a LocalScript, any other `.luau` file is a ModuleScript.

Add each feature as its own ModuleScript with a `Start()` function, then add its name to the `ORDER` list in the entry script.

## Sync with Studio

1. Run `aftman install` once, then `rojo serve` in this folder.
2. In Studio, open a **new empty** place, open the Rojo plugin and click **Connect**.

Build a place file without Studio: `rojo build -o game.rbxlx`.
