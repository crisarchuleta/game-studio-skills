# Design and monetization

## Loop and pillars first

One paragraph for the core fantasy, then 3 to 5 pillars every change must keep true. Example:

> You spawn at your own compound on a huge shared dune map. You ride, hit ramps next to friends, and every landing pays cash. Cash buys machines that earn more and upgrades that make you faster, so you can clear bigger gaps.

## Tycoon and simulator patterns

- Exponential upgrade costs.
- A themed zone at each milestone.
- A rebirth reset that unlocks something visible.
- First-time bonuses for big moments (first clear of a gap).
- Tween-in build animations on purchase.
- Droppers and props that look like the theme, not cubes.
- Group bonuses for playing near friends.
- **Fast start:** a very cheap first buy, then a new button every 20 to 60 seconds.
- Show only the next two upgrades, so there's always a goal in front of the player.
- Collectible rarities paying 3x, 10x and 50x, each with its own sparkle, banner and sound.
- Cash that rolls up smoothly and numbers that float up.

## Retention

- Seven-day login calendar with rising rewards; decide whether a missed day resets it.
- Session gifts at set minutes of play.
- Three daily challenges, the same for everyone so friends do them together, reset at midnight UTC.
- One-time milestones, some with gear.
- Codes that work once per player, kept on the server.
- A badge count on the rewards button.
- Shooters: levels and prestige, weapon levels with attachment unlocks, mastery camos, daily missions, weekly challenges, an AFK area that pays slowly.

## Replay value

- Generate content per server (new ruins or puzzles each server).
- An easy default and a realistic option in one game.
- State the difficulty target in words, check it with a simulator.

## Social

- A shared map with no instancing makes "play with friends" simple. Friend name tags through terrain and a "Ride To" button did the rest.
- Party rule that worked: open servers, but strangers never join your team; teams are invite-only from friends or the current server.

## Events that worked in an open world

Races, checkpoint runs, a timed trick contest, a minimap with friend markers, a trophy hall, a showroom displaying the player's current vehicle and look.

## Admin panel

Give currency or items, teleport, heal, solve content, spawn or clear enemies. In Studio, whoever plays is admin. Live: the owner plus user IDs in Config, checked on the server.

## Monetization that shipped

- Dirt-bike tycoon: cash packs, 2x cash boost, unlimited boost, as five developer products.
- Large cosmetic-only shooter: character and car customising (about 99 Robux each, 149 both), rides (80 each, 200 all), operator packs and gun skins (15 each, pack price), small attachments from 1 Robux, emblems, emotes, a 50-tier battle pass with a 400 Robux premium track.
- Zombies game: 80 Robux one-time starter kit, 400 Robux battle pass, skins around 240.
- Domino-style tycoon plan: four passes (2x coins, auto-push, VIP, a character) and five products (three coin packs, gems, a timed boost).

## Ideas worth reusing

- **Size currency packs in "average actions"** so a pack scales with progress and is never worthless late.
- Show items without an ID yet as "Soon".
- Keep the price label in Config next to the ID.
- A Studio flag that grants every pass, off before publishing.
- Balance with a simulator. Write how the curve should feel and where the first rebirth lands.
- Write the store page in a doc: title, description ready to paste, settings, icon and thumbnail specs.
- Seasonal swaps switched by a date in Config, with an override for testing. Ship a battle pass hidden, turn it on by flag.

## Principles

- Make the game fun first, then add the store.
- Sell things that feel good: cosmetics, boosts, convenience, fun consumables.
- No fake scarcity, no paywalls dressed as progression, no pressure. Young audience, and platforms enforce against it.
- Passes for permanent perks, products for consumables.

## Using a reference game

Name the mechanics that make it good and keep those: "like a tricking game, but with simpler, more controllable third-person controls"; "a hero battle royale: slide-jump movement, a ping system, ability characters, a closing ring, loot tiers". Then build under original names (see `original-ip.md`).
