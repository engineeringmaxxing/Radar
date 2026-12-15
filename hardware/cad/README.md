# Radar station CAD — design notes

This folder contains the CAD work for the radar enclosure, Raspberry Pi enclosure and a provisional mounting bracket. I wanted something I could actually inspect and adjust rather than jumping straight into printing a housing and hoping everything lined up.

**Current stage:** these are editable, exported design concepts. I haven't confirmed the fit against physical electronics, checked thermal performance or tested any mounting arrangement. The bracket in particular is **not suitable for overhead use** as it stands.

## What's in this folder?

- [CAD deliverables and previews](CAD_DELIVERABLES.md) — individual STEP/STL exports and a visual overview.
- `RadarStation_Two_Module_V02_Concept_Assembly.step` — the two housings shown together. The Raspberry Pi board here is a **simple dimensional reference**, not a populated Pi 5 model.
- `step/` and `stl/` — individual enclosure bases, lids, an unmounted bracket and the Pi reference board (STEP only).
- `build.py` — CadQuery source used to generate the concept geometry.
- [TI electronics-inclusive assembly notes](TI_ELECTRONICS_ASSEMBLY.md) — information about the **separate** TI populated-board STEP export. That large assembly is **not stored in this repository**.
- [Mechanical review checklist](../MECHANICAL_VERIFICATION.md) and [wiring diagram](../wiring/Wiring_Diagram.svg) — what's still worth checking before a proper build.

## The main dimensions

All dimensions below are in **millimetres**. I've kept the source of each number alongside it, since there is a difference between a manufacturer dimension and something I've chosen for the first enclosure iteration.

| Feature | Dimension / layout | Where it came from |
| --- | --- | --- |
| TI PCB | 55 × 68.4569 × 1.52 | TI Rev C reference STEP |
| TI populated board bounding box | 59.417 × 68.4569 × 9.3904 | TI reference STEP |
| TI mounting holes | Ø3.0; x = 3 and 52; y = 8.624, 27.624, 35.719 and 57.124 | Observed geometry in reference STEP; y rounded |
| Four radar enclosure posts | x = ±24.5; y = −17.772 and +30.728 | Selected and translated TI hole positions |
| Radar base | 80.73 × 90 × 25; wall 2.5; floor 3 | First enclosure design |
| Radar posts | 7.48 above internal floor; top z = 10.48 | Target PCB underside |
| Radar antenna opening | 63 × 74 | Open-aperture concept, RF effects untested |
| Radar cable opening | Approximately 28 × 14 on negative-Y wall | Provisional, plug not checked |
| Pi base | 105 × 80 × 40; wall 2.5; floor 3 | First enclosure design |
| Pi board proxy | 85 × 56 × 1.6; Ø2.7 holes on 58 × 49 pattern | Dimensional reference only |
| Pi standoffs | x = ±29; y = ±24.5; height 8 | Pi mechanical hole pattern |
| Pi mounting pilots | Ø2.05 | Prototype design, printing-dependent |
| Pi access windows | Two 50 × 15 side openings and one 58 × 14 end opening | Generic cutouts, not aligned to actual connectors |
| Pi lid | 2.5 thick; seven 62 × 3 ventilation slots | First enclosure design |
| Bracket concept | 70 × 28 × 5; two Ø4.5 holes 30 apart | Unmounted concept, no structural checks |

## How I positioned the radar board

The TI reference PCB occupies x = 0…55, y = −7.832…60.625 and z = −1.52…0 in its original CAD coordinates. The wider electronics model extends approximately from z = −4.768 to +4.622.

To place it over the enclosure posts, the CAD source translates the imported board by **x = −27.5, y = −26.396215 and z = +12**. This puts the PCB underside at **z = 10.48**, right around the top of the mounting posts.

On paper, the lowest modelled component ends up at about z = 7.23, leaving **roughly 4.23 mm above the 3-mm floor**. The highest component is around z = 16.62, below the cover plane at z = 25. Those are **CAD-derived clearances**, though — fasteners, printing tolerance, real cable plugs and any mismatch between board revisions could change the picture. The antenna cover is intentionally open; I haven't designed or tested a radome.

## What could still cause problems?

The biggest concern is that an enclosure can look perfectly fine in CAD while being frustrating (or impossible) to assemble in practice.

1. **Connectors:** the radar USB notch and Pi side openings are placeholders. I still need to check actual port positions, plugs and cable bend radii.
2. **Cooling:** the Pi 5 active cooler isn't modelled in detail. The lid vents are a starting point, not proof that temperatures will be acceptable.
3. **Fasteners:** the lid uses Ø3.3 clearance holes and the corner bosses have Ø2.6 pilot holes. These are not pre-formed threads; the appropriate screws or inserts and print tolerance need testing.
4. **Radar visibility:** the antenna aperture and nearby enclosure edges need checking against the radar's field of view.
5. **Mounting:** the bracket is **not attached** to the housings and has no load or retention assessment. It should not be installed above people.
6. **Board versions:** the TI geometry refers to the **ODS Rev C** reference. The physical development board has to match that revision before relying on measurements.

## Opening and rebuilding the CAD

FreeCAD can open the STEP exports using **File → Open**. I can then inspect the imported solids, measure gaps and check potential interferences in the Part workbench. STEP geometry can be edited, but it doesn't retain CadQuery's original feature history.

The editable source is `build.py`. With CadQuery and OCP installed, run:

```bash
cd hardware/cad
python build.py
```

The individual concept parts can be regenerated from this script. To regenerate the **populated TI assembly**, separately obtain the appropriate manufacturer STEP from TI's SWRR165B reference archive and place it beside the script as `TI_RevC_Manufacturer_Reference.step`. Respect TI's licensing terms. That reference file is not an original part of this enclosure design.

## Where the design stands

The concept parts are version-controlled, but **printing, plugging in the boards, testing heat, checking the bracket and taking real measurements are still outstanding**. I used AI assistance during the CAD and documentation work, so any later journal entries should clearly separate generated material from design reviews and experiments I personally carried out.
