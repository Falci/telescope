# Prompt 8" (Make no mistakes)

A 3D-printable body for a 203 mm, 1600 mm nominal focal length (f/7.9) Newtonian telescope: three aluminum rods, printed rings, and a focuser driven by hand or by a motor.

![Telescope](images/telescope.png)

**Version 0.1.0, work in progress.** The telescope has not been assembled yet. During v0, the design is fitted to the author's own mirror, hardware and mount, and changes as parts are printed and tested. v1 will be the finished telescope, as a generic project for anyone to adapt.

Interactive model and assembly guide: <https://s.falci.me/telescope>.

This repository has every printed part of the tube, so no other project is needed. It doesn't include a mount: the author's motorized base is a separate project. The tube rests on its two altitude wheels (200 mm in diameter, 15 mm thick), so it needs a base that supports them.

Designed for a printer with a 220 x 220 x 220 mm build volume (a Creality Ender-3 V3 SE), so the rings are split into three segments. The largest part is the mirror cell, 217 x 213 mm: turn off the skirt and brim for it and for the transport cover.

## About the name

`Prompt 8"` comes from the prompts that made it: the whole project was created by AI (Claude), in conversation with its owner, who set the goals and reviewed the design. That covers the 3D model, the drawings on the panels, the assembly steps and this guide. The only exceptions are the reused parts listed under [Credits](#credits). The 8" is the mirror's diameter, and "Make no mistakes" is the classic way to end a prompt.

## Folders

| Folder | Contents |
|---|---|
| `tests/` | disposable pieces to try the fits, as three plates or one by one; **start here** |
| `parts/` | an STL of every part, in mm and already in printing position |
| `model/` | editable source (Partdown, the interactive model's format), including the assembly steps in `build_it.tab.txt` and the bending estimate in `bending.tab.txt` |
| `images/` | pictures used in this guide |
| `CLAUDE.md` | the project's rules, for continuing it with Claude Code |

## Before printing the real parts

The author's checklist for v0. It goes away in v1.

- [ ] Test batch 1 fits, and was repeated with the final filament
- [ ] Test batches 2 and 3 checked (passed so far: `2-m3-pilot`, `2-secondary-ring`, `2-spider-hub`, `2-wheel-hub`, and `2-red-dot-knob` with its screw hole widened to 4.8 mm)
- [x] Primary's focal length measured: 1591 mm (it sets the tube length; measure again with a new mirror)
- [ ] Primary's diameter and thickness measured (design: 203 mm and 22 mm)
- [ ] New secondary bought and measured (design: 50 mm minor axis, 12 mm thick)
- [x] Red-dot mount ready: printed, with the insert and the knob fitted; it holds the finder even without the lock
- [ ] Focuser body printed and its holes checked with the batch 3 template

## Tests

![Test batches](images/test-batches.png)

1. `test-batch-1.stl`: clamp ear and knob. Go on only if they fit.
2. `test-batch-2.stl`: one fit for each type of screw, nut, insert and clip.
3. `test-batch-3.stl`: focuser and mirror templates. It takes up almost the whole 220 mm bed; turn the skirt off.

### One piece at a time

`tests/individual/` has the same 16 pieces as separate files, centered and in printing position, to reprint only what failed. The number at the start of the name is the batch.

| File | What it checks | Try it with |
|---|---|---|
| `1-clamp-ear` | rod seat, bolt hole and hex head pocket; print it twice and flip one to tighten a full clamp | aluminum rod, M5 hex bolt |
| `1-knob` | nut pocket | M5 nut |
| `2-rod-cap` | cap on the rod | aluminum rod |
| `2-spider-tip` | spider arm inside the cap | `2-rod-cap` |
| `2-spider-hub` | screw and nut pocket | M4 screw, plain M4 nut |
| `2-wheel-hub` | wheel screws, 25 mm apart | two M4 screws, M4 lock nuts, altitude wheel |
| `2-red-dot-clip` | clip on the rod, sight's foot, insert hole | aluminum rod, red-dot, M4 insert |
| `2-red-dot-knob` | hex head pocket and screw hole; this is the real part, so keep it if it fits | M4 x 16 hex head screw |
| `2-cable-clip` | clip on the rod | aluminum rod, 5 mm cable |
| `2-focuser-mount-nut` | nut channel | M5 x 12, M5 nut |
| `2-cell-screw` | hex head pocket in the mirror cell | M5 x 50 hex head |
| `2-counterweight-nut` | one station of the counterweight spider: hex head pocket and centering boss | M5 x 50 hex head, `1-knob`, M20 nut |
| `2-secondary-ring`, `2-m3-pilot` | countersink and screw into plastic; print both. The M3 cuts its own thread, so it should be tight, without cracking | M3 x 10 countersunk screw |
| `3-mirror-post`, `3-mirror-shoe` | one post of the mirror cell: shoe slot and insert hole | short M4 insert, M4 x 6 grub screw, 2 mm EVA |
| `3-cover-rail`, `3-cover-tab` | the transport cover's click: it should slide in and out by hand | each other |
| `3-mirror-ring` | clearance around the primary; needs a 210 mm bed | primary mirror |
| `3-focuser-template` | focuser hole pattern | focuser body |

## Parts

PLA, 4 walls unless noted, no supports. `_xN` in a file name is the quantity; without it, print one.

| File | Qty | Infill |
|---|---|---|
| `body/bottom-ring_x3` | 3 | 25% |
| `body/middle-ring-front`, `-right`, `-left` | 1 each | 25% |
| `body/M5-knob_x28` | 28, or 21 without the counterweight spider | 40% |
| `head/head-focuser-segment` | 1 | 25% |
| `head/rod-cap_x3` | 3 | 25% |
| `panels/` | choose 2 | 25% |
| `mirrors/mirror-cell` | 1 | 25%, **6 walls** |
| `mirrors/mirror-shoe_x3` | 3 | 100% |
| `mirrors/transport-cover` | 1 | 25% |
| `mirrors/spider` | 1 | 15% |
| `mirrors/secondary-retaining-ring` | 1 | 100% |
| `accessories/counterweight-spider` | 1, optional | 25% |
| `accessories/red-dot-mount` | 1, optional but recommended | 30% |
| `accessories/red-dot-knob` | 1, optional: only for the red-dot lock | 40% |
| `accessories/cable-clip_x4` | 4 | 40% |
| `accessories/shroud-ring-third_x12` | 12 for four rings, or 9 for three; optional | 40% |
| `mirrors/secondary-holder` | 1 | 20% |
| `altitude/altitude-wheel_x2` | 2 | 25% |
| `focuser/` | see below | 30% |
| `collimation/sight-tube`, `collimation/primary-target` | 1 each | 100% |

Only the parts near the light path need to be black. Rough estimates with 10% waste, choosing two solid panels; check your slicer's totals:

| Color | Parts | PLA |
|---|---|---|
| Black | rings, head, panels, spider, secondary retaining ring | 1.4 kg |
| Black | focuser and secondary holder; the toothed ring and both gears can be any color (yellow in the model) | 0.4 kg |
| Any | mirror cell, shoes and cover, knobs, rod caps, counterweight spider, clips, red-dot mount, collimation tools | 0.6 kg |
| Any | altitude wheels | 0.25 kg |

### Focuser

Print the common parts, plus **one** of the two sets. Use 0.2 mm layers or finer, because of the threads.

| Set | Files in `focuser/`, one of each |
|---|---|
| Common | `focuser-body`, `focuser-grub-screw-panel`, `focuser-tube`, `focuser-grub`, `focuser-collet`, `focuser-collet-nut`, `eyepiece-adapter-1.25in` |
| **Manual** | `focuser-manual-top`, `focuser-manual-ring` |
| **Motorized** | `focuser-motor-top`, `focuser-toothed-ring`, `focuser-idler-gear-31t`, `focuser-motor-gear-20t`, `focuser-gear-cover` |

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
7. Still for the motorized set, replace the motor's two outer screws with M3 x 10 countersunk ones, through `focuser-gear-cover`. It hides the two small gears, and its channel carries a 5 mm camera cable outside them, toward rod B. Leave about 3 cm of slack at the camera with the focuser all the way out, and keep the loop off the toothed ring, which stays open. Don't use longer screws: these enter the motor about 2.6 mm. Not printed or tested yet.

### Altitude wheels and secondary holder

Print the wheel twice. The secondary holder already has the safety cord hole and the pilot holes for the retaining ring. It is sized for the 50 mm mirror described above, 12 mm thick.

### Head panels

![Panels](images/panels.png)

All ten have the same fit. Use two at a time: one at the front, the other on the red-dot side. For the Moon, Saturn and Jupiter, use 0.12 to 0.16 mm layers. Don't lift the telescope by the panels; use the middle ring's handles.

### Balance: with or without the counterweight spider

![Counterweight spider from below](images/counterweight-spider.png)

Choose one before you cut the rods.

- **With `counterweight-spider`:** for changing accessories. It sits behind the mirror, held between the bottom ring's segments, and takes up to 14 M20 nuts on seven screws. Start with four for a 1.4 kg mirror, or two for a 1.6 kg one, filling the arms toward rods B and C first. Every extra 45 g on the focuser needs about one more.
- **Without it:** about 0.3 kg lighter, but only for one fixed setup. Slide the middle ring up to the balance point: about 30 mm for an eyepiece, red-dot and 1.6 kg mirror. A 1.4 kg mirror needs about 55 mm, and then the tube hits a 770 mm high mount, so use the spider. Cut the rods to 1568 mm, with no spare length, let them stick out 30 mm below the bottom ring instead of 82 mm, and make the three middle cores 160 mm long.

### Spare rod length for another mirror

The rods stick out 82 mm below the bottom ring: 40 mm are the feet, and 42 mm are spare. If a new mirror has a longer focus, slide only the bottom ring down by the difference (1 mm per mm, up to 1633 mm of focal length with a 22 mm thick mirror), then rebalance. A mirror that is thicker uses up the spare too. If it turns out not to be needed, saw it off.

With the counterweight spider and the mount below, the longer feet leave about 7 mm above the base plate while tilting from vertical to horizontal. Tilted past vertical the other way, the back foot would hit it by about 3 mm. Raise the mount by 15 mm or so, or trim the feet.

A higher middle ring also brings the bottom of the tube closer to the mount. With the altitude axis 770 mm above the ground and a base plate 72 mm high, about 9 mm is left without the spider and with 30 mm feet, so heavier accessories need the spider or a taller mount. These figures are estimates from the model.

### Light shroud (optional)

Two short tubes of matte black card inside the rods, from the head to the middle ring, keep stray light away from the secondary and the focuser. Four thin rings around the card, 215 mm apart, hold it. The lower half of the telescope stays open.

- **Rings:** each is three equal thirds, to fit the bed. A C snaps onto each rod from inside, the thirds lock together by sliding along the rods, and nine arrow tips point inward through the card.
- **Card:** three 50 x 66 cm sheets, one layer. Lower tube: strips of 491 x 474 and 258 x 474 mm. Upper tube: 491 x 351 and 258 x 351 mm. Rolled, it is 223 mm across.
- **Holes:** 6 mm, 12 mm from the side edge and then every 77.7 mm. Heights from the bottom edge: 34, 249 and 464 mm on the lower tube; 10 and 225 mm on the upper one.
- **Printing:** flat, in black, without supports. Try one third on a rod and a scrap of card first.
- **Balance:** it adds about 210 g above the axis. Expect two or three more M20 nuts, then balance again.
- **Limits:** card waves when damp, so keep it away from dew. Nothing may hang into the light path.

It is modeled in `model/shroud.asm.txt`, and the build guide has the steps. Not tested yet.

### Bending

On the wheels alone, the head sags an estimated 1 to 4 mm and the mirror about 1 mm as the tube tilts from upright to level. Against the zenith, the alignment moves up to about 3 mm; f/7.9 tolerates about 5 mm. So align the mirrors with the tube at about 45 degrees, which splits the error. This is a beam estimate (`model/bending.py`), without play in the clamps, and hasn't been measured.

### Collimation tools

![Collimation tools](images/collimation-tools.png)

Use both together, by day, with the Sun well away and the tube almost upright. They don't stay on the telescope.

1. Put `sight-tube` in place of the 1.25 in eyepiece and look through its small hole. The + is at the other end.
2. Rest `primary-target` on the primary, holding it by the rim. It only touches the outer 3 mm of the mirror. With the spider's three M4 screws, center the + on the rings.
3. Remove the target. With the primary's three knobs, center the secondary's dark reflection on the +.
4. Repeat until nothing changes, then check on a star at night.

The + is 0.6 mm wide, a single line with a 0.4 mm nozzle: check in the slicer that it's there. The target is 207 mm across, so turn off the skirt and brim. It is sized for a 203 mm mirror.

## Hardware

| Item | Qty | Where |
|---|---|---|
| 20 x 1 mm aluminum tube, 1620 mm (2 m stock) | 3 | rods; 1578 mm for the measured mirror, plus 42 mm spare at the feet |
| 18 mm wooden dowel, 1 m | 1, or 2 without the counterweight spider | nine cores inside the tubes |
| M5 x 50 hex head | 24, or 17 without the counterweight spider | 14 clamps, 3 primary alignment, 7 counterweight |
| M5 x 40 hex head | 4 | front segment of the middle ring |
| 1.2 x 10 x 20 mm compression spring | 3 | primary alignment |
| M4 heat-set insert, up to 4 mm long | 3 | mirror shoes |
| M4 x 6 grub screw, 2 mm hex key | 3 | mirror shoes |
| Matte black card, 50 x 66 cm | 3 sheets | optional light shroud |
| Firm 2 mm EVA foam | one A4 sheet | primary mirror, transport cover |
| Flat 20 mm webbing, up to 1 mm thick | 30 cm | transport cover handle |
| M5 x 12 socket head | 4 | focuser to the head |
| Plain M5 nut | 32, or 25 without the counterweight spider | 28 or 21 knobs, 4 on the focuser |
| M4 x 25 socket head | 8 | altitude wheels |
| M4 x 30 hex head and M4 washer | 1 each | secondary center |
| M4 x 20 hex head | 3 | secondary alignment |
| M4 x 16 hex head | 1 | optional red-dot lock, inside the small knob |
| M4 heat-set insert, about 6 mm across, up to 8 mm long | 1 | optional red-dot lock; measure yours, the hole is 5.6 mm |
| M4 nylon lock nut | 9 | 8 on the wheels, 1 on the secondary |
| Plain M4 nut | 3 | secondary |
| M3 x 10 countersunk | 3, or 5 with the motorized focuser | secondary retaining ring; gear cover |
| #10-24 x 1/2 in machine screw | 4 | focuser: 2 join the halves, 2 hold the panel |
| #10-24 x 1/2 in thumb screw | 3 | focuser: 2 on the panel, 1 on the 1.25 in adapter |
| #10-24 hex nut | 6, plus spares | focuser: halves and panel |
| NEMA 17 motor with 5 mm shaft | 1 | motorized focuser only |
| M3 x 8 screw | 4 | motorized focuser only, 2 stay after the gear cover goes on; about 4 mm may enter the motor |
| 6000-2RS bearing, 10 x 26 x 8 mm | 1 | motorized focuser only |
| M20 nut | 2 to 4 to start, up to 14 | counterweight spider only |
| Rubber foot for 20 mm tube | 3 | feet |

You also need a 203 mm f/7.9 primary mirror, a 50 mm (minor axis) flat elliptical secondary and an eyepiece. A red-dot finder is optional but recommended: the eyepiece shows only a narrow field, so aiming without one is slow. Its lock (small knob, M4 x 16 and M4 insert) is optional too: the mount can hold the finder by friction, so try it without the lock first. If you leave the finder out, balance the tube again; you may need fewer nuts.

The #10-24 list follows the original Leavitt guide and hasn't been checked in an assembly of this version.

Glues, cables and other supplies are listed in `model/build_it.tab.txt`.

### Holding the primary mirror

![Mirror in its cell](images/mirror-cell.png)

No glue touches the mirror. It rests on three EVA discs, and three EVA-lined shoes grip its side. Each shoe is pushed by an M4 grub screw.

- **Tighten it on the bench,** before the cell goes into the telescope: a quarter turn past contact on each screw, only until the mirror can't be slid or turned by hand. Any tighter distorts the stars.
- **Check again a day later,** because the EVA gives a little. Then hold the cell upside down 5 cm above a thick pillow for an hour before trusting it.
- **Transport:** fit `transport-cover` and keep the mirror at the bottom. Its three tabs slide down rails on the outside of the cell, which guide it before it gets near the glass, and click at the end. Before first use, thread a flat strap (20 mm wide, up to 1 mm thick) through the two slots, join its ends outside as a handle, and glue a 190 mm disc of 2 mm EVA over it inside. Skip that EVA if your mirror is thicker than 20 mm. To take the cover off before observing, hold the ring, pull the handle straight up, then turn the cover on edge and bring it out sideways between two rods.
- **Alignment screws:** the M5 heads face up, sunk into the cell, with the knobs below. Tightening pulls the cell down, so a screw can't push on the mirror.

Strength estimates for typical PLA prints, with a target margin of 2: the cell holds 40 N per shoe for 30 days with a margin of 2.03, and each cover tab bends far enough to click with 2.61. The cover should let go at very roughly 30 N, and the mirror weighs about 16 N, so the cover is a backup: the shoes do the holding. The mirror's actual grip depends on your EVA, so test it.

### Storage

Whenever the telescope isn't in use, even for a few minutes by day, fit the primary's cover: `mirrors/transport-cover`, the same one used for transport (see [Holding the primary mirror](#holding-the-primary-mirror)). It blocks the sunlight and keeps dust off the mirror.

- **Check that it clicked** at all three tabs. If you skipped the EVA inside, close the two strap slots with opaque tape on the outside.
- **Keep the telescope out of direct sunlight anyway,** all year round: the low winter Sun reaches farther into a room. The cover is PLA and can soften in the sun, so it doesn't replace shade.
- **No cover yet?** Keep the mirror in a closed, opaque box, not in the open tube.
- **Take the cover off only to observe,** after sunset, or to align the mirrors with the Sun well away. Put it back right after.

## Safety

- Black PLA softens in the sun and inside a car.
- Never point the telescope or the mirror at the Sun.
- **Storing or displaying it: keep the primary covered and out of direct sunlight.** The mirror focuses sunlight and can start a fire, even with nobody near the telescope. The tube is open, so the Sun can also reach the mirror from the side. See [Storage](#storage).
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

The matching sources in `model/` follow the same terms. Everything else was created by AI (Claude).
