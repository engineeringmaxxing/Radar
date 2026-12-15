# HearthSense V0.2 CAD deliverables

**Status:** Generated and version-controlled concept CAD. **Not manufactured, fitted, electrically tested, thermally tested, or certified for overhead mounting.**

## CAD previews (rendered from exported STL geometry)

| Radar enclosure concept | Pi enclosure concept |
| --- | --- |
| ![Radar enclosure preview](../images/radar_exploded.png) | ![Pi enclosure preview](../images/pi_exploded.png) |

![Combined two-module concept](../images/two_module_preview.png)

*These are computer-generated previews of the design meshes, not photographs of hardware or screenshots demonstrating physical verification.*

## Deliverables

- `step/Radar_Enclosure_Base.step` + `stl/Radar_Enclosure_Base.stl`
- `step/Radar_Open_Antenna_Lid.step` + `stl/Radar_Open_Antenna_Lid.stl`
- `step/Pi5_Enclosure_Base.step` + `stl/Pi5_Enclosure_Base.stl`
- `step/Pi5_Vented_Lid.step` + `stl/Pi5_Vented_Lid.stl`
- `step/Mount_Bracket_Concept.step` + `stl/Mount_Bracket_Concept.stl`
- `step/Pi5_Board_Reference_Only.step` (simplified board geometry, **not populated Pi CAD**)
- `HearthSense_Two_Module_V02_Concept_Assembly.step` (separate enclosures and Pi footprint proxy)
- `build.py` (original parametric CadQuery source)
- `../wiring/Wiring_Diagram.svg` (proposed data and power connections)
- `../MECHANICAL_VERIFICATION.md` (CAD-review checklist and unresolved engineering work)

**Not in this repository:** the 73.6 MB `Radar_Assembly_With_TI_RevC_Electronics.step` electronics-inclusive STEP and TI's 13.5 MB manufacturer reference STEP. Obtain the latter from TI's SWRR165B reference archive, subject to TI's terms, and rebuild the former by placing it beside `build.py` under the name `TI_RevC_Manufacturer_Reference.step`. The generated larger assembly is available separately in the conversation deliverables but has not been checked into GitHub. **Do not call the current repo assembly electronics-inclusive.**

## How to use

Open STEP files with FreeCAD or another STEP-compatible CAD program. Inspect geometry and physically verify all critical dimensions. For printed test pieces, use the matching STL files, then revise clearances using `build.py`. Verify the physical printed material, tolerance, fasteners, cables, board revision, and cooler before installing hardware.

### What is still uncertain

- Radar USB port placement and mating-cable clearance.
- Pi connector placement and active-cooler volume.
- Fastener sizing, post clearances and mechanical retention.
- Radar RF field-of-view effects from enclosure edges and nearby material.
- Thermal management and any overhead mounting load case.
- Actual radar EVM power source and USB/UART configuration.

AI assistance contributed to generating the geometry and documentation. The student's engineering journal should describe their actual design choices, review, fabrication and testing, not imply that CAD previews are physical experiments.
