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

The repo stays **private**.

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
- Rubber bands are #33. Electric kits (night bus, cable car) use a 2xAA box with a screwed lid and
  switch. No coin cells. The bus uses LEDs prewired for 3 V.
- The dump truck uses needle-less syringes only.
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
- `tools/ptfe-cutting-jig/` is the staff tool for cutting the PTFE tube. It uses an ordinary utility
  knife blade, so it never goes to the kids.

## Before you call a kit done

- Check for collisions at rest and through each joint's full travel. The dragster's rubber band
  overlapping its hook is expected, because the model can't bend the band.
- Reopen every export. The STEP should hold every part, the DXF and SVG should be full size, each
  STL should sit flat on the bed, and the 3MF should fit the plate.
- Look at every PDF page, and check that part names, counts and pictures match the model.
- Keep the BOM, the README and this file in step with the model.

## Status and open questions

- **Nothing has been built.** Never describe a kit as safe, tested or proven. Strength, floating,
  tipping, friction, and every snap, grip and slot fit are untested.
- First physical test to make: one printed wheel on a real rod, a rod turning in a
  cut piece of tube, and one TPU cap on real plywood.
- Most prices are rough estimates. The cable car is closest to the $10 limit, at about $6 to $7.
- The cable car's motor holder is sized from typical dimensions. Measure the motor that is bought.
- The tank's treads are meant to run around the wheels, but the model shows them fixed.
- The dump truck's syringe tubing isn't modeled.
- Someone qualified should check the kits before children use them. They contain small parts, so
  they are not for children under 3.
- Each kit's files are added to the repo as they are finished. A missing folder means that kit's
  files aren't done.
