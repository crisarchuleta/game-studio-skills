# Roblox gotchas

Bugs and quirks already paid for. Search this file for the error text before debugging from scratch.

## Luau and scripts

| Symptom | Cause | Fix |
| --- | --- | --- |
| Modules don't load, nothing runs | Scripts nested under `Main` instead of where the code expects | Match the Explorer tree to the layout the code requires, exactly |
| `attempt to call a nil value` on `table.filter` | Luau has no `table.filter` | Write the loop |
| A value is `nil` that should be set | Config key spelled differently in two places (`ZombieHealth` vs `ZombieHealthBase`) | Search every use of a key when renaming |
| `invalid argument #1 to 'ipairs'` | Passed an Instance, not a table | Use `:GetChildren()` |
| `PrimaryPart is not a valid member of Folder` | Asset is a Folder, not a Model | `:MoveTo()` for Models. For Folders, position from `FindFirstChildWhichIsA("BasePart", true)` |
| Cloned buildings fall or scatter | Parts not anchored | Anchor every BasePart on clone |
| Red HTTP 403/404 sound errors | Dead sound IDs inside marketplace models | Harmless. Strip the sounds |
| `a and nil or b` always gives `b` | Luau idiom trap | Use a plain `if` |
| Menu needs two clicks, random nil errors | Weak-keyed table (`__mode = "k"`) keyed by GUI objects lost entries to GC | Use strong tables and clear them yourself |
| Rates run 4x too fast | Per-tick number applied every tick | Store rates per second, multiply by delta |
| Feature silently does nothing | Server scripts start in no fixed order | Guard hooks between scripts and check the guard |
| `ColorSequence` errors | Last keypoint not at time 1.0 | End every sequence at 1.0 |
| Client can't `loadstring` | Not allowed on client | Stage test code as a ModuleScript |

## Spawning and characters

- Player teleports to the lobby, then snaps back to default spawn: the default spawn ran after your teleport. Set the position again over the next few frames.
- Passengers shake or slide on a moving vehicle: weld them while aboard, remove the weld when they leave.
- Enemies spawn invisible: check transparency, position and that the rig's parts exist before blaming AI code.
- A new Humanoid defaults to R6 and ignores HipHeight on a custom rig, so it sinks. Set rig type R15 and `RequiresNeck = false`.
- Any head swap must re-point the Neck joint, or the character dies at random.
- Newer R15 avatars use `AnimationConstraint`, not `Motor6D`. Handle both.
- Roblox's default Health script heals 1%/s on top of yours. Replace it with an empty `Health` script in StarterCharacterScripts.
- The engine tilts the root part while a Humanoid swims. Undo the tilt if you pose the body yourself.
- Never move a posed body every frame for a showcase. Orbit the camera.
- Enemy physics handed to a player's client lets exploiters move enemies and overwrites knockback. `SetNetworkOwner(nil)` for server-owned NPCs.

## World building

- One Part can't exceed 2048 studs on any axis.
- Smooth terrain renders and collides 2 studs above its fill (half a 4-stud voxel). Water doesn't. Aim terrain fills 2 studs low when lining up with parts.
- Terrain carving works on whole 4-stud voxels. Keep builds on voxel centres.
- Props placed by code need settling onto terrain (raycast down), or they float or sink.
- Two coplanar surfaces flicker (z-fighting). Offset one slightly.
- `StreamingEnabled` is a place property, not Rojo's. Leave it off if the client looks parts up at start-up. Turn it on for big maps or loads get slow.
- Keep big mesh libraries in ServerStorage so clients don't download them.
- Players find the map edge. Wall every side and verify.
- **Doorways keep getting blocked** by trim, cap bars, baked-in mesh plates and decor. After any map change, sweep a player-sized box through every doorway with `GetPartBoundsInBox`, against parts and meshes. In doorways, make decor non-colliding behind one invisible blocker. Check build pads both before and after purchase (pads vanish when bought).
- Roofs sink into walls. Measure where the roof sits after build changes.
- Vary natural scenery: many species, turns, leans, sizes. The same tree repeated looks fake.
- Code-generated worlds take a few seconds on first load. Tell the player.
- Large models replicate late. Bump a revision attribute and rebuild client copies on late `DescendantAdded`. Real Roblox fires `DescendantAdded` for each descendant; some emulators fire only for the top one, so walk `GetDescendants()` too.

## Loading assets

- Never `InsertService:LoadAsset` synchronously at server start. Load the most important model with a timeout, the rest in `task.spawn`, record which missed and retry. Anything dressed early must re-dress when its asset arrives.
- Assets loaded with `LoadAsset` only work for the owner's account. A shared `.rbxl` looks plain to anyone else. Load everything into the place in the owner's Studio and save, or share the game link.

## Properties scripts can't set

| Property | Fix |
| --- | --- |
| `MaterialVariant.BaseMaterial` | Create MaterialVariants in Studio edit mode from the command bar before each publish |
| `MeshPart.RenderFidelity`, `DoubleSided` | Wrap in `pcall` or set at upload. Unwrapped, one error stopped 1,500 trees loading |
| SurfaceAppearance texture maps | Build SurfaceAppearances once in edit mode, store in ReplicatedStorage, clone. Scripts can still set tint and `EmissiveStrength` |

Keep those edit-mode steps as scripts and put them in the publish routine.

## UI

- Text that "fades" but leaves hollow black letters: the fill faded, the stroke didn't. Tween every visible property.
- Show the real Robux price on each store button.
- A SurfaceGui never shows inside a ViewportFrame.
- CanvasGroup transparency doesn't fade inside a SurfaceGui, and CanvasGroup clipping isn't reliable on every PC.
- `GuiService.TopbarInset` is 0 at start-up. Read it again later. Make every GUI treat the inset the same way.
- A decal ID shows blank where an image ID is expected. Load the decal and read `Decal.Texture` for the image ID.
- Roblox shrinks images over 1024 px. Split a big image into halves to keep it sharp.
- Rotating GUI needles turn about the frame centre. Use a full-length clear bar centred on the hub with a coloured half as a child.
- Name-sorted lists come out alphabetical. Keep creation order for menus.
- ProximityPrompts follow the camera when the player has no character (menu screen), so a button press can buy things. Disable `ProximityPromptService` while in menus.
- Server and graphics settings reset Atmosphere. A menu with its own fog must re-apply it every Heartbeat.

## Input

- Default gamepad controls swallow A and mark stick and button input as processed. A menu that ignores processed input goes dead on a controller. Read controller buttons from UserInputService too.
- Clicks bound through ContextActionService arrive in `InputBegan` already processed.
- Start opens Roblox's menu. Use A for "start".
- A script can't fire a button's `Activated`. Register each button's action and call that.
- While a Roblox window is open (purchase prompt, Roblox menu), ignore the gamepad in your menus, or A presses the button behind it.
- Studio can't fully simulate a gamepad. The Controller Emulator must be toggled off and on each Play run or keys arrive as keyboard. Test on a real controller.

## Networking

- An UnreliableRemoteEvent carries about 1,000 bytes. Batch small states (for example 6 poses per packet, 15 per second).
- The client can read everything in shared modules. Keep redeem codes and secrets in server code.
- Rate-limit every remote and type-check what the client sends.
- A faster fire-rate perk needs both the client's next-shot time and the server's minimum interval changed, or the server rejects shots.
- Teleport data can carry squad and loadout info. Teleports only work in a published game, to places in the same experience.

## Importing meshes

- The 3D importer names parts after glTF **mesh** names, not node names.
- It, and Open Cloud uploads, can turn meshes 180° about the vertical axis in their own frame. Same bounding box, so a size check won't catch it. Keep a per-mesh `Flip` flag and place flipped pieces at `cf * CFrame.Angles(0, math.pi, 0)`. Fit imported pieces by relative positions, not box sizes.
- FBX imports have come in turned 90° about X. Prefer GLB.
- Give meshes that must line up (bark and moss) one shared origin.
- Selecting several rows names them all "Scene". Rename one at a time; Tab in the rename box types a tab.
- **File → Import Roblox Model** caches by path. New filename per build.
- **File → Import 3D**: don't tick "Merge meshes" when the model is split into colour zones.
- Missing textures on FBX: try GLB.

## Studio

- "Multiple Sessions Detected" when the Roblox player is open alongside Studio.
- The command bar is multi-line, holds about 200,000 characters, runs with Ctrl+Enter, and has its own module cache (it can't drive modules running in Play).
- Output can vanish or truncate. Write results to a Hint, a Folder's name, or read `LogService:GetLogHistory()`.
- A date suffix on the tab means unpublished changes.
- **File → Download a Copy** saves the real place with meshes.
- Privately uploaded meshes load only for the owner.
- Friend-only features can't be tested in Studio. Use **Test → Clients and Servers** for multiplayer, and **Team Test** to run on a real Roblox server (cheapest way to catch live-only bugs).
- Uploading your own audio fails on an unpublished place. Use library sounds found with `AssetService:SearchAudio`.
- Built-in sounds get removed over time. Check every sound ID loads.
- Publish fails with "active Team Create session" if another Studio window has the place open.

## Avatar items and clothing

- Classic clothing template is 585×559. Faces: front/back 128×128, sides 64×128, up/down 128×64, small top/bottom 64×64.
- Never estimate template coordinates. Scan the official template image for exact block positions.
- Shirt and pants templates share a layout. Filling the wrong section paints the wrong garment.
- 3D avatar item fees and triangle limits change. Look them up.

## Platform

- Roblox games reach Xbox and PlayStation through Creator Hub settings (Audience → Access Settings), not a console developer programme.
- Group and game descriptions are text-moderated. "Discord" in a description got flagged; put links in Social Links.
