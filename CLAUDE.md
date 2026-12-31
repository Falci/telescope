# Vibe 8" telescope

3D-printable body for a 203 mm f/7.9 Newtonian telescope. Not printed or assembled yet. `README.md` is the guide for people; this file holds the rules for changing the project.

## Layout

- `model/`: source of truth, in Partdown (`*.part.txt` parts, `*.asm.txt` assemblies, `*.tab.txt` guides, `*.test.txt` strength tests, `*.stl.txt` base64 STL imports). `main.asm.txt` is the telescope, `panels.asm.txt` the ten head panels, `collimation.asm.txt` the alignment tools, `tests_1..3.asm.txt` the test plates.
- `parts/`: STLs exported from `model/`, in mm and in printing position. `_xN` is the quantity. Some focuser files, the altitude wheel and the simplified models in `model/` differ: see Credits in the README.
- `tests/`: fit-test plates, and the same pieces one by one in `individual/` (the number is the plate).
- `images/`: README pictures.

The interactive model (<https://s.falci.me/telescope>) is in Portuguese; `model/` is its English copy. A change to one must reach the other.

## Design rules

- **Printer:** 220 x 220 x 220 mm. Every part must fit, with no supports.
- **One filament per part:** black PLA near the light path (rings, head, spider, secondary parts, focuser interior); any color elsewhere. No glued-on letters or art; engrave or emboss it. Color is sprayed on later.
- **Light path:** nothing inside it except the secondary and its spider. Screws and nuts go in from outside. The primary is held by EVA-lined shoes tightened on the bench, with no glue on it and no clips over its face. The transport cover comes off to observe. No screw may push on its back: the alignment screws have their heads up, in the cell.
- **Hardware:** no trapped nuts that can spin. Nuts must be visible and replaceable. Heat-set threaded inserts are fine.
- **Rods:** three bought 20 x 1 mm aluminum tubes, with 18 mm wooden cores where the clamps squeeze. They are also the feet. A is at the back (red-dot), B on the left (focuser cables), C on the right.
- **Balance:** the counterweight spider is optional, and `main.asm.txt` shows it. The bottom ring must work without it; then the middle ring moves up to the balance point.
- **Head panels:** interchangeable. Change their fit only in `head_panel.part.txt`, so that all ten follow.
- **Fit tests:** only for screws, nuts, the mirror and the rings on the rods. No printer calibration pieces, stand-ins for bought parts, or duplicates.

## When something changes

1. Edit `model/`, then rebuild it and check for overlaps.
2. Re-export the affected STLs. Check size, orientation and that each mesh is closed.
3. If a part with a fit test changed, update the test plate **and** its file in `tests/individual/`.
4. Update the README: part table, hardware, dimensions and pictures.
5. Say what was checked and what wasn't. Strength results are estimates; give the load and the margin.

Don't change these without a real measurement: focal length (sets the rod length), primary thickness, secondary size, red-dot foot, focuser holes.

## Repository

- Everything here is in English: file names, part names, comments and docs.
- It must be complete on its own. Don't assume that the reader has the Leavitt files.
- Keep the credits and licenses of the reused parts. `secondary-holder` stays under CC BY-SA 4.0.
- The repository is public. Commit or push only when the owner asks, and never add personal data or local paths.
