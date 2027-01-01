# Prompt 8" telescope

3D-printable body for a 203 mm f/7.9 Newtonian telescope. Currently v0: being printed and tested, not assembled yet. `README.md` is the guide for people; this file holds the rules for changing the project.

## Layout

- `model/`: source of truth, in Partdown (`*.part.txt` parts, `*.asm.txt` assemblies, `*.tab.txt` guides, `*.test.txt` strength tests, `*.stl.txt` base64 STL imports). `main.asm.txt` is the telescope, `panels.asm.txt` the ten head panels, `collimation.asm.txt` the alignment tools, `shroud.asm.txt` the optional light shroud, `tests_1..3.asm.txt` the test plates.
- `parts/`: STLs exported from `model/`, in mm and in printing position. `_xN` is the quantity. Some focuser files, the altitude wheel and the simplified models in `model/` differ: see Credits in the README.
- `tests/`: fit-test plates, and the same pieces one by one in `individual/` (the number is the plate).
- `images/`: README pictures.

The interactive model (<https://s.falci.me/telescope>) is in English, like `model/`. A change to one must reach the other. Only the wording of some steps in its `build_it.tab.txt` differs: there they cover the parts that v0 reuses from the old telescope. Here they assume that every part is printed.

## Versions

**v0 (now, 0.1.0): the owner's telescope.** Print, test, fix, repeat. Measurements of the owner's parts, the README checklist and notes about the owner's mount belong here.

- Each round of printing and fixes that the owner accepts is a new minor version (0.2.0, 0.3.0...). Update the number in `README.md` and here, and tag the commit (`v0.2.0`) when the owner asks to commit.
- When a part is printed or a real measurement arrives, tick or update the checklist and replace the assumption in `model/`.

**v1.0.0: a generic project.** Only when the owner says that the telescope is ready. Then:

- Remove the README checklist, "work in progress" and this v0 section.
- Turn the owner's measurements into documented parameters: focal length and rod length (give the formula, not only the result), spare length at the feet, primary diameter, thickness and weight, secondary size, red-dot foot, insert sizes, mount height and base plate.
- Say which nominal sizes the supplied STLs are for, and what to change and re-export for other parts.
- Remove "the owner" and "the author's mount" from the README, the model's comments and the guides. Replace the FALCI panel as the default front panel with a neutral one; it can stay as an option.
- In the build guide, move the printed parts that v0 reuses from the old telescope out of "buy" and into "print", in `model/` and in the interactive model. In v0 they stay as they are.
  - `focus_ring`, `focus_idler`, `focus_pinion`, `focus_plate`: make `print` the first method, drop `bought`, and add them to the filament list.
  - `alt_wheel`, `focus_tube`: today these are simplified shapes marked `bought`. Import the real STLs from `parts/` and print them. Split the eyepiece from `focus_tube` (it is still bought) and add the grub, collet, collet nut and 1.25 in adapter.
  - Update the filament amounts, and remove the steps and notes about salvaging or reusing old parts ("already exists", "old holder").
- Update the strength estimates and instructions with what was learned from the real build.
- Keep the credits, licenses and safety notes.

## Design rules

- **Printer:** 220 x 220 x 220 mm. Every part must fit, with no supports.
- **One filament per part:** black PLA near the light path (rings, head, spider, secondary parts, focuser interior, light shroud rings); any color elsewhere, including the focuser's three gears (yellow in the model). No glued-on letters or art; engrave or emboss it. Color is sprayed on later.
- **Light path:** nothing inside it except the secondary and its spider. The optional card shroud runs around it, and its ring tips stay outside the mirror's radius. Screws and nuts go in from outside. The primary is held by EVA-lined shoes tightened on the bench, with no glue on it and no clips over its face. The transport cover comes off to observe. No screw may push on its back: the alignment screws have their heads up, in the cell.
- **Hardware:** no trapped nuts that can spin. Nuts must be visible and replaceable. Heat-set threaded inserts are fine.
- **Rods:** three bought 20 x 1 mm aluminum tubes, with 18 mm wooden cores where the clamps squeeze. They are also the feet. A is at the back (red-dot), B on the left (focuser cables; the camera's goes through the gear cover's channel, clear of the gears), C on the right.
- **Balance:** the counterweight spider is optional, and `main.asm.txt` shows it. The bottom ring must work without it; then the middle ring moves up to the balance point.
- **Head panels:** interchangeable. Change their fit only in `head_panel.part.txt`, so that all ten follow.
- **Fit tests:** only for screws, nuts, the mirror and the rings on the rods. No printer calibration pieces, stand-ins for bought parts, or duplicates.

## When something changes

1. Edit `model/`, then rebuild it and check for overlaps.
2. Re-export the affected STLs. Check size, orientation and that each mesh is closed.
3. If a part with a fit test changed, update the test plate **and** its file in `tests/individual/`.
4. Update the README: part table, hardware, dimensions and pictures.
5. Say what was checked and what wasn't. Strength results are estimates; give the load and the margin.
6. If the rods, the weights or the rings' positions changed, run `model/bending.py` again and pack its tables for the bending tab, here and in the interactive model.

Don't change these without a real measurement: focal length (sets the rod length), primary thickness, secondary size, red-dot foot, focuser holes.

## Repository

- Everything here is in English: file names, part names, comments and docs.
- It must be complete on its own. Don't assume that the reader has the Leavitt files.
- Keep the credits and licenses of the reused parts. `secondary-holder` stays under CC BY-SA 4.0.
- The repository is public. Commit or push only when the owner asks, and never add personal data or local paths.
