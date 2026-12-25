# STEM vehicle kits: guide for agents

Ten transportation kits that 1st to 5th graders assemble at a makerspace. This file records what
the owner asked for, the design decisions that followed, and where the work stands. Update it when
any of those change.

## Requirements from the owner

Do not relax these without asking.

- Bought parts cost under $10 per kit. Printed and laser-cut parts don't count toward that.
- Kids assemble the kits with basic hand tools.
- **No glue anywhere.** It makes assembly take too long. Use slots, snap caps, press fits and screws.
- **One screw size across every kit.** Share as much other bought hardware as possible.
- Wooden parts are laser cut from 1/8 in plywood, and must fit on **12 x 12 in sheets**.
- Printed parts can be rigid (PLA) or flexible (95A TPU).
- **Every printed part must print without slicer supports.** If a part absolutely can't, model
  break-away supports into the part itself.
- Always show wooden parts in natural wood color. Bright colors go on printed and bought parts only.
- Electronics must be safe and easy for kids.
- Use the PTFE tube the owner already has (3 mm inside, 4 mm outside) as wheel bushings, with a jig
  that makes it easy to cut to length.
- Axle material was left to the designer: readily available and inexpensive.
- One of the ten kits is a toy army tank.

### Kids' instructions

- Written with diagrams, in language a 3rd grader can follow alone.
- Kids install the batteries themselves, and test the paddle boat in water themselves. Neither step
  gets an "ask a grown-up" mark. Keep that mark for a step a 3rd grader really can't do, and tell
  the owner which steps have it and why.

### Deliverables for every kit

One folder per kit, directly under the repo root:

| Path | Contents |
|---|---|
| `instructions.pdf` | Kids' step-by-step guide, including the BOM |
| `instructor-guide.pdf` | Learning goals for that kit, and what kids can vary or swap to experiment |
| `assembly.step` | Full assembly |
| `laser/` | DXF and SVG, full size, laid out on 12 x 12 in sheets |
| `stl/` | One STL per different part, already oriented to print, quantity in the file name |
| `print/` | 3MF with all the parts on the plate, for a Bambu Lab P1/X1 (256 x 256 mm) |
| `swap-parts/` | Optional swap parts for experiments, and `swap-card.pdf`, a one-page card for kids |

The owner first asked for a private repo, then on December 24, 2026 asked for it to be **public**. Keep personal
details, local file paths and private links' contents out of every file and commit.

## Kits

| Folder | Kit | Main idea |
|---|---|---|
| `01-rubber-band-dragster` | Rubber-band dragster | Stored energy |
| `02-sail-car` | Sail car | Wind force |
| `03-side-rod-locomotive` | Side-rod locomotive | Linkages |
| `04-gear-helicopter` | Gear helicopter, wheels spin the rotor | Gears |
| `05-night-bus` | Light-up night bus | Simple circuits |
| `06-syringe-dump-truck` | Syringe dump truck | Hydraulics |
| `07-toy-tank` | Toy tank | Treads and traction |
| `08-paddle-boat` | Paddle boat | Floating, paddle power |
| `09-moon-rover` | Moon rover | Suspension |
| `10-cable-car` | Motorized cable car | Motors and pulleys |

## Design decisions

These were made while designing, to meet the requirements above. They can change if there's a reason.

- The one screw is an **M3 x 12 mm button head, 2 mm hex**, threading straight into printed plastic. There are no
  nuts. Don't substitute a longer screw: it would poke through the closed ends that cover the tips.
- No screw tip may stick out of a part.
- Rolling axles are **3 x 100 mm stainless rod**, bought ready cut so staff have nothing to saw or
  file. They turn with the wheels inside 25 mm lengths of PTFE tube, held in 4.3 mm holes. Every kit
  uses that one tube length. Printed wheel hubs or caps cover the rod ends.
- The M3 screw was ruled out as an axle: too little of it is left past the plywood, and its threads
  would wear the tube.
- The paddle boat, moon rover and cable car have no PTFE bushings, because none of them has an axle
  that suits one.
- Soft TPU caps lock decks and roofs on.
- Rubber bands are size 19: one on the dragster, two on the boat. A #33 spun the dragster's wheels in our
  sums. Electric kits (night bus, cable car) use a 2xAA box with a screwed lid and
  switch, plus the same 5-hole lever wire clips (WAGO 222-415 type, listed for 28 to 12 AWG). The box
  slides out so kids can change the batteries without taking the kit apart. No coin cells. The bus
  uses LEDs prewired for 3 V.
- Staff wire the battery box in both electric kits before class: black in the middle hole of one clip, and
  red through a resettable fuse (0.5 A hold) into the middle hole of the other. That keeps kids from
  putting both battery wires in one clip, and limits the current if red and black touch.
- The cable car's towers are clamped to one table and its cord never runs past it. Staff put the cord up.
  The TPU hook at one end is meant to open if someone runs into the cord. Keep both.
- The helicopter's gears stay behind a guard, and its blades are joined by a ring. The sail car's mast has
  a big soft top held by a screw. Don't undo these: they came out of a safety check.
- Plywood panels mark each hole for a metal stick with a small dot. Screw holes have none.
- The dump truck uses needle-less syringes only, and 3 x 5 mm silicone hose. A 4 mm hose slid off in our sums.
- Swap parts are printed or laser cut only and add no bought hardware. Keep them out of the basic
  kit's counts, kids' steps and plates.
- PLA and TPU go on separate 3MF plates, since they need different filament and settings.
- Laser layouts leave a 1/4 in margin at the sheet edge.
- The toy tank stays a chunky cartoon toy: a whole vehicle, with a plain turret and a short solid
  peg for a barrel. It has no bore, launches nothing, and copies no detail from a real tank.

## Where the design lives

The CAD model is the source of truth. Don't hand-edit exported STEP, STL, DXF, SVG or 3MF files:
change the model and export again.

- All ten kits are in one Claude "3D Builds" artifact, "Ten STEM vehicle kits":
  <https://claude.ai/artifact/5wbZQdgWAG8XeQrvKPUmXN>. It is private to the owner's account. Read
  the artifact first: it comes with its own instructions for editing, checking and exporting.
- Each kit is one assembly there, such as `dragster.asm` or `night_bus.asm`. `main.asm` places all
  ten side by side.
- `source/model/` is a copy of the model's text files, as of the last export. The artifact is the
  live version: if the two differ, trust the artifact and refresh this copy.
- `source/guide-generator/` makes a kit's whole folder from the model plus one data file per kit in
  `kits/`. Read its `FORMAT.md` first: it has the commands, the data format and the wording rules.
  It needs Node 22+, Chrome, and the 3D Builds command from the artifact, whose path goes in the
  `CAD` environment variable. The artifact's instructions say how to set that command up.
- Every size that the fit test sets is in `source/model/sizes.py`, plywood thickness included. After a
  change, run `python3 gen.py .` in `source/model/`, then in `source/guide-generator/` run
  `node make_kit.mjs kits/NN-name.json OUTDIR` for each kit and `node make_jig.mjs OUTDIR`. Save the new
  part files to the artifact too. `gen.py` doesn't write the dragster's Build it steps or the display scene.
- To remake one kit's swap parts, run `python3 swapdata.py` there, then
  `node make_kit.mjs kits/NN-name.json OUTDIR --swaps-only`, which leaves the basic kit's files alone.
  `fitted/` holds each kit with a swap in place. If a kit changes, update those and check them again.
- `images/` holds the README's pictures. After a kit's look changes, redraw them from `source/renders/`:
  `node meshes.mjs MESHDIR`, then for each kit, and for `all`,
  `Blender --background --factory-startup --python render.py -- MESHDIR OUTDIR KIT 200 1400` (2400 for `all`).
- `tools/fit-test/` is one PLA plate, one TPU plate and one plywood piece that settle the unknown fits.
  Its sizes are at the top of `source/pieces.py` in that folder.
- `tools/ptfe-cutting-jig/` is the staff tool for cutting the PTFE tube. It uses an ordinary utility
  knife blade, so it never goes to the kids.

## Before you call a kit done

- Check for collisions at rest and through each joint's full travel. The dragster's rubber band
  overlapping its hook is expected, because the model can't bend the band.
- Reopen every export. The STEP should hold every part, the DXF and SVG should be full size, each
  STL should sit flat on the bed, and the 3MF should fit the plate.
- Slice every 3MF with supports off, and look for warnings, support moves and long overhangs. On
  December 24, 2026 all 36 plates passed OrcaSlicer's strict check for a P1S with a 0.4 mm nozzle. The longest
  overhang was 2.7 mm and the longest bridge 4.8 mm. The dragster, sail car, helicopter and cable car plates were
  remade after that and sliced again with no support moves, but their overhangs weren't measured again. No part has break-away supports.
- Look at every PDF page, and check that part names, counts and pictures match the model.
- Keep the BOM, the README and this file in step with the model.

## Status and open questions

- **Nothing has been built.** Never describe a kit as safe, tested or proven. Strength, floating,
  tipping, friction, and every snap, grip and slot fit are untested.
- First physical test to make: the pieces in `tools/fit-test/`.
- These need a real part to settle:
  - Sail car: whether 65 lb card is stiff enough.
  - Night bus and cable car: whether the clips hold 26 and 28 AWG wire, and the real battery box size
    (drawn as 67.9 x 32.8 x 18.25 mm).
  - Dump truck: the syringe's closed length (drawn for 2.71 in), its tip, and the hose's grip.
  - Tank: tread stretch. It is drawn 0.3% short.
  - Paddle boat: how well the frames hold a noodle (drawn for 2.25 to 2.6 in across).
  - Cable car: the motor's shaft (drawn as 5.4 mm, 3.7 mm across the flats) and its peg.
  - Cable car: the orange hook must hold 1.2 kg and open before 2.2 kg. The estimate is only good to about 40%,
    so staff hang-test every one.
  - Night bus and cable car: whether the fuse trips as its data sheet says, about 4 seconds in a short.
- Strength target: 2x, by hand sums. Four weak parts were changed on December 24, 2026: the dragster's rear rod
  (2.4x under a 50 N lean), the sail mast (3.3x at 5 N), the helicopter's tail (2.1x at 10 N) and the cable car's
  hanger (4.2x under 20 N sideways). Still under it: the dragster's rear rod with 25 N on each side (1.85x).
- The dragster's back wheels sit 4.4 mm from its sides, which keeps the rod short. Keep that gap under 5 mm, so a
  fingertip shouldn't fit.
- By our sums the rover climbs 3/8 in pushed low and 1/4 in pushed at the deck. The helicopter's swap gears slip
  unless a hand presses down over the back wheels.
- Nothing stops a child overwinding the dragster. The guide says 5 turns at most, and safety glasses.
  At 6 turns, by our sums, the band could bend the rod.
- One step says "Ask a grown-up": the cable car's clamps and cord. It is a neck and trip hazard.
- Costs come from web search results on December 24, 2026, before shipping. The cable car ($9.90) and
  night bus ($9.00) are closest to the $10 limit.
- The laser files have no kerf allowance.
- Swap parts were added at the owner's request, one or two per kit. The instructor guides also list
  ideas that need other parts. The owner hasn't chosen those, so don't add them unasked.
- Swap fits are untested, and repeated swapping may loosen them. The helicopter's swap gears turn the
  blades twice as fast. The rover's swaps passed the exact collision check only at rest and, for the
  tall tires, at the arms' extreme positions. The full-travel run timed out.
- The model shows the tank's treads fixed, though the real ones are meant to run around the wheels.
- Someone qualified should check the kits before children use them. They contain small parts, so
  they are not for children under 3.
- All ten kits' files are in the repo. Commit straight to `main`: the owner asked for that.
