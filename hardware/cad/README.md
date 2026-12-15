# Radar station V0.2 — CAD integration package

**Status: inspectable, editable, electronics-referenced prototype geometry — not a production or fit-tested enclosure.**

## Files

- `Radar_Assembly_With_TI_RevC_Electronics.step` — radar enclosure + lid + **actual TI Rev C manufacturer electronics STEP**, correctly translated so PCB lies over the mounting standoffs. This is the main radar assembly deliverable.
- The two-module concept assembly STEP — both modules side-by-side; Pi uses **PCB footprint-only proxy**, not actual Pi hardware. Detachable bracket displayed nearby, **not mounted**.
- `Radar_Enclosure_Base.step/.stl`, `Radar_Open_Antenna_Lid.step/.stl` — radar printable concept parts.
- `Pi5_Enclosure_Base.step/.stl`, `Pi5_Vented_Lid.step/.stl` — Pi printable concept parts.
- `Pi5_Board_Reference_Only.step` — 85 × 56 × 1.6 mm *abstract board proxy* with Ø2.7 mm holes, 58 × 49 mm hole spacing. **No populated components.**
- `Mount_Bracket_Concept.step/.stl` — unmounted flat plate with two Ø4.5 holes spaced 30 mm.
- `TI_RevC_Manufacturer_Reference.step` — original provided TI third-party CAD, unmodified.
- `build.py` — editable CadQuery/OCP parametric source to regenerate parts and STEP assemblies. Rebuild with `python build.py` after installing `cadquery`.

## Dimensional decisions, mm

| Feature | Dimension / layout | Evidence |
| --- | --- | --- |
| TI PCB | 55 × 68.4569 × 1.52 | Actual source STEP, solid 0 |
| TI whole board assembly | 59.417 × 68.4569 × 9.3904 bounding box | Actual source STEP |
| TI PCB mount hole diameter | Ø3.0 | 8 cylindrical inner faces in source STEP |
| TI hole x positions in manufacturer CAD | x=3.000 and x=52.000 | Actual source STEP |
| TI hole y positions in manufacturer CAD | y=8.624, 27.624, 35.719, 57.124 | Actual source STEP, rounded |
| Four enclosure radar mounting posts | x=±24.5, y=-17.772 and y=30.728 | Translated manufacturer hole positions |
| Radar base | 80.73 × 90 × 25; wall 2.5, floor 3 | Prototype design choice |
| Radar post height above interior floor | 7.48, top z=10.48 | PCB underside target at z=10.48 |
| Radar bottom-side maximum component extent | approx 4.77 below CAD z=0 | Actual TI assembly CAD |
| Radar front aperture | 63 × 74 | Open antenna-facing placeholder; RF unvalidated |
| Radar access notch | 28 × 14 at negative Y wall | Approximate; mating USB plug not verified |
| Pi base | 105 × 80 × 40; wall 2.5, floor 3 | Prototype design choice |
| Pi standoffs | x=±29, y=±24.5; 8 mm above floor | Official Raspberry Pi mechanical mounting pattern |
| Pi mounting bores | Ø2.05 mm prototype pilot; M2.5 threaded fasteners proposed | **Printing process dependent** |
| Pi access windows | Two open 50 × 15 side regions + 58 × 14 end access | Provisional universal openings, not individually registered to ports |
| Pi ventilated lid | 2.5 thick, seven 62 × 3 slots | Prototype design choice |

## Clearance rationale

Manufacturer TI PCB occupies x=0…55, y=-7.832…60.625, z=-1.52…0, with electronic components extending z=-4.768…+4.622 mm. The enclosure positions the TI CAD by x=-27.5, y=-26.396215, z=+12. Therefore PCB underside sits at 10.48 mm (matching four posts); lowest modeled electronics at 7.23 mm leaves ~4.23 mm clearance over the 3-mm floor, **before accounting for tolerance, fastening hardware or cable bend radius**. Highest modeled board component at z=16.62, below the cover at z=25, with a clear/open antenna lid. The radar enclosure is not closed with a tested radome.

## Fabrication warnings — read before printing

1. **Unverified physical fit.** No physical board, wiring, cooler or screw hardware was available to fit-check; the 4 radar posts were placed using observed CAD hole axes, but their surrounding component clearances and installation technique must be manually inspected.
2. The TI 3D reference models **the ODS Rev C board** supplied. Confirm it matches the precise physical board revision ordered.
3. **Radar USB cutout is provisional** and may not align with the actual mating cable. The TI board has connectors on both sides; inspect before making a final print.
4. **Pi side-access openings are intentionally generic** (not precisely aligned to HDMI, USB, Ethernet, and power). Verify physically before printing or applying environmental sealing.
5. Pi 5 cooler is **not modelled**. The enclosure depth and ventilation are placeholders; no thermal testing has been conducted.
6. Lid bores are Ø3.3 clearance and base corner pilot bores are Ø2.6; choose and trial appropriate screw type, heat-set insert, and 3D printer tolerances. **Do not assume suitable M3 threads have been formed.**
7. The bracket is unmounted and unanalysed for overhead installation. **Do not ceiling-mount electronics over people without designing and testing secure brackets, retention and strain relief.**
8. The Pi board reference is abstract and must not be passed off as a manufacturer component model. The source TI STEP is **manufacturer-owned geometry**, separate from original enclosure work.
9. Cable power provision, cooling, radiation pattern clearance, and wall/ceiling safety remain unresolved. Not rated as a safety or emergency device.

## Using FreeCAD

Open the STEP assembly using **File > Open**. Use Part workbench to inspect components, measure and perform booleans. STEP is editable solid geometry but does not carry the CadQuery feature history. Use the accompanying `build.py` for parameter edits and regenerate STEP, or save modified imported geometry as `.FCStd` from FreeCAD.

## Attribution & test status

- TI electronics model: manufacturer reference from provided `SWRR165B` package.
- Raspberry Pi mounting layout: Raspberry Pi 5 mechanical drawing (`RP-008347-DS-1`).
- New shell geometry: AI-assisted parametric design, user-led project context and selected dimensions. **No physical fabrication, measurement, print test, power test, or thermal validation has been performed.**

## GitHub integration note

The CAD source is version-controlled in `hardware/cad/build.py`. To reproduce the individual concept STEP/STL files, install CadQuery in a Python environment and run the script from `hardware/cad/`. To reproduce the manufacturer-inclusive assembly, separately download the official TI SWRR165B reference STEP and place it beside `build.py` as `TI_RevC_Manufacturer_Reference.step` before rebuilding. Third-party vendor geometry is not original enclosure-design work.

**Individual STEP/STL concept exports are committed on this branch.** The large manufacturer-electronics-inclusive STEP is delivered separately, not checked into GitHub. Inspect the generated geometry and test actual hardware before treating it as a fabrication-ready fit. Avoid treating the concept bracket and port cutouts as ready for overhead installation.
