# Characters and clothing

## Build characters in Blender from the start

Characters built from engine primitives (Roblox parts, Unity cubes) get rejected as "not real people". Use them only as an in-game fallback while meshes load, never as finished work. That goes for store characters, skins and blueprints too.

## Bodies

- **MakeHuman** (CC0) through the **MPFB** add-on gives realistic bodies. MPFB and its asset pack install headless with `bpy.ops.extensions.package_install_files`. If its file host is blocked, reuse existing `.blend` bodies.
- MakeHuman's own clothes tend to look off. Dress a body in simple underwear and make garments in Blender.
- **Split the pipeline:** a small script on the desktop exports the posed body as OBJ plus JSON (each vertex's main bone, bone positions). Cutting, posing, scaling and gear run headless anywhere, so re-runs need no desktop time.

## Cutting a body into Roblox R15 parts

- Resize each of the 15 parts to its pieces, and move joints and Motor6D C0/C1 onto the character's own joints, or animations look wrong.
- Cutting by majority bone leaves fins and holes at the shoulders. Use smooth skinning (weights from each vertex's position along its bone) and let the child part also take the parent's faces near the joint.
- Or skin the mesh to R15 bones so standard animations drive it.
- Write a generated layout module (part sizes, joints, gear offsets, skin-mesh sizes and offsets). Skin meshes with hidden faces removed are smaller than their part and need their own size and offset.
- Any head swap must re-point the Neck joint, and custom match bodies set `RequiresNeck = false`.

## Clothing

- Clothes made by offsetting the skin copy its topology, and that shows. MakeHuman packs dense triangle fans at the nipples; offset copies kept rendering them as points no matter how they were smoothed.
- **Fix: put the chest on an even grid.** Sample the skin radius on an angle × height grid around the torso, build a smooth envelope there (blur, then clamp at skin + 8 mm, repeated), and move cloth vertices onto it radially. Keep the plain offset above the chest so straps follow the shoulders (a cylinder grid can't represent shoulder tops and makes a fin).
- Work out the torso axis from the whole torso, not the garment (a garment has no front at the neck scoop, so its axis jumps).
- Measure shoulder-top height across the strap width before picking garment heights.
- Delete body faces under clothes, then print what skin is left inside the garment area.
- Put wear, dirt and decals on separate thin shells. In Roblox a SurfaceAppearance overrides the part's material and colour, so camo on the body underneath disappears.

## Cloth simulation (Blender)

- Push vertices along the normal only. Snapping stacks vertices into zero-length springs; the sim goes NaN and freezes silently. Remove doubles first.
- Pinned edges keep their build offset, so necklines float. Seat the cloth on the shoulders after each drape.
- Garments are closed shells; a clipping checker must count outer faces only.
- Re-unwrap a draped garment before baking, or zero-area UV faces bake black.

## Live cloth in Roblox (no built-in cloth)

A Verlet grid of bones in the skinned mesh, collided against round-cone capsules on the limbs and lower torso, run on the client for the nearest few characters. Writes to `Bone.Transform` survive the Animator. Merging limb cones, per-column capsule shortlists and 1/60 substeps took one skirt from 15 ms to 3 ms per frame.

## Skin and UVs

- Pad UV islands or seams show black lines.
- Roblox gets only the colour map from many pipelines, so judge colours, not Blender reflections.
- Photo projection of a face onto a shared head with a re-unwrap works for likenesses, but only with that person's consent and never for uploads that could be read as impersonation.

## Hands and grips

- A fixed finger curl looks fake and phases through the grip. **Solve each finger's three joint angles (and the thumb) numerically** with numpy so every bone rests on the grip surface, never inside. Search the grip point too.
- Measure where the engine's first-person arm actually puts the hand relative to the weapon, and use that frame. Then adjust the grip point by data only.
- Write the real hold per weapon type (firing hand high under the grip, support hand on the handguard, pump hand wraps the pump) and check each against reference photos.

## Roblox moderation (accounts have been terminated over this)

- A texture for one body part holds only that part's UV islands. Everything else is flat skin colour. No torso, chest or groin regions from a full-body atlas.
- No bare torso meshes. Bake a simple tank top and shorts into realistic bodies.
- Clothing smooth and loose, nothing shrink-wrapped showing chest detail. Zoom a grey render on every shirt's chest and check the face angles there.
- No blood, wounds or gore on any upload.
- Look at a grey render and at the texture itself before every upload. Realistic bodies need the user's explicit go.
- Sell no look-alikes of characters someone else owns.

## Realism checklist

- Proportions from reference photos or real measurements, not memory.
- Small details from the reference kept unless the user says otherwise.
- Pose bodies from reference photos where possible.
- Nothing clips: body through clothes, hands through grips, head through walls or the camera.
