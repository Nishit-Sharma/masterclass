# Visual assets: generated images, 3D models, merch, print, and brand art

Use for every generated or processed image (app and theme art, wallpapers, illustrations, posters, brand art), for 3D models, and for apparel, stickers, totes and packaging. Section 1 covers merchandise and brand work for an existing brand or shop, and section 4 covers brand marks; sections 2, 3 and 5 apply to every image, and [3D models](#3d-models) covers building one. A one-off personal piece (a party poster, a card) skips section 1, asks only for the facts on it (names, date, place, mood, size) and follows the gate's greenfield rule, a draft built from references with no board. With no image generator, build it from type, shapes and the user's photos, and export it. An image placed in an interface also follows frontend's [imagery rules](frontend.md#color-surfaces-icons-and-imagery).

The [visual acceptance gate](frontend.md#visual-acceptance-gate) applies in full: kept work first, a numbered board, the user's pick as the acceptance test, approved pieces locked. **Done** is the user picking from rendered concepts; print checks (size, DPI, transparency, ink count) come after a pick, never in place of it.

## 1. Ask the user-owned facts first

Start from the user's kept designs for this brand as the gate describes, and restate their saved method (inputs and their roles, one prompt per concept) as the plan for new work. Then ask the rest in one message, with a recommended default for each:

- **Brand hierarchy and marks:** which name is primary, which logo/mascot must appear, and on which pieces (default: the official logo on every piece).
- **Aesthetic lane:** two or three named examples the user likes (brands, shops, drops), and what to avoid.
- **Product set:** garment/item types and colours, and which existing designs to keep or replace.
- **Platform and target:** the print-on-demand or shop platform, the exact shop/account to write to (prefer a test shop), and whether drafts must stay private.
- **Roles:** which model or tool designs, which generates images, which reviews, if the user has preferences.

Read the platform's current upload spec and capability per product before building any pipeline or fanning out workers: which placements (front, back, sleeve, all-over), sizes and print methods each blank actually allows. Brief only placements the product supports; a design for a placement the vendor cannot print is a wasted round. If it accepts a raster at a given size, deliver that.

### Merch at full strength

Open the installed `apparel-design` before the first concept, for its genre sheets, print-file checks and true-scale mockups. With or without it, a lead piece passes these or is "ok" at best:

- **It reads from across a room.** One hero, the name or one figure, stands 3 to 5 in tall. A name of eight letters or more is at least 2.8 in tall and spans half the garment's width. Shrink the mockup to 160 px wide and write down what you can still read.
- **It fails if it would work for any other group with only the name swapped.** Start from a printed thing in the group's own world (a ticket, a label, a sign), zoom in on the part people know it by, and carry its print effect all the way.
- **It is placed in inches from the collar,** not centred on a canvas: left chest 3 to 4 in wide, full back 11 to 14 in wide, both starting 2.5 to 4 in down.

## 2. Approve references before designing

Run the gate's numbered board with the deliverable's artifact class (apparel product photos for apparel, sticker sheets for stickers), sourced from shops, brands and the references the user points at, and get picks before any design work. Greenfield work follows the gate's greenfield rule instead. Keep the class the user states; "anything that looks good" widens the brands, not the artifact class.

## 3. Keep generated images from reading as AI-made

- **Use the user's references directly first:** when the user supplied images that fit the role, crop, scale, tint, mask or blend them before generating anything. A real photo given two colours is still a photo; one filtered to imitate a reference counts as generated.
- **Official kits before generation:** when the owner publishes usable art (a fan kit, press kit, brand kit or asset pack whose terms allow the use), build from those pieces as published before generating new art, and say which pieces came from where.
- **Generate from images, not text alone:** pass the approved reference images to the generator as style inputs, each with its role in the prompt. Text-only prompts are for exploring subjects, never for matching a style the user picked. Say in one sentence what each contributes and spend the rest of the prompt on the content. Describing the look again in words competes with the picture.
- **Check for AI tells before showing:** put each output at full size beside its reference, and fix or drop it if it shows any of these:
  - even, unbroken line weight;
  - plastic or airbrushed shading, or a soft glow with no light source;
  - symmetrical faces with stock expressions;
  - detail spread evenly with no focal point;
  - centred, posed framing;
  - mushy text, hands or small objects;
  - colour that matches no real printing or paint process;
  - captions, jokes or slogans that appear nowhere in the references.
- **Finish toward the real medium:** process the keeper toward the medium the reference uses (line screen or halftone, grain, misregistration, a limited ink palette, or a vector trace for flat art), then recheck it beside the reference.
- **Report the gap:** show each piece with its reference and the differences still visible. A reviewer who did not make the piece compares it with the reference at full size before the user sees it.
- **Pause on a new reference:** when the user changes the guiding reference, stop the image batches that depend on the old one, restate the new target in one line, and get the user's OK before generating more.

## 4. Generate with official assets and a written method

- Use official files for brand marks (logo, mascot, wordmark); an authorized photo of the real blank or another approved reference may join them. List every input with a numbered role in the prompt.
- For a new mark, build it from one fact about the brand (its initial, its main action, or two of its ideas fused), simplify it until it reads at favicon size in one colour, and show it on three real touchpoints (app icon, page header, one physical item) before refining. When a symbol adds no idea you can name in a sentence, ship the wordmark alone. A mascot keeps its face readable at 48 and 24 px, and each pose moves the whole body (a lean, a squash, feet off the ground) rather than one limb.
- Write one prompt per concept in labelled lines: use, item and placement, reference numbers with their roles, scene, framing, light, palette, exact words in quotes, must keep, avoid. Add no object, slogan or brand the user did not ask for. For an edit, write `change only X; keep Y unchanged`, repeat it every round and change one thing at a time. The installed `imagegen` has worked examples.
- For a series, write one template prompt with fixed parts (subject and how it sits in the scene, light, type layout, colour, marks) and named slots, then vary only the slots. Give each subject class its physical rule, such as vehicles resting on the ground, and a default for an empty slot. When text must stay sharp or the words change often, build the template in code: measure the reference (grid, margins, type sizes and weights, what the eye hits first), build it empty in your own fonts with every word and image as a variable, render it beside the reference, list each visible difference, then fix and render again. For the same room, person or product across pictures, write one exact description of what stays fixed (sizes, where doors and windows are, camera height and angle, features) and paste it word for word each time, with the first approved picture attached. Check each result against that picture for anything that moved.
- Show each garment concept front and back on a photo of the real blank at true scale. Flat art on a gradient hides size mistakes, and a styled scene hides the garment.
- Posters and print pieces: 2 to 3 inks plus paper, one illustrated scene, one display word group, one information band.
- Before promising a format (transparent background, print resolution, exact size), generate one probe image and inspect it (alpha channel, pixel size). Generators often return source-size images or soft alpha ([probing a capability](compatibility.md)).
- Prefer real or licensed photography to a generated photoreal scene; label generated ones.
- Save the method (prompts, asset roles, settings) beside the outputs so a later run can reproduce what the user approved.
- **1:1 adaptations of a reference piece:** before generating, list what must carry over (effect, typeface class, placement, word count, colour count) and what must change (brand words only). Use only approved words and keep the brand name whole on one line. Check each output against that list side by side with the reference.

### 3D models

- **Pick the method by shape.** Write code for anything you could measure with a ruler (furniture, machines, buildings). Use a model generator or a sculpted asset for faces, animals, cloth and other organic shapes, which come out of code looking like toys.
- **Get flat references.** Use one image per side at the same scale, with no perspective and no shadows. When you generate them, approve the widest view first (the front for a figure with arms out, the side for a four-legged animal) and make the other sides from that image. Scale them to one height and check that eyes, shoulders and feet line up. Never make the reference from the model's own renders.
- **Agree on numbers before geometry.** List every part with its size, position, colour and the part it attaches to, and get the user's OK on the list.
- **Build one part at a time.** Render it from the reference's angle, compare the two side by side, and stop after three rounds of fixes to show the user the gap that remains.
- **Test the whole route early.** Load a rough version into the real app before adding detail. Then take the hardest part all the way through (model, bake, export, view in the app) before repeating the steps on the rest.
- **Check the assembly by measurement.** Measure the gap between each part and its parent, the overall size against the list, and the triangle count, and render front, side and three-quarter views.
- **Get a fresh reviewer** that has seen only the reference and the renders. It returns at most five problems, each with a fix in numbers.
- **Textures:** make the colour image evenly lit, with no highlights, shadows or joint lines in it; shine and roughness belong in the material, because a painted highlight stays still when the camera moves. Keep colours off pure black and pure white. Charcoal is about #272727, and the white of an eye is a pale tan. If metal looks dull, give it something to reflect before changing the material. Chrome reads best with a few large light and dark bands rather than busy reflections. Put wear where something causes it (streaks under a sill, rust under a bolt).
- **Bake last.** Any later change to the shape or the texture layout means baking again. First check the exported mesh at the real texture size for collapsed or overlapping areas. Afterwards, compare the full view with the bake on and off.
- **Characters:** start from front, side and back views with arms away from the body and empty hands. Clean and simplify the mesh before adding bones, then measure foot sliding and the jump between the last and first frame of each loop.
- **Blender:** explore through a live connection, then move the result into scripts that rebuild it from nothing. The live connection runs any code it is sent, so work on a copy. After a timeout, look at the scene before sending the step again. Run scripts with `--python-exit-code 1`, since Blender can otherwise report success after a script error.
- **Check the exported file, not the source.** Import it fresh, render the same views and compare them with the source. Measure contact on it, and move every moving part through its full range and back. Motion driven by curves or constraints can be lost on export, so check between keyframes too.
- A generated concept picture is a target, never proof that the model exists.

## 5. Show, pick, then produce

- **Calibrate before an unattended batch** (more than about ten pieces, overnight runs, or a worker fan-out): rate five varied pieces with the user, record an independent reviewer's calls on the same pieces before it sees the user's verdicts, and start only when at least four of five match. If they do not, give the reviewer the disagreements as examples and recalibrate on a fresh five. Without an independent reviewer, label the check as self-review and leave the batch pending. Deliver the batch as a shortlist awaiting the user's pick, with an indexed contact sheet of every candidate and verdict.
- Visual review runs in a worker that returns verdicts and contact sheets ([keep the orchestrator thin](delegation.md#keep-the-orchestrator-thin)).
- **Static UI asset slots:** when placing static visual assets into an interface, trace each required slot from a nonempty asset file through its code call site to its rendered visible bounds; keep dynamic or user-supplied imagery dynamic rather than freezing it as static files.
- Produce and upload only items the user named. Ask before the first upload, send drafts to the named target, then show the platform's own mockups for the final review.
