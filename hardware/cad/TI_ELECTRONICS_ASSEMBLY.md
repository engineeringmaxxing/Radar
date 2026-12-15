# TI Rev C electronics-inclusive assembly

I wanted the radar enclosure model to include more than just a plain PCB outline, so I used TI's populated Rev C reference geometry when producing a separate assembly export. This makes it easier to inspect component locations alongside the enclosure rather than relying entirely on measurements from a drawing.

## The exported file

| Detail | Value |
| --- | --- |
| Filename | `Radar_Assembly_With_TI_RevC_Electronics.step` |
| Size | 73,599,244 bytes (about 70.2 MiB) |
| SHA-256 | `ceb84f8f75b90a1d173ccd15512137e0ea8389c8f88389bd939697c15bc4957a` |
| Export recorded | 14 December 2026 |
| Tools | CadQuery / Open Cascade 7.9 |

The STEP header and product records indicate that the TI Rev C manufacturer model is included alongside the proposed radar base and open-aperture lid.

**The 73.6 MB file is a separate downloadable deliverable, not part of this GitHub repository.** The STEP assembly stored here is the smaller *two-module concept* and still uses a simplified Pi reference board.

## Recreating it

1. Obtain the correct TI IWR6843ISK-ODS Rev C geometry from the manufacturer's SWRR165B reference archive, observing any applicable vendor terms.
2. Save the reference STEP in `hardware/cad/` as `TI_RevC_Manufacturer_Reference.step`.
3. Install CadQuery and OCP in your Python environment.
4. Run `python hardware/cad/build.py` from the repository root (or `python build.py` inside `hardware/cad/`).

The script imports the TI geometry and places it into the enclosure using the translation described in the [CAD design notes](README.md). The manufacturer electronics model remains TI's work; the enclosure is a separate concept design.

## How far has verification gone?

I have a saved STEP export with the size and fingerprint listed above, and its STEP header and product entries were inspected. That's useful for checking the *file*, but it tells us very little about how well the physical parts will fit.

The following still need checking:

- Opening the full export in FreeCAD and checking that all solids import correctly.
- Testing interference around standoffs, components, connectors and mounting hardware.
- Checking real plug sizes, cable bend radii, antenna field of view and enclosure clearance.
- Validating cooling, power connections and the physical board revision.
- Designing and testing a secure mounting arrangement. **The current bracket is not suitable for overhead installation.**

For the original exported artifact, a quick file-integrity check is available:

```bash
python hardware/cad/verify_ti_assembly.py /path/to/Radar_Assembly_With_TI_RevC_Electronics.step
```

This checks the expected size, checksum and a few STEP identifiers. **It does not check geometry or certify the assembly.** If I regenerate the model, the checksum may change even if the geometry is otherwise similar.

This page records the CAD work completed so far. It isn't a claim that I've printed, assembled or tested the physical electronics.
