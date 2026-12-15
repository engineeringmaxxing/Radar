# TI Rev C populated radar electronics assembly

**Artifact:** `Radar_Assembly_With_TI_RevC_Electronics.step`  
**Size:** 73,599,244 bytes (approx. 70.2 MiB)  
**SHA-256:** `ceb84f8f75b90a1d173ccd15512137e0ea8389c8f88389bd939697c15bc4957a`

## What exists

A full STEP export named `HearthSense_Radar_TiBoard_Assembly_V02` was generated on 14 December 2026 by CadQuery / Open Cascade 7.9. The STEP header and product records identify the TI Rev C manufacturer reference as a member of the radar assembly. It contains the original vendor geometry as imported in `build.py` alongside the proposed radar enclosure and open-aperture lid.

The complete 73.6 MB STEP was supplied as a separate downloadable project deliverable, **not committed to this GitHub repository**. It may be regenerated with a locally obtained TI `TI_RevC_Manufacturer_Reference.step` placed next to `build.py`, then running `python build.py` with CadQuery and OCP installed. Consult the TI IWR6843ISK-ODS Rev C/SWRR165B design files for source geometry and observe vendor terms.

## Verification status

- **Confirmed:** the exported file exists, has the indicated byte size and SHA-256 digest, has an ISO 10303-21 STEP header, and contains product records for the TI populated reference.
- **Not confirmed:** successful fresh STEP import in FreeCAD, zero interference, correct PCB/connector clearance, antenna FOV, cooler or thermal suitability, print fit, electrical power, or safe overhead mounting.
- **Important:** the enclosure and mounting features remain **provisional concept geometry**. The bracket is not a certified load path, and a reference STEP is not a validated as-built digital twin.

Run `python hardware/cad/verify_ti_assembly.py /path/to/Radar_Assembly_With_TI_RevC_Electronics.step` for a lightweight integrity check. Open and inspect the STEP with a CAD application separately; the script is not an engineering certification.

No fabricated test results or misleading dated experimental activity are represented by this entry.
