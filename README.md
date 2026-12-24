# STEM vehicle kits

Ten transportation kits for 1st to 5th graders to put together with a screwdriver and no glue.
Wooden parts are laser cut from 1/8 in plywood on 12 x 12 in sheets. Printed parts are PLA or 95A TPU.

**These are untested designs.** Nothing here has been built yet. Make one of each kit, and have
someone qualified check it, before children use it. The kits contain small parts and are not for
children under 3.

## Kits

| Folder | Kit | Main idea |
|---|---|---|
| `01-rubber-band-dragster` | Rubber-band dragster | Stored energy |
| `02-sail-car` | Sail car | Wind force |
| `03-side-rod-locomotive` | Side-rod locomotive | Linkages |
| `04-gear-helicopter` | Gear helicopter | Gears |
| `05-night-bus` | Light-up night bus | Simple circuits |
| `06-syringe-dump-truck` | Syringe dump truck | Hydraulics |
| `07-toy-tank` | Toy tank | Treads and traction |
| `08-paddle-boat` | Paddle boat | Floating and paddle power |
| `09-moon-rover` | Moon rover | Suspension |
| `10-cable-car` | Cable car | Motors and pulleys |

A folder appears once that kit's files are ready.

## In each folder

| File | What it is |
|---|---|
| `instructions.pdf` | Step-by-step guide for kids, with the parts list |
| `instructor-guide.pdf` | Learning goals and things to change and test |
| `assembly.step` | The whole kit as a CAD assembly |
| `laser/` | DXF and SVG files for laser cutting |
| `stl/` | Printed parts, already turned the right way up to print |
| `print/` | 3MF plates for a Bambu Lab P1 or X1 series printer |

## Shared hardware

- **Screws:** every screw in every kit is an M3 x 12 mm button head that takes a 2 mm hex driver.
  A longer screw would poke through the printed parts.
- **Axles:** 3 x 100 mm stainless rod, sold ready cut.
- **Bushings:** PTFE tube, 3 mm inside and 4 mm outside, cut to 25 mm. Staff cut it with the jig in
  `tools/ptfe-cutting-jig/`, which uses a utility knife blade. It is not a kit part.

The model and the scripts that make the guides are in `source/`.

Working on this repo with an AI agent? Its requirements and constraints are in `CLAUDE.md`.
