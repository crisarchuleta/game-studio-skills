# Unreal

From two Unreal 5.8 projects (a photoreal zombies game in C++ and a diving game with a scripted level build).

## Automate the editor with Python

Turn on **Python Editor Script Plugin** and **Editor Scripting Utilities**. Then scripts import packs, build materials, check assets and take screenshots without clicking.

- **Check every import with a script.** Count normal maps with wrong compression or sRGB on, static meshes with Nanite off, material instances with no parent. Log totals with a searchable tag.
- **Build materials by script** when several share a shape. Keep parameter names identical so driving code keeps working.
- A startup script can open a map, take screenshots at several exposures and quit: picture reviews with nobody at the PC.
- Write a log file from each script. The editor's own output is hard to capture.
- `py file` doesn't see console globals. Use `exec(open(f).read(), {...})`.
- `unreal.Color` positional order is b, g, r, a. Use keywords.
- Several `take_high_res_screenshot` calls in one tick keep only one. Space them (one every few seconds). The first shots after new actors or materials can silently fail; shoot again. `HighResShot` skips UMG; use `Shot showui` and crop.
- Deleting an in-use material fails with a dialog. Rebuild it in place with `delete_all_material_expressions`.
- Use `unreal.GroomLibrary.create_new_groom_binding_asset_with_path`; making a groom binding by hand crashed the editor.

## What Python can't do

- Unreal 5.8 Python can't create a landscape from a heightmap; it can only write into existing components. That's an editor step: **Landscape mode → Manage → New → Import from File**. Write the step with every number filled in (section size, components, resolution, location, scale).
- Landscape layers must be named exactly as the material expects, each with its own mask. A forest density map drives foliage scattering, not a paint layer.

## Importing

- If the Interchange FBX importer misbehaves, `Interchange.FeatureFlags.Import.FBX 0` returns to the classic one.
- FBX from Blender can arrive at 1/100 scale. Characters imported tiny get useless physics assets; delete them and re-import at full size.
- FBX import flips Y (Unreal y = -Blender y). Convert metres to centimetres in one place.
- Re-importing over existing assets froze the editor at "Importing 0%". Skip existing assets unless redoing.
- Masks and ORM samplers default to linear textures. An sRGB default broke a master material.
- Set `never_stream` on new textures or screenshots are blurry.
- A white vertex-colour layer in the source FBX overrides yours. Remove it.
- Changing level drops unsaved edits. Save right after edits.
- Nanite can show a low-poly fallback on some meshes (a bus showed hex wheels). Translucent meshes need Nanite off.
- Materials on Nanite or skeletal meshes need those usage flags, or they go grey in a packaged build.
- **Out of video memory during big imports:** import on a blank level with realtime viewport off and screen percentage 50, run garbage collection between steps, then load the real map and place actors.

## Live Coding

- Function-body changes: `LiveCoding.Compile` (about 45 s).
- New classes, members or headers need a full build and restart. Header-only namespaces with file-static state avoid that.
- Static tables and function-local statics keep old values after Live Coding. Full rebuild.
- **Crash:** changing a struct's layout held in a global, then Live Coding after Play ran. Restart and compile before the first Play, or full build.
- After an editor restart the game DLL is the last full build. Always full-build before closing, or live-coded work is lost.
- Low memory: build with `-NoUBA -MaxParallelActions=1`.

## Realism

- Use free real scans first (Fab, Quixel Megascans, Megaplants; needs an Epic sign-in). Home-made stand-in grass, bushes and cone trees read as fake. Model by hand only what can't exist there.
- When swapping in real assets, keep the mood the user liked. Raise quality, don't change the look.
- MetaHumans by script through `unreal.MetaHumanCharacterEditorSubsystem`: duplicate a preset, auto-rig joints only (full rig needs about 10 GB free RAM), build one or two, save, repeat (the editor crashed on the 7th build in one run).

## Characters and AI

- No animations for a creature? An `UAnimInstance` proxy can compute walks, attacks and flinches in mesh space from key tables with Catmull-Rom between keys.
- Player body as a puppet: a hidden mannequin plays standard animations, its pose copied each tick to the custom skeleton. Crossfade (about 0.22 s loops, 0.14 s one-shots), carry stride phase across walk, jog, sprint, add direction hysteresis (about 12°) or diagonals flicker.
- Enemies walking through walls: per-enemy A* on small cells measured lazily from collision, sweeps at chest and knee each step, fall back to a narrower radius after 0.6 s blocked, log enemies that haven't moved.
- Keep bodies out of walls with sphere sweeps ahead of head, hands and knees. Keep enemies out of the first-person lens by sliding them back near the camera; near clip plane 3.
- Tune glow per scene; night exposure turns small emissive values white. Emissive on eyes only.

## Performance (editor numbers)

- Foliage drawn at every distance cost about 100 ms GPU. An instance cull distance around 200 m took a scene from 8 to 57 fps.
- Merge overlapping shadowed lamps within 8 to 15 m into one shadow caster.
- Strand hair is costly up close. Offer Off, Light, Full.
- Default to high settings with about 67% render resolution and measure.
- The scalability API returns -1 when groups differ; don't clamp that to Low.
- `GAverageFPS` isn't visible to game code. Compute your own.
- New foliage can be invisible for minutes while shaders compile. Wait before judging.
- Upscaler plugins compile from source; frame generation only runs in Standalone.

## A level you can rebuild from scratch

1. Headless Blender generates terrain graybox, buildings, props, character and first-person hands.
2. A script makes placeholder audio.
3. One Unreal Python script imports everything and builds the level.

Keep the command list in the README so anyone rebuilds on a clean machine. A launch flag that visits every shot point, saves pictures and quits gives a screenshot tour.

## Packaging

- Data files (JSON under `Content/...`) must be in staged directories; menu and UI folders always cooked.
- Set `GameDefaultMap` to the menu and the editor startup map to the game map.
- Same-network co-op needs nothing extra; internet play needs Epic Online Services. To test co-op on one PC, run the game twice, host and join.

## Same game in Roblox too

A Roblox version reaches phones, Xbox and PlayStation with cross-play and no platform application. It's the short route to consoles while the Unreal version carries the visuals.

## Consoles

PlayStation and Xbox need platform approval, dev kits and certification. Unreal console access is free after approval. Have a registered business, a studio-domain email and a one-page pitch ready, and check current requirements.
