# CAD files and previews

I've exported the enclosure pieces individually so they're easier to inspect, modify and eventually print. There is also a combined assembly for seeing how the two modules are positioned relative to one another.

**One important distinction:** these are **CAD concepts**, not photographs or evidence of a completed physical build. I haven't yet verified the fit, electronics, cooling or mounting safety.

## CAD geometry

I've kept the detailed geometry in downloadable STEP and STL formats, rather than using additional illustrations here. The README contains one preview rendered from the radar enclosure STL; the source files below are the reference for dimensions and inspection.

## Downloadable geometry in this repository

| Part | STEP | STL |
| --- | --- | --- |
| Radar enclosure base | [STEP](step/Radar_Enclosure_Base.step) | [STL](stl/Radar_Enclosure_Base.stl) |
| Open antenna lid | [STEP](step/Radar_Open_Antenna_Lid.step) | [STL](stl/Radar_Open_Antenna_Lid.stl) |
| Raspberry Pi enclosure base | [STEP](step/Pi5_Enclosure_Base.step) | [STL](stl/Pi5_Enclosure_Base.stl) |
| Vented Raspberry Pi lid | [STEP](step/Pi5_Vented_Lid.step) | [STL](stl/Pi5_Vented_Lid.stl) |
| Mounting bracket concept | [STEP](step/Mount_Bracket_Concept.step) | [STL](stl/Mount_Bracket_Concept.stl) |
| Pi board dimensional reference | [STEP](step/Pi5_Board_Reference_Only.step) | — |

The [combined concept assembly](RadarStation_Two_Module_V02_Concept_Assembly.step) contains both enclosure models, a **simplified Pi board footprint** and the unmounted bracket. It does **not** include a fully populated Raspberry Pi.

The [parametric source](build.py) is provided so dimensions and clearances can be adjusted without starting from scratch. The [mechanical check plan](../MECHANICAL_VERIFICATION.md) covers the remaining fit, power and mounting checks. The radar-to-Pi data and power connections are still provisional and need checking against TI's documentation.

## What about the populated TI board?

I also have a separate **73,599,244-byte STEP export** called `Radar_Assembly_With_TI_RevC_Electronics.step`. That export includes the TI Rev C manufacturer electronics reference alongside the proposed radar enclosure and open-aperture lid.

It's **not checked into this GitHub repository** because it is a much larger separate deliverable. I've documented the file size, SHA-256 fingerprint, reproduction process and verification limits in [TI electronics assembly notes](TI_ELECTRONICS_ASSEMBLY.md).

To regenerate it, obtain the manufacturer reference from TI's SWRR165B archive (subject to TI's terms), save it beside `build.py` as `TI_RevC_Manufacturer_Reference.step`, and run the script with CadQuery/OCP installed. The integrity-check script targets the **previously generated export**, so a new export can legitimately have a different checksum.

## Before making physical parts

The next job is to open the models in a CAD viewer and check the PCB positions, connector access, fasteners and interference. After that, I'd print basic test pieces and check the actual electronics, cables and cooler.

I still need to work through antenna clearance, thermal behaviour, radar power and mounting loads. In particular, the current bracket is just a **separate concept**, not a tested attachment for overhead installation.

Some of the models and documentation were developed with AI assistance. I'll keep any actual measurements, failed prints, design changes and physical testing separate in the engineering journal.
