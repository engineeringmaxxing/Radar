# CAD files and previews

I've exported the enclosure pieces individually so they're easier to inspect, modify and eventually print. There is also a combined assembly for seeing how the two modules are positioned relative to one another.

**One important distinction:** these are **CAD concepts**, not photographs or evidence of a completed physical build. I haven't yet verified the fit, electronics, cooling or mounting safety.

## CAD geometry

The reference for dimensions and inspection is STEP AP214 (`AUTOMOTIVE_DESIGN`), with solid boundary representation (B-rep) geometry in millimetres. The STL files are print meshes for slicing. The repository README shows FreeCAD views of the electronics-inclusive radar assembly and the Pi enclosure reference.

## Assembly downloads

| Assembly | Contents |
| --- | --- |
| [Radar enclosure](assemblies/Radar_Enclosure_AP214.step) | Project radar base and seated open-aperture lid as individually named solids. |
| [Raspberry Pi 5 enclosure](assemblies/Raspberry_Pi_5_Enclosure_AP214.step) | Project Pi base and seated vented lid as individually named solids. |
| [Two-module concept](RadarStation_Two_Module_V02_Concept_Assembly.step) | Both enclosure models, a simplified Pi board footprint and an unmounted bracket. |

The individual enclosure assemblies contain the mechanical parts. Both were reopened in FreeCAD and checked against the source solids for validity, face count, dimensions, surface area and volume. The [AI-generated reference folder](ai_generated_reference/) documents the separate closed and exploded educational examples and their provenance.

## Downloadable geometry in this repository

| Part | STEP | STL |
| --- | --- | --- |
| Radar enclosure base | [STEP](step/Radar_Enclosure_Base.step) | [STL](stl/Radar_Enclosure_Base.stl) |
| Open antenna lid | [STEP](step/Radar_Open_Antenna_Lid.step) | [STL](stl/Radar_Open_Antenna_Lid.stl) |
| Raspberry Pi enclosure base | [STEP](step/Pi5_Enclosure_Base.step) | [STL](stl/Pi5_Enclosure_Base.stl) |
| Vented Raspberry Pi lid | [STEP](step/Pi5_Vented_Lid.step) | [STL](stl/Pi5_Vented_Lid.stl) |
| Mounting bracket concept | [STEP](step/Mount_Bracket_Concept.step) | [STL](stl/Mount_Bracket_Concept.stl) |
| Pi board dimensional reference | [STEP](step/Pi5_Board_Reference_Only.step) | — |

The [parametric source](build.py) is provided so dimensions and clearances can be adjusted without starting from scratch. The [mechanical check plan](../MECHANICAL_VERIFICATION.md) covers the remaining fit, power and mounting checks. The radar-to-Pi data and power connections are still provisional and need checking against TI's documentation.

## Export and verification

Export updated parts and assemblies as STEP AP214. Open each export in FreeCAD, confirm that the intended parts import as separate valid solids, and compare their dimensions against the source. Refresh the affected enclosure assembly when its base or lid changes.

Run the format check from the repository root after staging new STEP files:

```sh
python hardware/cad/check_step.py
```

The check reads the STEP schema and B-rep entity types in each tracked CAD export. Run `python hardware/cad/check_step.py path/to/model.step` to check a local export before staging.

## What about the populated TI board?

I also have a separate **73,599,244-byte STEP export** called `Radar_Assembly_With_TI_RevC_Electronics.step`. That export includes the TI Rev C manufacturer electronics reference alongside the proposed radar enclosure and open-aperture lid.

It's **not checked into this GitHub repository** because it is a much larger separate deliverable. I've documented the file size, SHA-256 fingerprint, reproduction process and verification limits in [TI electronics assembly notes](TI_ELECTRONICS_ASSEMBLY.md).

To regenerate it, obtain the manufacturer reference from TI's SWRR165B archive (subject to TI's terms), save it beside `build.py` as `TI_RevC_Manufacturer_Reference.step`, and run the script with CadQuery/OCP installed. The integrity-check script targets the **previously generated export**, so a new export can legitimately have a different checksum.

## Before making physical parts

The next job is to open the models in a CAD viewer and check the PCB positions, connector access, fasteners and interference. After that, I'd print basic test pieces and check the actual electronics, cables and cooler.

I still need to work through antenna clearance, thermal behaviour, radar power and mounting loads. In particular, the current bracket is just a **separate concept**, not a tested attachment for overhead installation.

Some of the models and documentation were developed with AI assistance. I'll keep any actual measurements, failed prints, design changes and physical testing separate in the engineering journal.
