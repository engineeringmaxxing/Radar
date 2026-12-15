# HearthSense — mechanical verification and assembly status

**Engineering status (December 2026): CAD concept; no physical print, mounting, plug-fit, cooling or electrical testing completed.** This is an inspection plan, not a passed validation certificate.

## Sources and design intent

- Manufacturer reference: TI IWR6843ISK-ODS Rev C STEP from the TI SWRR165B reference archive. The imported geometry is vendor-owned.
- Processing device: Raspberry Pi 5 PCB **dimensional proxy only**, with 85 × 56 mm outline and 58 × 49 mm mounting pattern. No connector or active-cooler detail is included.
- Original CAD: CadQuery enclosure shells, removable lids, provisional screw bosses and mounting standoffs under `hardware/cad/build.py`.
- External bracket is a standalone **concept**, not connected to either housing; **not safe for overhead installation**.

## CAD design checks and limitations

| Review item | CAD basis / observation | Outstanding verification |
| --- | --- | --- |
| Radar footprint | 55 × 68.4569 mm TI PCB reference; 80.73 × 90 × 25 mm external enclosure | Confirm EVM revision and installed hardware |
| Radar hole positions | Four of eight Ø3 mm TI STEP holes selected; posts at x ±24.5, y −17.772 and +30.728 mm in enclosure coordinates | Check concentricity in CAD viewer, component clearance, and screw/washer size |
| Radar underside | CAD board underside designed at z 10.48 mm with floor at z 3 mm | Clearance after screw hardware, tolerance and actual connectors |
| Radar antenna | Concept lid has 63 × 74 mm open aperture | Confirm antenna-facing geometry and unobstructed FOV; do not substitute untested radome |
| Radar cable notch | Approximate 28 × 14 mm service access | Verify connector position, plug size, bend radius and strain relief |
| Pi fit | Pi enclosure 105 × 80 × 40 mm, 2.5 mm walls and 3 mm floor | Test actual Pi populated board and cable connectors |
| Pi mounting | Proposed four posts x ±29, y ±24.5 mm and 8 mm high | Test hole/fastener process and undersurface clearance |
| Pi cooling | Vent slots in lid | Verify *actual active cooler* envelope and airflow/temperatures |
| Pi connectors | Generic open access windows, **not located against port centres** | Align actual USB-C, HDMI, USB-A, Ethernet, etc. from authoritative Pi model |
| Screw bosses | Pilot holes, not modeled tapped threads | Verify fastener type, insertion force and printer tolerances |
| Bracket | 70 × 28 × 5 mm unmounted plate, Ø4.5 mm holes at 30 mm spacing | Redesign bracket-to-enclosure attachment; load/fastener/retention evaluation |
| Assembly | `HearthSense_Two_Module_V02_Concept_Assembly.step` is available | Inspect imported body positions and interferences in FreeCAD |

## What constitutes a meaningful CAD review

1. Open the complete STEP and relevant **individual** STEP parts in FreeCAD.
2. Verify that both base shells and lids import with closed solids (or document errors).
3. Check radar hole centres vs mounting posts and check PCB and low-profile components for collisions.
4. Verify antenna aperture and correct board orientation using TI manufacturer geometry.
5. Measure access openings and model real mating plugs and cable bend radii.
6. Inspect a genuine populated Raspberry Pi 5 model and actual active cooler.
7. Check lid installation/removal and fastener engagement; evaluate manufacturing tolerance.
8. Capture genuine CAD screenshots, recording software version, date, observations and failures.
9. Print test articles and perform actual hardware fit and thermal/power tests *before* claiming physical validation.

## Proposed build sequence

1. Print the enclosure base and lid as a low-risk bench-fit prototype; **do not ceiling-mount**.
2. Confirm mounting holes and nonconductive spacing; install electronics only with correct hardware.
3. Confirm all data and power connections using the manufacturer EVM and Pi instructions. See `hardware/wiring/Wiring_Diagram.svg`.
4. Run offline Python tests independently of hardware and distinguish these from a live radar trial.
5. Collect real USB/UART data only once power configuration is verified.
6. Revise the CAD and hardware validation record based on the actual fit and test results.

## Fabricate documentation

The STEP and STL files provide original concept exports but **not proof of an assembled or tested device**. The source code is AI-assisted; attribute accordingly in the engineering journal and avoid representing synthetic software recordings or generated CAD previews as photographs of manufactured parts. Keep project tests, CAD inspections and physical measurements separately documented.

## Source regeneration

`hardware/cad/build.py` uses CadQuery and optionally the external TI reference STEP. The reference must be supplied by the builder separately; the repository's downloadable STEP of the concept assembly contains only a Pi board dimensional proxy. Use the vendor's appropriate CAD permissions and confirm the board revision.
