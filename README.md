# Vibe 8" (Make no mistakes)

A 3D-printable body for a 203 mm, 1600 mm focal length (f/7.9) Newtonian telescope: three aluminum rods, printed rings, and a focuser driven by hand or by a motor.

![Telescope](images/telescope.png)

Work in progress: this version has not been printed or assembled yet.

Interactive model and assembly guide: <https://s.falci.me/telescope> (private to the owner, in Portuguese).

This repository has every printed part of the tube, so no other project is needed. It doesn't include a mount: the author's motorized base is a separate project. The tube rests on its two altitude wheels (200 mm in diameter, 15 mm thick), so it needs a base that supports them.

## Folders

| Folder | Contents |
|---|---|
| `tests/` | three disposable plates to calibrate the printer and try the fits; **start here** |
| `parts/` | an STL of every part, in mm and already in printing position |
| `model/` | editable source (Partdown, the interactive model's format), including the assembly steps in `build_it.tab.txt` |
| `images/` | pictures used in this guide |

## Before printing the real parts

- [ ] Test batch 1 fits, and was repeated with the final filament
- [ ] Test batches 2 and 3 checked
- [ ] Primary's focal length measured (it sets the tube length)
- [ ] Primary's diameter and thickness measured (design: 203 mm and 22 mm)
- [ ] New secondary bought and measured (design: 50 mm minor axis, 12 mm thick)
- [ ] Red-dot foot measured
- [ ] Focuser body printed and its holes checked with the batch 3 template

## Tests

![Test batches](images/test-batches.png)

1. `test-batch-1.stl`: square (100 mm arms, 141.4 mm across the diagonal), 20 mm rod stub, clamp and knob. Go on only if they fit.
2. `test-batch-2.stl`: one fit for each type of screw, nut and clip.
3. `test-batch-3.stl`: focuser and mirror templates. It takes up almost the whole 220 mm bed; turn the skirt off.

## Parts

Black PLA, 4 walls, no supports. `_xN` in a file name is the quantity; without it, print one.

| File | Qty | Infill |
|---|---|---|
| `body/bottom-ring_x3` | 3 | 25% |
| `body/middle-ring-front`, `-right`, `-left` | 1 each | 25% |
| `body/M5-knob_x18` | 18 | 40% |
| `head/head-focuser-segment` | 1 | 25% |
| `head/rod-cap_x3` | 3 | 25% |
| `panels/` | choose 2 | 25% |
| `mirrors/mirror-cell` | 1 | 15% |
| `mirrors/spider` | 1 | 15% |
| `mirrors/secondary-retaining-ring` | 1 | 100% |
| `accessories/red-dot-mount` | 1 | 30% |
| `accessories/cable-clip_x4` | 4 | 40% |
| `mirrors/secondary-holder` | 1 | 20% |
| `altitude/altitude-wheel_x2` | 2 | 25% |
| `focuser/` | see below | 30% |

The black PLA adds up to very roughly 2 kg. Have three 1 kg spools available and check your slicer's total.

### Focuser

Print the common parts, plus **one** of the two sets. Use 0.2 mm layers or finer, because of the threads.

| Set | Files in `focuser/`, one of each |
|---|---|
| Common | `focuser-body`, `focuser-grub-screw-panel`, `focuser-tube`, `focuser-grub`, `focuser-collet`, `focuser-collet-nut`, `eyepiece-adapter-1.25in` |
| **Manual** | `focuser-manual-top`, `focuser-manual-ring` |
| **Motorized** | `focuser-motor-top`, `focuser-toothed-ring`, `focuser-idler-gear-31t`, `focuser-motor-gear-20t` |

- The two tops have the same screw holes and ring cavity, so you can start by hand and add the motor later. The toothed ring also fits the manual top.
- Print the grub screw panel standing up, as supplied, with 6 to 8 walls.
- The collet holds 2 in eyepieces. The adapter goes in the collet for 1.25 in ones.
- **The nut pockets are 9.7 mm wide, for #10-24 nuts.** M5 nuts are only 8 mm across and spin in them.

To assemble it:

1. Snap the ring into the top. It is a tight fit, but must turn freely afterwards.
2. Slide the grub and the tube into the body.
3. Thread the tube into the ring until the top and body meet, then join them with two screws and nuts.
4. Attach the grub screw panel with two screws. Its two thumb screws press on the grub.
5. Put the collet in the tube and thread the collet nut over it.
6. For the motorized set, press the bearing into the idler gear and onto its post, fix the motor and press on the small gear.

### Altitude wheels and secondary holder

Print the wheel twice. The secondary holder already has the safety cord hole and the pilot holes for the retaining ring. It is sized for the 50 mm mirror described above, 12 mm thick.

### Head panels

![Panels](images/panels.png)

All ten have the same fit. Use two at a time: one at the front, the other on the red-dot side. For the Moon, Saturn and Jupiter, use 0.12 to 0.16 mm layers. Don't lift the telescope by the panels; use the middle ring's handles.

## Hardware

| Item | Qty | Where |
|---|---|---|
| 20 x 1 mm aluminum tube, 1587 mm (2 m stock) | 3 | rods; cut only after measuring the focal length |
| 18 mm wooden dowel, 1 m | 1 | nine cores inside the tubes |
| M5 x 50 hex head | 14 | clamps |
| M5 x 40 hex head | 4 | front segment of the middle ring |
| M5 x 35 wing screw, M5 wide washer and 1.2 x 10 x 20 mm spring | 3 each | primary alignment |
| M5 x 12 socket head | 4 | focuser to the head |
| Plain M5 nut | 25 | 18 knobs, 3 on the primary, 4 on the focuser |
| M4 x 25 socket head | 8 | altitude wheels |
| M4 x 30 hex head and M4 washer | 1 each | secondary center |
| M4 x 20 hex head | 3 | secondary alignment |
| M4 x 16 knurled screw | 1 | red-dot lock |
| M4 nylon lock nut | 9 | 8 on the wheels, 1 on the secondary |
| Plain M4 nut | 4 | 3 on the secondary, 1 on the red dot |
| M3 x 10 countersunk | 3 | secondary retaining ring |
| #10-24 x 1/2 in machine screw | 4 | focuser: 2 join the halves, 2 hold the panel |
| #10-24 x 1/2 in thumb screw | 3 | focuser: 2 on the panel, 1 on the 1.25 in adapter |
| #10-24 hex nut | 6, plus spares | focuser: halves and panel |
| NEMA 17 motor with 5 mm shaft | 1 | motorized focuser only |
| M3 x 8 screw | 4 | motorized focuser only; about 4 mm may enter the motor |
| 6000-2RS bearing, 10 x 26 x 8 mm | 1 | motorized focuser only |
| M20 nut, zinc-plated steel | 5, up to 12 | counterweight |
| 10 x 3 mm neodymium magnet | 12 | counterweight |
| Rubber foot for 20 mm tube | 3 | feet |

You also need a 203 mm f/7.9 primary mirror, a 50 mm (minor axis) flat elliptical secondary, a red-dot finder and an eyepiece.

The #10-24 list follows the original Leavitt guide and hasn't been checked in an assembly of this version.

Glues, cables and other supplies are listed in `model/build_it.tab.txt`.

## Safety

- Black PLA softens in the sun and inside a car.
- Never point the telescope or the mirror at the Sun.
- Strength checks are computer estimates, not tests of printed parts.

## Credits

Inspired by the [8" Newtonian Telescope "Leavitt"](https://printables.com/model/299531-8-newtonian-telescope-leavitt) by **Novel Tinker**. Its files are copied here so that this project is complete on its own.

| Files | Author and license | Changes |
|---|---|---|
| `focuser-body`, `focuser-tube`, `focuser-grub`, `focuser-collet`, `focuser-collet-nut`, `eyepiece-adapter-1.25in`, `focuser-manual-top`, `focuser-manual-ring`, `altitude-wheel_x2` | Novel Tinker, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | renamed only |
| `focuser-grub-screw-panel` | Novel Tinker, CC BY 4.0 | engraving added |
| `focuser-motor-top`, `focuser-toothed-ring` | Falci, 2024, based on Novel Tinker's, CC BY 4.0 | motor mount and gear teeth added |
| `secondary-holder` | after [Leavitt LITE (Metric)](https://printables.com/model/355997-8-newtonian-telescope-leavitt-lite-metric) by **Aurelian**, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); this version is under the same license | redrawn, with cord and pilot holes added |
| `focuser-idler-gear-31t`, `focuser-motor-gear-20t` | Falci, 2024 | |

The matching sources in `model/` follow the same terms. The rest of the body was designed with help from AI (Claude).
