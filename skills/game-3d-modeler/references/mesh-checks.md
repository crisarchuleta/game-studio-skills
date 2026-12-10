# Measuring and checking meshes

A glance at a render is not a check. These numbers are.

## After every batch

Run `scripts/mesh_check.py`:

```
blender -b model.blend --python mesh_check.py -- --pairs Helmet:Visor,Frame:Fork --all-pairs --max-tris 20000
```

| Field | Meaning | Fix |
| --- | --- | --- |
| `triangles` | After modifiers. Compare with the engine's per-mesh cap | Decimate, remove hidden faces, split the mesh |
| `size_m` | World size in metres | Compare with the real object's dimensions |
| `inside_out_shells` | Closed shells whose faces point inward. Thin shells flip easily | Recalculate normals outside, or flip that shell |
| `non_manifold_edges` | Edges shared by 3+ faces | Merge by distance, remove internal faces |
| `zero_area_faces` | Degenerate faces; can freeze cloth sims and break bakes | Merge by distance, dissolve degenerate |
| `loose_vertices` | Stray points | Delete loose |
| `sharpest_fold_deg` and spikes | Biggest angle between neighbouring faces | Smooth or rebuild that area |
| Pair `gap_mm` | Smallest distance between two parts that should touch | Move or extend the part |
| Pair `intersecting_face_pairs` | The parts pass through each other (clipping) | Push apart or trim |

`--all-pairs` reports any two meshes that intersect. Named `--pairs` also report gaps over `--gap-mm` (default 2 mm).

The script exits with code 1 when anything fails, so an export script can refuse to export a broken model.

## Measure angles, not height, on organic surfaces

On a dense mesh, a "maximum bump height" check can say a surface is smooth while it renders pointy, because the bumps are under 1 mm on 1 mm triangles. One clothing shell copied from body topology passed a bump check and still showed points on the chest: neighbouring faces met at about 40°. Rebuilding that area on an even grid brought it to 13° or less. Use `--sharp-deg 20` to `30` on clothing and skin.

## Checks that caught real bugs

- **Doorways and paths:** sweep a player-sized box through every doorway after any map change, against both colliders and meshes. Trim bars, baked-in plates and decor blocked entrances repeatedly.
- **Roof height:** measure where roofs sit on walls. A roof 2 studs too low let wall tops poke through.
- **Strap and neckline heights:** measure the body (shoulder top height across the strap width) before choosing garment heights. Straps that stopped short made a top look like a tube top.
- **Skin under clothes:** after deleting skin under a garment, print the skin faces still inside the garment's area. Only the margins at neckline and armholes should remain.
- **Clipping probes:** for animated characters, measure the deepest penetration of any body part through clothing or walls before and after a fix.
- **Coverage audit:** count visible placeholder parts after a mesh pass. One pass went from 6,937 to 12, proving it was complete.
- **Orientation:** an engine importer can turn a mesh 180° with the same bounding box. Fit by relative positions of parts, not box sizes.

## Fit to references numerically

- Take key dimensions from the scaled reference (wheelbase, overall length, seat height, helmet width) and assert them in the build script.
- Silhouette fit: render an orthographic view at the reference's scale and compare outlines.
- For grips and hands, solve joint angles numerically so every finger bone rests on the surface, never inside (see `characters-and-clothing.md`).

## Before saying "done"

- Mesh check passes with zero problems.
- Grey renders from at least four views look right and match the references.
- Each piece looked at five times from different cameras.
- Say which checks ran, with the numbers, and what still needs to be seen in the engine.
