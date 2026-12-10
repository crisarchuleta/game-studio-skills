# Unity

## Setup errors already solved

| Problem | Fix |
| --- | --- |
| Administrator privileges warning on launch | Untick "Run as administrator" in Unity Hub's compatibility settings |
| `CS0111` / `CS0101` duplicate definitions | The same script exists twice. Delete the copy |
| Input errors after adding scripts | Old vs new Input System. **Edit → Project Settings → Player → Active Input Handling → Both**, or port to the new Input System |
| `NullReferenceException` on Play | A reference wasn't assigned in the Inspector. Assign it, or find it in `Awake` and log clearly if missing |
| Press Play, see nothing | Add a ground plane, a player object and a camera pointed at them before any system |

## How to work with a Unity beginner

- Get something visible in the scene first. Systems come after.
- The editor is the hardest part for newcomers. Give one click at a time with exact menu paths ("Hierarchy → right-click → 3D Object → Plane").
- A folder of scripts is not a game. Say exactly what still has to be imported, placed, and wired in the Inspector.
- Prefer code that finds or creates its own references, with a clear error naming the missing object, over long Inspector wiring lists.

## Project habits

- One `ScriptableObject` (or a single config asset) holds tunables, like Roblox's Config module.
- Small single-purpose MonoBehaviours. A `GameManager` that starts systems in order.
- Version control: Unity's `.gitignore` (ignore `Library/`, `Temp/`, `Obj/`, `Logs/`, `UserSettings/`), **Asset Serialization: Force Text**, visible meta files, Git LFS for big binaries. Always commit `.meta` files with their assets.
- Pick the render pipeline (Built-in, URP, HDRP) at the start. Switching later breaks materials.
- Movement: derive directions from the camera, use acceleration and friction, cap delta time.
- Free starters: Unity's own templates and Starter Assets, Mixamo for rigged characters and animations, Poly Haven and ambientCG textures, Kenney models.

## Importing from Blender

- Export FBX or GLB (GLB needs a glTF importer package such as glTFast). Apply scale and rotation in Blender first.
- Blender is Z-up, Unity is Y-up. Check orientation and scale (1 Blender unit = 1 m = 1 Unity unit) on the first import.
- Enable Read/Write on meshes that scripts modify or that mods need.
- Fix pink materials by switching shaders to the project's pipeline.

## Modding a Unity game that uses Addressables

(Learned modding a BMX game; the same shape applies to many Unity games with mod.io support.)

- Use the exact Unity version and render pipeline the game uses (there it was **Unity 2022.3 LTS, Built-in pipeline, Addressables package**, not Unity 6).
- A mod is a `.bundle`, a catalog JSON and a hash file. A raw model can't be dropped in; it has to go through Unity.
- Steps: import GLB, enable Read/Write, fix shaders, make a prefab, mark it Addressable, build the group.
- Follow the game's prefab naming exactly, usually underscores and no spaces, like `Type_Part_Name_Color`.
- Loading community maps in `.unity3d` format lets an original game reuse existing mod.io maps.

## Systems built for an extreme-sports game

Player controller (pump, manual balance, grind balance, drift), trick system, score manager, follow camera with speed FOV and landing shake, map loader and browser, rail detector, HUD, vehicle switcher. Build one real, measured skatepark first (from satellite measurements), not a big empty world.

## Consoles

Unity console builds need Unity Pro or above plus platform approval. Check current pricing before recommending Unity for a console pitch. Unreal's console access is free after platform approval.

## Free web sharing

Small WebGL or browser games share free on itch.io or Netlify Drop. Online multiplayer needs a server.
