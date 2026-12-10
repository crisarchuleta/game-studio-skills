# Getting models into the engine

## General

- Model in metres. Apply scale and rotation before export.
- Keep the `.blend` and a `.glb` next to every FBX.
- Check every export for inside-out shells (`scripts/mesh_check.py`) before upload. Thin shells flip easily.
- One UV channel. Pad islands.
- If textures go missing on FBX, try GLB, and the reverse.
- Split files over the transfer or upload limit (about 20 to 25 MB has been a practical cap) into several models.
- The game should run with placeholder blocks and warn in its log when models are missing, so code can be tested before art arrives.

## Roblox

- Roblox units: studs. A common real-scale mapping is about 0.28 m per stud (a 1.8 m person ≈ 6.4 studs); another project used 3.3 studs per metre. Pick one, write it in the project notes, convert once.
- Per-MeshPart cap has been 20,000 triangles (check current). Keep big map pieces under about 10,000 so exporters can split them. Open Cloud uploads: 20 MB per file.
- **File → Import 3D**, one model at a time. Don't tick "Merge meshes" for models split into colour zones.
- The importer names parts after glTF **mesh** names, not node names.
- The importer and Open Cloud uploads can turn meshes 180° about the vertical axis in their own frame, with the same bounding box. FBX has come in turned 90° about X. Keep a per-mesh flip flag in the engine's mesh table, and fit pieces by relative positions.
- Give meshes that must line up (bark and moss) one shared origin.
- Selecting several import rows names them all "Scene". Rename one at a time; Tab in the rename box types a tab character.
- **File → Import Roblox Model** caches by file path. New filename each build.
- Rigged characters: import with rig type R15 and constraint type Legacy (Motor6D) if the game's scripts expect Motor6Ds.
- Place imports exactly where the code looks (for example `ReplicatedStorage.Assets`) with the exact names it expects. Large mesh libraries go in ServerStorage so clients don't download them.
- Privately uploaded meshes load only for the uploader's account.
- Images over 1024 px are shrunk. Split big images.
- Clothing templates: 585×559. Scan the official template for exact block positions; never estimate.
- Moderation: see `characters-and-clothing.md`.

## Unity

- Blender Z-up to Unity Y-up: check orientation and scale (1 m = 1 unit) on the first import.
- FBX imports directly; GLB needs a glTF package (for example glTFast).
- Enable Read/Write on meshes scripts change or mods need.
- Pink materials: switch shaders to the project's render pipeline.
- Prefab naming must follow whatever the game or mod system expects, usually underscores, no spaces.

## Unreal

- FBX from Blender can arrive at 1/100 scale. Characters imported tiny get useless physics assets; delete them and re-import at full size.
- FBX flips Y (Unreal y = -Blender y). Convert metres to centimetres in one place.
- If the Interchange FBX importer misbehaves, `Interchange.FeatureFlags.Import.FBX 0` returns to the classic importer.
- Remove a white vertex-colour layer from the source, or it overrides yours.
- Masks and ORM textures must be linear (sRGB off). Normal maps need normal-map compression.
- Translucent meshes need Nanite off. Materials used on Nanite or skeletal meshes need those usage flags or they go grey when packaged.
- Huge texture imports can run out of video memory: import on an empty level with the realtime viewport off and screen percentage at 50, then place assets on the real map in a second pass.
- Check every import with an editor Python script (wrong compression, sRGB on masks, Nanite off, instances with no parent) and log totals.
- Use free real scans (Megascans, Fab) for ground, plants and rocks; hand-model only what can't come from there.
