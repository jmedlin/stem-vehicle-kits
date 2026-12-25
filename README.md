# STEM vehicle kits

![All ten kits: a dragster, sail car, train, helicopter, bus, dump truck, tank, paddle boat, moon rover and cable car](images/collection.jpg)

Ten transportation kits for 1st to 5th graders to put together with a screwdriver and no glue.
Wooden parts are laser cut from 1/8 in plywood on 12 x 12 in sheets. Printed parts are PLA or 95A TPU.

**These are untested designs.** Nothing here has been built yet. Make one of each kit, and have
someone qualified check it, before children use it. The kits contain small parts and are not for
children under 3.

## Kits

<table>
<tr>
<td width="50%" align="center">
<a href="01-rubber-band-dragster"><img src="images/01-rubber-band-dragster.jpg" alt="Rubber-band dragster" width="100%"></a><br>
<b><a href="01-rubber-band-dragster">Rubber-band dragster</a></b><br>
Stored energy · bought parts about $2.10
</td>
<td width="50%" align="center">
<a href="02-sail-car"><img src="images/02-sail-car.jpg" alt="Sail car" width="100%"></a><br>
<b><a href="02-sail-car">Sail car</a></b><br>
Wind force · bought parts about $3.10
</td>
</tr>
<tr>
<td width="50%" align="center">
<a href="03-side-rod-locomotive"><img src="images/03-side-rod-locomotive.jpg" alt="Side-rod locomotive" width="100%"></a><br>
<b><a href="03-side-rod-locomotive">Side-rod locomotive</a></b><br>
Linkages · bought parts about $3.20
</td>
<td width="50%" align="center">
<a href="04-gear-helicopter"><img src="images/04-gear-helicopter.jpg" alt="Gear helicopter" width="100%"></a><br>
<b><a href="04-gear-helicopter">Gear helicopter</a></b><br>
Gears · bought parts about $2.40
</td>
</tr>
<tr>
<td width="50%" align="center">
<a href="05-night-bus"><img src="images/05-night-bus.jpg" alt="Light-up night bus" width="100%"></a><br>
<b><a href="05-night-bus">Light-up night bus</a></b><br>
Simple circuits · bought parts about $9.00
</td>
<td width="50%" align="center">
<a href="06-syringe-dump-truck"><img src="images/06-syringe-dump-truck.jpg" alt="Syringe dump truck" width="100%"></a><br>
<b><a href="06-syringe-dump-truck">Syringe dump truck</a></b><br>
Hydraulics · bought parts about $5.10
</td>
</tr>
<tr>
<td width="50%" align="center">
<a href="07-toy-tank"><img src="images/07-toy-tank.jpg" alt="Toy tank" width="100%"></a><br>
<b><a href="07-toy-tank">Toy tank</a></b><br>
Treads and traction · bought parts about $2.80
</td>
<td width="50%" align="center">
<a href="08-paddle-boat"><img src="images/08-paddle-boat.jpg" alt="Paddle boat" width="100%"></a><br>
<b><a href="08-paddle-boat">Paddle boat</a></b><br>
Floating and paddle power · bought parts about $2.00
</td>
</tr>
<tr>
<td width="50%" align="center">
<a href="09-moon-rover"><img src="images/09-moon-rover.jpg" alt="Moon rover" width="100%"></a><br>
<b><a href="09-moon-rover">Moon rover</a></b><br>
Suspension · bought parts about $1.60
</td>
<td width="50%" align="center">
<a href="10-cable-car"><img src="images/10-cable-car.jpg" alt="Cable car" width="100%"></a><br>
<b><a href="10-cable-car">Cable car</a></b><br>
Motors and pulleys · bought parts about $9.90
</td>
</tr>
</table>

The pictures are computer renders of the designs, not photos.

Costs are per kit, from web search results on December 24, 2026, before shipping. They leave out the
PTFE tube. Check prices before you order.

## Before the first kit

1. Print and cut the pieces in [`tools/fit-test`](tools/fit-test), and fill in its one-page sheet.
2. Put your numbers in `source/model/sizes.py`, and remake the kit files. `CLAUDE.md` has the commands.
3. Build one kit yourself.

Every plate is meant to print with **supports off**. Each guide's "Before the class starts" page says
which small parts need a brim, and which way the wood grain should run.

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
| Rubber-band dragster | Small back wheels, smooth tires | Distance after the same number of turns |
| Sail car | Small sail, sail with holes | Distance at one fan speed |
| Side-rod locomotive | Six wheels with a shorter crank | How far the bar rises and falls |
| Gear helicopter | 24- and 12-tooth gears | Blade turns for each wheel turn |
| Light-up night bus | Glow caps, beam caps | Width of the light on a wall |
| Syringe dump truck | Slick mat, grip mat | How far the bed tips before a block slides |
| Toy tank | Smooth treads | Grip on a ramp, with the treads taped still |
| Paddle boat | Small blades, blades with holes | Distance after 5 turns |
| Moon rover | Lock plug, tall tires | How many thin boards it climbs |
| Cable car | Small pulleys, hard pulleys | Time to cross, and slipping |

The cable car's `swap-parts` also has a softer and a firmer let-go link. Those are for staff, to use if the
kit's orange hook fails its hang test.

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
| Rubber-band dragster | 2 | 5 | 8 | 1 size 19 rubber band, 1 peg doll |
| Sail car | 2 | 5 | 13 | one 12 in length each of 1/4 in and 3/16 in dowel, 1 sheet of 65 lb card, 1 peg doll |
| Side-rod locomotive | 3 | 9 | 15 | 1 peg doll |
| Gear helicopter | 3 | 7 | 10 | none |
| Light-up night bus | 2 | 6 | 9 | 2xAA box, 2 AA batteries, 4 LEDs prewired for 3 V, 2 five-hole wire clips, 1 two-hole wire clip, 1 resettable fuse, 2 peg dolls |
| Syringe dump truck | 2 | 6 | 13 | 2 needle-less 5 mL syringes, 12 in of 3 x 5 mm silicone hose |
| Toy tank | 4 | 12 | 5 | 1 peg doll |
| Paddle boat | 0 | 0 | 3 | 2 size 19 rubber bands, two 7 in pieces of pool noodle, 1 peg doll |
| Moon rover | 0 | 0 | 17 | none |
| Cable car | 0 | 0 | 14 | TT gear motor with wires, 2xAA box, 2 AA batteries, 2 five-hole wire clips, 1 two-hole wire clip, 1 resettable fuse, 5 ft of cord |
| **One of each** | **18** | **50** | **107** | |

The cutting jig takes 4 more screws. The cable car also needs two screw clamps for each table.

The model and the scripts that make the guides are in `source/`.

Working on this repo with an AI agent? Its requirements and constraints are in `CLAUDE.md`.
