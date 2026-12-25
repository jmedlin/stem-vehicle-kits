# Making one kit's files

1. `node new_kit.mjs ASSEMBLY kits/NN-name.json` starts the data file with every part and its count, read from the model (assemblies: sail_car locomotive helicopter night_bus dump_truck tank paddle_boat moon_rover cable_car).
2. `node info.mjs ASSEMBLY` lists each body's name, center and size in inches (x right, y back, z up; the front is -y).
3. Fill in the data. Copy `kits/01-dragster.json`: it uses every feature.
4. `node make_kit.mjs kits/NN-name.json OUTDIR` makes everything. Add `files-only` or `--pdf-only` for half of it.
5. Fix every line that starts with CHECK. Then run `../look.sh OUTDIR` and look at every page (`PG=pg-tank ../look.sh OUTDIR` gives each kit its own picture folder).

Runs are safe side by side: each works in its own temporary folder, and writes only to its OUTDIR. Use one OUTDIR and one data file per kit. Always end the command with `</dev/null`.

## Data
- `assembly, title, tagline, color, pale` (accent color and its light tint), `hero.view`, `hero.hide`, `hero.extras`
- `parts[]`: `name` (what kids call it, 1 or 2 short words, also the STL's name), `count` (checked against the model), `bodies` (one body name, or a tube object), `view`, `size` (0.5 to 1). Same part = one entry.
- `unshown[]`: bodies drawn some other way in the parts list, like a rubber band
  - List a bought part's extra bodies after its first one, as in `["motor", "motor_shaft"]`: they're drawn with it and get no row of their own
- Long lists fit by themselves, with no wrapper script: over 16 parts, page 2 uses five columns and shorter pictures, and a parts list over 20 rows gets tighter rows. If a CHECK line still says a page is too full, shorten the `spec` texts
- `tools[]`: `name`, `icon` (screwdriver, cross, glasses, marker, scissors)
- `steps[]`: `need` [[part name, how many]] (0 hides the number), `view`, `say` (up to 3), `check`, `note` (gray line under the picture), `adult` (only when a 3rd grader really can't), `times`
  - `add[]`: `body` (name or list), `from` [x, y, z] inches it is pulled out by (leave out to show it in place, in full color), `at` where the arrow ends, `start`/`end` 0 to 1 along the way, `arrow: false`, `color`
  - earlier parts are drawn faded by themselves. `hide[]` drops some, `with: []` draws none, `also[]` counts a body as added without drawing it
  - `focus[]` zooms in on these bodies, `pad` is the margin (0.06), `extras[]` tubes {points, d, color, closed, fade} for bands, cord and wires
  - `labels[]` {text, at, move [px, px]}, `turns[]` {at, r, back} for a turning arrow, `arrows[]` {from, to, color}
- `view`: right, left, front, top, back, or {toward: from the model to your eye, up, zoom}. Upside down: `up: [0,0,-1]` and a negative z in `toward`
- `go` {title, picture (as a step), say, safe}, `why` {title, say}, `test` {head, rows, ask}, `fix` [[problem, answer]]
- `buy[]` {name (as in parts), spec, price, way, count (replaces the counted number), file}. Names not in parts become extra rows. `cost`
- `grownups` {ready, watch}, `instructor` {facts, idea, goals, words, standards, lesson, ask, levels, fair, labels, picture, experiments, extraNote, extra, record, help, before}
- `*stars*` make bold text

## Wording for kids
- One action in a sentence, 13 words at most, no word of 11 letters or more. Say it like you would to an 8-year-old.
- One idea in a step. Every step ends with something a child can see or feel to check it, when there is one.
- Use the part names from page 2, always the same. No units, no "axle", "assembly" or "orientation".
- Put screws in with "until it is snug". Say which end is the front the first time it matters.
- Loading AA batteries is a normal kid step: big + and - labels, and the lid's screw. No grown-up mark.
- Testing the boat is a normal kid step, in a shallow tub or bin on the floor or a table. No grown-up mark.
- Don't call anything safe. Say what to keep away from what.
- The tank is a cartoon toy with a solid peg. It shoots nothing, so don't write that it does.
- In the instructor guide, `experiments` use parts in the kit. `instructor.swaps` use the printed or laser-cut swap parts. Anything else that needs another part goes in `extra`, never in the design.

## Swap parts

Optional extras, made only by printing or laser cutting: no new bought parts or hardware. They stay out of the kit's counts, steps and plates.

- All their words and picture settings are in `swapdata.py`. Change them there and run `python3 swapdata.py`, which writes `swaps`, `swapCard`, `swapByColor` and `instructor.swaps, swapNote, swapCare` into `kits/*.json`, and takes the ideas it lists in `gone` out of `instructor.extra`.
- `node make_kit.mjs kits/NN.json OUTDIR --swaps-only` makes `OUTDIR/swap-parts/` (`stl/`, `print/`, `laser/` and `swap-card.pdf`) and the instructor guide, and leaves the kit's other files alone. A full run makes these too.
- In the model, `swap_<assembly>.asm` holds a kit's swap parts, laid out loose in front of its sign. Body names there are the ones in `swaps[].parts` as `[label, body, count]`.
- `fitted/NAME.asm.txt` is the whole kit with one swap in place. It's used for the card's pictures and to check fit and movement, and isn't in the model. `swaps[].fitted` names it. When a kit changes, change its fitted files too, then build each one with the model's parts and check it through full travel.
- `swaps[]` {name, fitted, parts, partView, hide, picture (as in a step), say (4 at most)}, `swapCard` {title, lead, head, rows, ask, safe}. The card is one page, with one or two swaps.
- `instructor.swaps` rows are swap, how to fit it, what to measure, what we expect and why. Nobody has tested them, so write "should".
- `swapByColor` puts each color on its own plate. The bus caps need it: white and black TPU.
