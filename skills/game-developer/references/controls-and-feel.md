# Controls and feel

## Three input types from the start

Every action gets a keyboard key, a controller button and a touch button. Define each move once as an input action with all three bindings, so a held button behaves exactly like a held key, and prompts follow whatever the player last used.

Vehicle game reference bindings:

| Action | Keyboard | Controller | Touch |
| --- | --- | --- | --- |
| Gas | W | R2 | stick |
| Brake / reverse | S | L2 | stick |
| Steer | A / D | left stick | stick |
| Boost | Shift | X | BOOST button |
| Reset | R | D-pad up | |
| Get off | F | B | EXIT button |
| Flip (air) | S / W | left stick | pull back / push |
| Tricks (air) | hold Q / E / C | hold Y | hold TRICK + stick |

Controller players expect triggers for gas and brake. Driving on foot-games: right trigger gas, left trigger brake, one button to get in, hold to get out, D-pad to change seats, stick click for view.

Design so one hand steers and the other shapes the move, using keys already held. Tap for a small jump, hold for a high one.

## Prompts match the device

- Detect the active input type and draw matching glyphs. One prompt-bar component takes keyboard, gamepad and touch entries.
- `UserInputService:GetImageForKeyCode` gives the controller glyph on Roblox.
- Show an on-foot hint bar with a controller when no window is open.

## Controller menus

- Visible highlight, A to select, B to back, a way to open the menu on foot.
- Move by direction: down goes to the button below, preferring the same column.
- Wrap at edges, scroll to keep the cursor in view, right stick scrolls, D-pad nudges choice rows.
- Keep the cursor on the same button when a list redraws after a purchase (find it by name).
- Open each tab on its main button.
- A pop-up ignores confirm for its first 0.4 s.
- A guide bar with first-visit tips per page.

## Touch

- Offer layouts as a setting (simple and classic) and rebuild live on change. Let players move and resize buttons.
- Floating move stick; pushing past the rim sprints.
- Fire button doubles as a look pad when dragged.
- Hold a button for its second action (hold crouch to go prone).
- Show buttons only when useful (melee when an enemy is close).
- Make HUD elements tappable where natural (tap ammo to swap weapon).
- Test for overlap at several phone sizes before Studio.

## Movement

- Derive directions from the camera: camera forward, crossed with up, gives right. Hand-written yaw maths broke three times in one project before this fixed it.
- Acceleration and friction so movement doesn't glide.
- Cap frame delta (0.033 s) so a slow frame doesn't launch the player.

## Shooter feel

- Aiming down sights means the sight line sits on the screen centre. Store rear and front sight points per gun and turn the gun so that line is on the camera axis. Zooming and nudging the gun isn't enough.
- Each frame, trace from the camera to the aim point, turn the gun so the bore runs through it, fire from the muzzle point.
- Aim in fast (about 0.15 s), snap back quickly.
- A distinct reload motion per weapon type.
- Health regenerates after a short delay, then fast.
- Hands really hold the gun. Write the hold per gun type: firing hand high under the grip, support hand on the handguard (not the magazine), pump hand wraps the pump, revolver support cups the firing hand. Solve finger joints against the grip mesh; no finger inside the gun.
- Apply look input and camera at the start of the tick, before hand IK, and gun bob before IK, or hands lag a frame.
- Aim assist for controllers and phones.
- Expose live debug values so holds and recoil can be tuned while watching.
- Substep recoil springs (8 ms) and reset on NaN; at 33 ms steps one went unstable and the gun vanished.

## Vehicle feel

- Feel beats realism. Fun first.
- Low gravity makes jumps floaty and fun. Config value.
- Raycast suspension and arcade steering on the client.
- Leaning into turns reads well. Too much steering assist feels weird.
- When the user says it felt better before, go back to those numbers and change one thing.
- Ramps need a steep face and a long run-up so players can send it high and far.
- Surface type can change grip.

## Tricks

- Hold a trick in the air, let go before landing. Landing mid-trick is a crash.
- Hold-to-rotate beat tap-to-flip for control.
- Combo multipliers with points on screen. Pay on landing, checked by the server.
- A "trick lab" test that runs every trick from every takeoff and reports which land clean.

## Feel tied to progression

In a tycoon where upgrades make you faster, put a speed requirement on each gap jump and tune each upgrade stage to unlock the next gap. Any retune must keep that ladder.

## Difficulty

- Start easier than you think. A zombies game ended at 4 hits to down, slow walkers early, runners from round 5, sprinters from round 10.
- Give round-based games a way to win (an exfil after round 20), or players quit with no goal.
- Enemy voices: one shared voice slot, 3 to 7 s gaps, only a few enemies vocal.
- Write the difficulty target in words and check it with a simulator: "a beginner alone reaches about night 25, any two players can win".
