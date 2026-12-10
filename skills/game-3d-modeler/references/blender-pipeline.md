# Blender pipeline

## Blender without a desktop install

`pip install bpy` in a virtual environment gives headless Blender (modelling, modifiers, bmesh, Cycles CPU rendering, glTF and FBX export). Pin the version that matches your Python (bpy ships for one Python version per release). With pip bpy, `import bpy` before `bmesh` or `mathutils`.

On a desktop: `blender -b file.blend --python script.py -- your args`. Everything after `--` goes to the script.

## Script it

- Model with `bpy` scripts and commit them. Every asset is rebuildable from script plus source pictures.
- One script per asset or set, with shared helper modules (a small kit: profile extrude, loft, lathe, fillet, mirror, pillow shapes).
- One `export.py` rebuilds the models and regenerates any data file the game reads (for example a Luau module of rig sizes and joint offsets). Never hand-edit that generated file.
- A separate script renders promo art from the game's own models (icons 512×512, thumbnails 1920×1080).
- Render previews into `previews/` after each batch.
- Keep a quick clay render before any long bake. It catches shape bugs in seconds instead of after a 10-minute bake.

## Folder layout

```
assets/blender/    .blend sources and build scripts
assets/models/     exports (FBX, GLB)
assets/textures/   texture maps
assets/animations/ animation exports
previews/          renders after each batch
```

## Long jobs

- Background jobs in cloud sessions can be killed after about 30 minutes unless given a longer timeout. Chain long bakes and wait on the process id.
- Split very large numpy or bake jobs into chunks so they don't run out of memory.
- Commit as you go. Cloud workspaces can be wiped without warning.

## bpy gotchas

- `hide_render` isn't inherited. Hide every child.
- Applying a bevel runs `transform_apply`. Pass rotation in when building; never set it afterwards.
- A lathe arc's reference axis decides which half you get. Check with a render.
- Overlapping joined boolean cutters need `use_self`. A self-crossing outline breaks a bevel; build rings as outer minus inner.
- Big bevels erase small grooves (chequering). Start grip grooves above rounded bottoms or slivers are left.
- Export one UV channel (channel 0). Unreal and Roblox read UV0.
- Pad UV islands, or seams show black lines.
- A garment with many zero-area UV faces bakes into one corner pixel and shows black. Re-unwrap (smart UV) before baking.

## One model, many looks

- Split the model into meshes named `Group__Zone` (`LeftLowerLeg__Boots`, `Chassis__Plastics1`).
- Give each mesh a `Zone` attribute so the engine colours it per zone.
- Graphic styles are extra meshes shown or hidden (`GraphicA`, `GraphicB`).
- A fixed palette (around 16 colours) covers every slot.

## Free sources

- Animations: Mixamo
- Textures: Poly Haven, ambientCG (CC0). Poly Haven downloads worked with curl when Python's urllib got 403.
- Models: Kenney (CC0), Poly Haven
- Bodies: MakeHuman (CC0 assets) through the MPFB add-on
- Photoreal materials for Unreal: Quixel Megascans and Fab (free with an Epic account)
- AI 3D generation (free option that worked): Hunyuan3D-2.1 on Hugging Face Spaces, outputs GLB/OBJ. Treat generated meshes as a starting point: re-measure, clean up and re-check them.
- Avoid free models from in-engine stores (Roblox Creator Store) in shipped games: unclear origin, dead sound IDs, messy structure.

## Animation export

- Rig and animation data can be exported from Blender into engine code (for example Luau tables of joint rotations as quaternions, root motion in body-height units so two body sizes share one animation).
- Test the export: compare exported animation data against the Blender positions (a worst error of 0.0015 studs proved one export without opening the engine).

## What Blender can't do

Blender makes models and renders UI art. It can't build in-engine menus or HUDs. Those are built in the engine, ideally in code.
