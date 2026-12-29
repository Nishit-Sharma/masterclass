# Games and walkable 3D scenes

Use with [open-ended builds](open-ended-builds.md), which covers the first slice and how to make a build drivable. Building the models themselves follows [3D models](visual-assets.md#3d-models). If a skill for the chosen engine is installed, load it for setup.

## Brief

- Write what the player can do, not what the world contains, and the core loop in one sentence. When joining an existing game, write the loop the code actually runs.
- List what must change while the game runs (sun, breakable walls, moving lights) before choosing an engine or lighting. Light that never changes can be baked. Anything on the list cannot, and changing the list later means redoing the bakes.
- Before each new area, write a short walk through it in words (what the player sees, hears and touches) and get the user's OK.
- Save one target image per key moment, and compare each build from the same camera position. To get a target that lines up, have an image editor turn your own screenshot into a photograph, with a real photo as the guide for light and materials. Reject it if the camera or any object moved.
- For a realistic place, finish one room first and give the user a link as soon as they can walk in it. Turn around at every stop, since the view back must be as convincing as the opening one. Hold camera and exposure fixed while comparing light.

## Feel

Get one action feeling right before adding a second. Keep feel numbers in one file and expose them in the tweak panel. Translate the user's words into the setting to try first:

| The user says | Try first |
| --- | --- |
| jumps feel unfair | accept a jump 50 to 150 ms after leaving a ledge and 50 to 150 ms before landing |
| floaty | stronger gravity on the way down, shorter hang at the top, jump height that follows how long the key is held |
| sluggish | input delay, acceleration, turn rate, which animations can be cancelled |
| slippery | ground friction, stopping distance, feet that slide |
| hits feel weak | hold 3 to 6 frames on a heavy hit, then sound, small shake and flash together |
| camera makes me sick | smoothing that is equal at 30 and 120 fps (`1 - (1 - k)^(dt / 16.67)`, with dt in ms), less shake, and a switch to turn shake off |
| boring | the loop, its reward and how often something happens, before any new content |
| lost | landmarks, light and paths that point the way |
| stutters | the slowest 1% of frames, then shader compile, loading and memory churn |
| choppy, but the frame counter is high | log one object's drawn position every frame. If it stands still in more than a quarter of the frames while it should move, it is snapping to whole pixels or to the physics step, so draw it between steps |
| looks fake | wrong material values, no bounced light, no contact shadow, repeating textures |

Tune what exists before adding a system. Check that a feature is switched on in the mode people launch. Each new effect ships with an off switch, a frame cost and a check. Capture it on and off from the same camera. If the two images are identical, the effect is not running.

## Audit a whole game

Use when the user asks what the game is missing or how to make it better. For one complaint ("floaty"), use the table above. This stays read only until the user picks.

1. **Learn the rules.** Note the frame budget, the look and any limits the user set. Write the loop as the code really runs it, and the mode people launch.
2. **Read in five tracks:** feel and controls; loop, rewards, interface and sound; correctness, saving, networking and tests; speed and world detail; light, materials, camera and picture stability. Give each track to a reader when helpers are allowed.
3. **Grade each technique** as have, built but switched off, partly there, missing, or does not apply. Cite the line of code or "none found". Open every cited line for a bug or headline yourself. Code shows what exists. Captures and play show whether it is good.
4. **Decide for each gap:** build it, leave it out with one line why, or adapt it (a game with no fighting can use a hit pause for a crash). Tune what exists before adding anything.
5. **Plan.** First come real bugs, dead settings and the measurements later work needs. Next comes spare speed, then anything that adds detail. Each item names its off switch, its cost and the check that closes it.
6. **Report** the totals, the five biggest findings, the plan in one line per phase, what was left out, and the choices only the user can make. Offer to start with the first phase.

## Looks wrong

Switch off one part at a time (textures, each light, shadows, reflections, screen effects) until the fault goes away, then fix that part. Do not hide a lighting or contact fault with a colour filter. Usual causes:

| What you see | Look at first |
| --- | --- |
| objects float | missing contact shadow, or a gap under the exported mesh |
| grey, washed-out shadows | a constant ambient light; use sky or surroundings light that corners can block |
| bright lamps turn flat yellow or pink | tone mapping that clips each colour alone; try AgX or ACES |
| surfaces sparkle when the camera moves | surface detail finer than a pixel |
| too clean | wear where feet, hands and water go, never even noise |

Shrink a capture to about 160 px wide in grey. The place the player should go is still the first thing you see.

## Build it to be tested

- Expose one debug object with the player's state, a ready signal, draw calls, triangles and queued loading jobs. Add named test scenes that load a place and camera.
- Record inputs with the seed. When a score can win a prize or a place on a shared board, send those inputs with the build number and let the server replay them and set the score. For a bug, replay the exact inputs that caused it before and after the fix. When an input did nothing, find what swallowed it (a menu, a pause, a cooldown).
- Test shader maths by calling the same shader functions from a small test shader that writes each result into a pixel of a floating-point image. Read the pixels back and compare them with a separate calculation in ordinary code. A software renderer can run this on a machine with no graphics card.
- Run separate journey tests through the real controls.
- Take what the player sees, what they collide with and what hurts them from the same source, and make all three ready together. Keep the old piece visible until every replacement piece is ready.
- In very large worlds, draw relative to the camera, since positions far from the origin jitter.
- Time footsteps and landings from distance actually moved after collision, not from the key press. Give the game a mute control from the first sound.
- At doorways and boundaries, capture a frame just either side of the line with motion and grain off, facing both ways. Any visible jump is a bug, and the pair stays as a test.

## Performance evidence

- Name the renderer with every frame time. A headless browser often draws in software, which says nothing about frame rate on a real graphics card.
- Record the real drawing size in pixels. A quality setting can cap it well below the screen, so show that size in the settings menu.
- Fix what runs every frame first, then what runs on spawn, then what runs once at load.
- Draw every effect, weapon, enemy and overlay once behind the loading screen, and compile a new area before adding it, since the first draw of anything can stall the game. Time the first shot, the first explosion and the first area change separately from the average.
- Cap the 3D resolution separately from the interface so text stays sharp.
- Count graphics memory, not file size. A 2048 px square image takes about 21 MB on the graphics card however small the PNG is, unless it ships in a compressed graphics format such as KTX2.

## Browser checklist

Check each of these on a 3D page or browser game before showing it:

- WebGL missing or lost shows a readable fallback, never a blank canvas.
- Pixel ratio is capped at 2.
- Geometry, materials, textures and render targets are disposed when their scene goes. Restart twice and confirm memory, listeners and loops do not grow.
- Many copies of one mesh are drawn as instances.
- The frame loop creates no new objects, so memory cleanup does not cause stutter.
- Two surfaces at the same depth do not flicker. Separate them or offset one.
- The frame delta is clamped, so returning to a hidden tab does not throw the player through a wall. Play a minute with each frame held at about 60 ms: nothing freezes, passes through a wall or changes speed.
- Pointer rays test only the objects that can be picked.
- Characters and vehicles face the way they move.
- The camera does not pass through walls or cut into the player.
- Colour textures are marked sRGB and data textures (normal, roughness) are not.
- Metal and glass have an environment map to reflect.
- The on-screen display reads like a game's (health, score, goal at the edges), not like a web dashboard of cards. Menus and loading screens belong to the game too, with sound on each action, buttons that react at once, and the game's own world behind them.
