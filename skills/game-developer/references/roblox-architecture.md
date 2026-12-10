# Roblox architecture

## Rojo layout

| Path | In Studio | Holds |
| --- | --- | --- |
| `src/server` | `ServerScriptService.Server` | Authority: rounds, damage, money, saving |
| `src/client` | `StarterPlayer.StarterPlayerScripts.Client` | Input, camera, UI, local physics |
| `src/shared` | `ReplicatedStorage.Shared` | Config and modules both sides use |
| `src/first` (optional) | `ReplicatedFirst` | Splash or loading screen |
| `src/character` (optional) | `StarterCharacterScripts` | Per-character scripts |
| `assets/` | not synced | Blender sources and exports |

`init.server.luau` is a Script, `init.client.luau` is a LocalScript, any other `.luau` is a ModuleScript. `rojo serve` syncs live. `rojo build -o game.rbxlx` makes a place file without Studio. Pin Rojo in `aftman.toml` and check the current release before pinning. With `rojo serve`, connect to a new empty place, never over a built one (duplicate scripts).

## Module split

Split by feature, with a tiny `Main` that starts everything in a fixed order.

Example, dirt-bike tycoon:
- shared: `Config`, `Looks` (colours and styles), `WorldDef` (map maths both sides use), `RigUtil`, `RigData` (generated from Blender)
- server: `Main`, `World`, `Tycoon`, `Bikes`, `Rider`, `Rewards`, `Data`, `Util`
- client: `Main`, `BikeController`, `BikeVisuals`, `HUD`, `Customizer`, `Friends`, `UI`

Example, wave zombie shooter: `Main` plus `Config`, `Weapons`, `Combat`, `Zombies`, `World`, `Bus`, `Vendors` on the server, `ClientHandler` on the client.

A large shooter (240+ files) adds server subfolders per area (`Base/` for the lobby, `MapBuilders/` with one module per map).

Why: a change touches 250 lines, not 2,000. Files fit in one response. Output names the module an error came from.

## Limits that shape code

- **200 top-level locals per script.** Big modules hit it. Put new state in a table.
- If the client entry script errors at start-up, the whole UI is gone. Guard it.
- Some place settings can't come from Rojo (`StreamingEnabled`, Max Players). List them in the README.

## Mesh with fallback

"Use the imported mesh if it's there, otherwise build it from parts." Guns, props, vehicles, characters.

- The game runs and tests before art is uploaded.
- Turn a remodel set on only when every mesh in it has loaded, so players never see half a model.
- Part-built props can stay as invisible colliders, with mesh pieces laid into the part's frame using small marker cubes exported with the model.
- Import scripts only move a finished import into the right container and print how many pieces they expected.
- Warn once in Output, naming the missing mesh, when an import is half done.

## Simulation with no Roblox in it

Keep rules-critical logic (combat, movement, scoring, trick naming) in a deterministic module that never touches the Roblox API:

- The server steps it, the client runs the same code to predict, then corrects against server snapshots.
- It runs outside Studio, so hundreds of tests run in seconds.
- Bots drive it with the same inputs a player sends.

## Worlds built by code

Maps and lobbies as modules that build from parts with a shared kit (walls, stairs, spawns, markers, sealed boundaries). The game ships as scripts plus uploaded meshes and can be checked outside Studio. Keep the part map as gameplay truth and collision, load a Blender mesh per area over it, then hide only the parts the mesh replaced.

## Patterns worth reusing

- **Shared world maths** in one module so client and server never disagree on terrain or gap positions.
- **Client-side vehicle physics, server-side rewards.** Raycast suspension and arcade steering on the client. The client reports landings and gap clears, the server checks before paying.
- **Collision groups to ghost players** so friends ride through each other.
- **Data-driven content.** Weapons, vehicles, upgrades as tables in config modules, no per-item code.
- **UI built in Luau** with one `UI` helper module for colours and widgets. It stays in version control and an agent can change it.
- **Tween and pool** many moving objects on the client (domino chains, dropper items) instead of simulating physics.
- **Never let the player get stuck.** Auto-reset when upside down, plus a reset key.
- **Server-validated shooting.** The client reports the shot, the server re-casts with weapon stats it trusts, then applies falloff and hit zones.
- **A debug BindableFunction in ServerStorage** that can deploy a player, add bots, drive a car or set a loadout.
- **Studio-only shortcuts** (unlock all, free store, no timers) gated by `RunService:IsStudio()`, shown on the HUD so screenshots prove the mode.
- **Bots fill an empty match** and leave when a real player joins. Bot kills pay nothing.
- **Real units in Config.** Write metres and multiply by a studs-per-metre constant.
- **Moving vehicles in multiplayer.** The server keeps a deterministic timetable in attributes (leg, start time from `Workspace:GetServerTimeNow()`). Every client poses its own copy from the same maths, carries only its own character by the vehicle's frame-to-frame CFrame change, and turns its camera by the yaw change. Smooth at any ping.
- **Interactables placed by code** that snaps them to a real wall and checks minimum distances to each other.

## Draw the paid loop

For any server payout, write the path: what the client sends, what the server checks, what it locks, what it tells everyone, how it pays.

## Saving

- Turn on **Game Settings → Security → Enable Studio Access to API Services** to test DataStores in Studio.
- `GetDataStore` throws in a never-published place. Inside a module that stops every script requiring it. Wrap in `pcall` and skip saving.
- Give each new player their own copy of the default data table. A shared table leaks purchases between players.
- Session-lock saves, retry with backoff, autosave, save on leave, flush on `BindToClose`.
- If data fails to load, play on a fresh profile and never save over the real one.
- The first character can spawn before the save loads. Wait for the session before applying saved items.
- Save world-changing purchases on the world, not per player, or a second player can buy it again.
- Sanitise data on load and know what the sanitiser does (one upper-cased every text setting and broke lower-case flags).

## Purchases

- Developer product and pass IDs live in `Config.Products`, with the price label next to each ID. Roblox charges what the Creator Hub says.
- Show an item with no ID yet as "Soon" so the store works before products exist. A test can fail on purpose while any ID is 0, so nothing ships without one.
- Studio purchases are free tests. Real Robux only in the published game.
- The product name on the Creator Dashboard is what the purchase pop-up shows. Renaming there applies at once.
- Products belong to one game and are made on the Creator Hub. They can't be shared between games.
- Keep a purchase ledger so a receipt is never granted twice. Bundles expand into the keys they contain.
- Game passes for permanent perks, developer products for consumables.
