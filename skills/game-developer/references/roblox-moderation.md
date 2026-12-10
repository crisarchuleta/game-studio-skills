# Roblox moderation

Real accounts have been terminated over skin textures and moderated over gore on enemy textures. Check every upload against these rules.

## Skin and bodies

- A texture for one body part holds only that part's UV islands. Everything else on the sheet is flat skin colour.
- No torso, chest or groin regions from a full-body atlas. An uncropped body atlas was read as nudity.
- No bare torso meshes. Bake simple clothing (tank top and shorts) into realistic bodies.
- Delete body faces hidden under clothes, and skin only what's visible (head, neck, hands, shins).
- Realistic or photo-real body meshes need the user's explicit go before upload.

## Clothing meshes

- Smooth and loose. Nothing shrink-wrapped that shows chest detail.
- Zoom a grey render on the chest of every shirt before upload. Measure the angles between neighbouring faces there, not just bump height (see the game-3d-modeler skill).

## Gore

- No blood, wounds or gore on any Roblox upload, including zombie textures. Archive bloody decals and upload clean ones.

## Before every upload

- Look at a grey render and at the texture itself.
- Check the image's own moderation status, not just the Decal's. A roughness image was rejected while its Decal said Approved.
- Sell no look-alikes of characters someone else owns.
- Use assets only from sources with a clear licence. Keep a ledger of where each came from and credit them in game.
- Avoid free Creator Store models: their origin can't be checked, and they bring dead sound IDs and messy structure.
- Never use audio taken from another game, show or film.

## Open Cloud upload limits (check current numbers)

- 20 MB per file. Split big areas.
- Keep mesh pieces under about 10k triangles for map exports; the stated MeshPart cap was 20k triangles and 4 bone influences per vertex.
- Making many MaterialVariant texture packs at once hit HTTP 429. Re-set any that failed before publishing.
- New uploads look plain for a while while Roblox processes them.
- "User is moderated" from the API means the account is under a moderation hold.

## After a ban

Images on the account may fail to load for a while. That's the ban, not a game bug.
