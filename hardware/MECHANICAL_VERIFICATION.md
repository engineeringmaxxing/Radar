# Mechanical review — what still needs checking

I've got usable CAD exports for the radar enclosure, Raspberry Pi enclosure and a provisional bracket. The next step isn't to call the design finished; it's to find out where the model differs from the actual hardware.

**Status (December 2026): CAD concept only.** I haven't completed a physical print, board fit, power test, thermal test or safe mounting assessment. This document is my check plan, **not a certificate that the design has passed**.

## What the models are based on

The radar dimensions come from TI's **IWR6843ISK-ODS Rev C** reference STEP in the SWRR165B archive. That imported electronics geometry belongs to TI.

For the Raspberry Pi 5, I've used an **85 × 56 mm board footprint** with a **58 × 49 mm mounting-hole pattern**. That is only a dimensional proxy — the actual connectors and active cooler aren't modelled.

The shells, lids, mounting posts and provisional screw bosses come from [the CadQuery source](cad/build.py). The bracket is currently an independent plate; it isn't connected to either enclosure.

## The checks I want to work through

| Area | Current CAD basis | What I need to confirm |
| --- | --- | --- |
| Radar board | 55 × 68.4569 mm PCB inside an 80.73 × 90 × 25 mm housing | Physical EVM matches Rev C reference |
| Radar posts | Four selected Ø3 mm holes; posts at x = ±24.5, y = −17.772 and +30.728 mm | Hole alignment, surrounding components, screws and washers |
| Board underside | PCB underside at z = 10.48 mm, floor at z = 3 mm | Actual component and hardware clearance |
| Antenna opening | 63 × 74 mm open aperture | Correct antenna orientation and unobstructed field of view |
| Radar cable access | Approximately 28 × 14 mm opening | Actual port location, plug envelope and strain relief |
| Pi housing | 105 × 80 × 40 mm, 2.5-mm walls and 3-mm floor | Populated Pi board and attached cables fit |
| Pi mounting | Four posts at x = ±29 and y = ±24.5 mm, 8 mm high | Pilot holes, screw choice and underside clearance |
| Pi cooler | Vented lid concept | Actual cooler height, airflow and temperatures |
| Pi ports | Generic side and end windows | HDMI, USB, Ethernet and power connectors line up |
| Screw bosses | Prototype pilot holes, not threaded features | Suitable fasteners/inserts and printing tolerances |
| Bracket | 70 × 28 × 5 mm plate; Ø4.5 holes spaced 30 mm | Actual enclosure attachment, load path and retention |
| Combined STEP | Separate module shells, lids and Pi footprint reference | Solids import and interference checks in FreeCAD |

## CAD review first

Before printing anything, I'd go through these checks in FreeCAD:

1. Open the combined STEP and the individual enclosure STEP files. Check that the imported solids are valid and closed.
2. Bring in the manufacturer geometry and compare the radar hole centres with the posts. Look for components or fasteners that would clash.
3. Check the board orientation and make sure the antenna is facing the intended opening.
4. Measure connector gaps using the actual port and plug dimensions, not just the rough openings in the current model.
5. Bring in a populated Pi 5 reference and active-cooler dimensions before treating its enclosure as ready.
6. Check how the lids would be installed, removed and fastened, allowing for 3D-printing tolerances.
7. Record any issues, screenshots, software version, date and resulting CAD changes. An inspection should leave useful evidence of what I actually checked.

## Then a bench-fit prototype

If the CAD inspection looks reasonable, my next move would be to print the enclosure base and lid as **bench-test pieces**, not to install anything on a ceiling.

I'd check mounting-hole positions, screw fit, electrical separation, connector access and cable strain relief. Only then would it make sense to power the electronics according to the manufacturer instructions and test temperatures and live UART capture.

The intended data connection is USB/UART between the TI radar board and Raspberry Pi 5, but the board's power requirements, compatible cable arrangement and actual wiring still need verifying against the EVM documentation. No complete or tested electrical schematic is included.

**I would not mount this setup above anyone.** The bracket currently has no designed attachment to the enclosure or verified mechanical retention. That needs its own design and testing before an overhead installation could even be considered.

## Keeping the evidence straight

For Hack Club Fabricate, I want the repository to show what has actually been produced without turning plans into supposed results. The STEP/STL exports and rendered previews are real CAD deliverables, but they **don't prove a printed or assembled device**. Similarly, offline software tests and synthetic motion examples don't establish how a physical radar performs.

The design and documentation involved AI assistance. Actual prints, dimensions measured, issues found, tests performed and improvements made should be recorded separately in [the project journal](../JOURNAL.md).

If the CAD needs rebuilding, [`cad/build.py`](cad/build.py) contains the parametric source. Regenerating the populated TI radar assembly additionally requires the manufacturer STEP to be supplied separately and the board revision to be confirmed.
