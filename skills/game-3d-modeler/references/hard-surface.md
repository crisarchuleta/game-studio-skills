# Weapons, vehicles, props and buildings

## Weapons

- A small kit in millimetres (profile extrude, loft, fillet, text, pillow for grips) and one script per weapon.
- Start from the weapon's real dimensions and side-view references.
- Keep attachment mount frames (rail positions, muzzle point, sight points) as data, so attachments fit every remodel and code can aim from the muzzle.
- Store rear and front sight points per weapon so the game can line the sights up with the camera.
- Drum magazines: the round face points forward (disc axis along the barrel).
- Bright silver bolts read white in game. Use dark steel.
- Real firearms may keep real model designations in names (M4A1, MP5); no maker logos. Put your own roll marks on the receiver.
- Weapons from a TV show or another game, even renamed, are still theirs. Design original ones.

## Vehicles

- Rail-loft bodies from reference silhouettes (side and top), then panels (doors, hood, trunk) as separate meshes with hinge pivots at the real hinge line.
- A glass line, lamps, an interior with seat points (empties the engine uses to seat players).
- Wear shells, badges and plates as separate meshes.
- Original body designs with invented names, even when a real car inspired the shape. No real badges.
- Split colour zones (`Chassis__Paint1`, `Chassis__Plastics`, `Wheels__Rim`) so one model takes many looks.
- Budget example from a published dirt-bike game: rider about 8.7K triangles total, bike about 30K total, every single mesh under 5,000.

## Props and modular pieces

- Name pieces `<Prop>__<Role>` with optional suffixes, and export small marker cubes for origin, right, up and back, so engine code can lay each piece into the frame of a placeholder part.
- Export a manifest of piece names and counts. The engine import script prints how many it expected and found.
- Reuse generic pieces by material style and proportion bucket instead of a unique mesh per prop.

## Buildings and maps

- Model from real-world architecture of the right era and region, not from another game's buildings.
- Keep the gameplay map (collision, doorways, spawn points) as the truth, and fit the art mesh over it.
- Doorways: no trim bars, cap bars or baked plates across the opening. Check with a player-sized sweep after every change.
- Roofs: measure that they sit on top of walls, not inside them.
- Vary nature: many species, rotations, leans, sizes. One tree repeated looks fake.
- Split very large areas into cells so no single mesh passes the engine's triangle or file-size limits.

## Real-place references

For a real location (a skatepark, a street), take measurements from a zoomed satellite view and known object sizes (a car, a person, a standard step), then build to them.

## Engine-side checks for hard-surface sets

- Turn a remodel set on only when every mesh in it has loaded, so players never see half a weapon or car.
- An audit that counts leftover placeholder parts proves the mesh pass is complete.
