# STEM vehicle kits

Ten transportation kits for 1st to 5th graders to put together with a screwdriver and no glue.
Wooden parts are laser cut from 1/8 in plywood on 12 x 12 in sheets. Printed parts are PLA or 95A TPU.

**These are untested designs.** Nothing here has been built yet. Make one of each kit, and have
someone qualified check it, before children use it. The kits contain small parts and are not for
children under 3.

## Kits

| Folder | Kit | Main idea | Bought parts |
|---|---|---|---|
| [`01-rubber-band-dragster`](01-rubber-band-dragster) | Rubber-band dragster | Stored energy | about $2.10 |
| [`02-sail-car`](02-sail-car) | Sail car | Wind force | about $2.90 |
| [`03-side-rod-locomotive`](03-side-rod-locomotive) | Side-rod locomotive | Linkages | about $3.20 |
| [`04-gear-helicopter`](04-gear-helicopter) | Gear helicopter | Gears | about $2.40 |
| [`05-night-bus`](05-night-bus) | Light-up night bus | Simple circuits | about $8.30 |
| [`06-syringe-dump-truck`](06-syringe-dump-truck) | Syringe dump truck | Hydraulics | about $3.60 |
| [`07-toy-tank`](07-toy-tank) | Toy tank | Treads and traction | about $2.80 |
| [`08-paddle-boat`](08-paddle-boat) | Paddle boat | Floating and paddle power | about $2.00 |
| [`09-moon-rover`](09-moon-rover) | Moon rover | Suspension | about $1.60 |
| [`10-cable-car`](10-cable-car) | Cable car | Motors and pulleys | about $8.90 |

Costs are per kit, from web search results on December 24, 2026, before shipping. They leave out the
PTFE tube. Check prices before you order.

## In each folder

| File | What it is |
|---|---|
| `instructions.pdf` | Step-by-step guide for kids, with the parts list |
| `instructor-guide.pdf` | Learning goals and things to change and test |
| `assembly.step` | The whole kit as a CAD assembly |
| `laser/` | DXF and SVG files for laser cutting |
| `stl/` | Printed parts, already turned the right way up to print |
| `print/` | 3MF plates for a Bambu Lab P1 or X1 series printer |
| `swap-parts/` | Optional extra parts for experiments, with a one-page card for kids |

## Swap parts

Optional extras for experiments. They are printed or laser cut, so they add nothing to buy. The basic
kits don't need them.

| Kit | Swaps | What kids compare |
|---|---|---|
| Rubber-band dragster | Small back wheels, smooth tires | Distance after 4 turns |
| Sail car | Small sail, sail with holes | Distance at one fan speed |
| Side-rod locomotive | Six wheels with a shorter crank | How far the bar rises and falls |
| Gear helicopter | 24- and 12-tooth gears | Blade turns for each wheel turn |
| Light-up night bus | Glow caps, beam caps | Width of the light on a wall |
| Syringe dump truck | Slick mat, grip mat | How far the bed tips before a block slides |
| Toy tank | Smooth treads | Rolling on floor, towel and pencils |
| Paddle boat | Small blades, blades with holes | Distance after 5 turns |
| Moon rover | Lock plug, tall tires | How many books it climbs |
| Cable car | Small pulleys, hard pulleys | Time to cross, and slipping |

For the night bus, print plate 1 (glow caps) in white or clear TPU and plate 2 (beam caps) in black or
dark TPU.

## Shared hardware

- **Screws:** every screw in every kit is an M3 x 12 mm button head that takes a 2 mm hex driver.
  A longer screw would poke through the printed parts.
- **Axles:** 3 x 100 mm stainless rod, sold ready cut.
- **Bushings:** PTFE tube, 3 mm inside and 4 mm outside, cut to 25 mm. Staff cut it with the jig in
  `tools/ptfe-cutting-jig/`, which uses a utility knife blade. It is not a kit part.

| Kit | Rods | Tubes | Screws | Other bought parts |
|---|---|---|---|---|
| Rubber-band dragster | 2 | 5 | 8 | 1 #33 rubber band, 1 peg doll |
| Sail car | 2 | 5 | 12 | two 12 in lengths of 3/16 in dowel, 1 sheet of 65 lb card, 1 peg doll |
| Side-rod locomotive | 3 | 9 | 15 | 1 peg doll |
| Gear helicopter | 3 | 7 | 10 | none |
| Light-up night bus | 2 | 6 | 9 | 2xAA box, 2 AA batteries, 4 LEDs prewired for 3 V, 2 wire clips, 2 peg dolls |
| Syringe dump truck | 2 | 6 | 13 | 2 needle-less 5 mL syringes, 12 in of 4 x 6 mm silicone hose |
| Toy tank | 4 | 12 | 5 | 1 peg doll |
| Paddle boat | 0 | 0 | 3 | 1 #33 rubber band, two 7 in pieces of pool noodle, 1 peg doll |
| Moon rover | 0 | 0 | 17 | none |
| Cable car | 0 | 0 | 9 | TT gear motor with wires, 2xAA box, 2 AA batteries, 2 wire clips, 10 ft of cord |
| **One of each** | **18** | **50** | **101** | |

The cutting jig takes 4 more screws.

The model and the scripts that make the guides are in `source/`.

Working on this repo with an AI agent? Its requirements and constraints are in `CLAUDE.md`.
