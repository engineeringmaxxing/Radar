#  Radar

Radar is a 60GHz radar station that investigates human movement through mmWave technology without relying on cameras or wearable devices. The idea is to utilise a Texas Instruments IWR6843ISK-ODS to collect 3D point-cloud and tracked-object data and then processing it locally on a Raspberry Pi 5. A majority of the work will come from developing machine learning algorithms that can accurately detect everyday activities apart from moments that resemble a fall.

I started looking into this issue because camera-based monitoring can be pretty invasive: think places like aged care facilities. Now think about the peace of mind this would offer to people living there. My idea is that radar offers a different approach from existing technologies and the potential has been tested before, although I'm still figuring out how well it handles furniture, different mounting angles and movement close to the floor.

## Features

- **60 GHz mmWave sensing:** TI IWR6843ISK-ODS development board with 3D point-cloud and people-tracking capabilities.
- **Local processing:** Raspberry Pi 5 (8 GB) planned for data capture, visualisation and activity experiments.
- **Radar data tools:** Python code for UART acquisition, decoding, recording and offline replay.
- **Visualisation:** a 3D viewer for point clouds, tracked objects and motion-related information.
- **Experimental activity detection:** basic rules for exploring fall-like movement using height, velocity and position changes.
- **Custom enclosures:** parametric source, STEP AP214 solids, STL print meshes and a proposed mounting bracket.

The software already supports offline testing with synthetic data. **Live radar integration and actual activity-detection performance are not yet validated**, so this isn't an emergency monitoring device.

## Hardware Design

The station uses a TI radar board for sensing and a Raspberry Pi for processing. I'm working towards a setup where the radar can be positioned consistently for different indoor experiments, rather than having to improvise a new mounting arrangement each time.

The electronics are intended to communicate over the radar's supported USB/UART interfaces. The exact power arrangement and hardware configuration still need to be checked against the TI development-board documentation.

The proposed connection is **radar USB/UART data to the Raspberry Pi 5**, with the Pi powered through its official USB-C supply. I haven't verified the radar board's power requirements or final wiring yet, so this is a design intention rather than a tested electrical connection.

### Enclosure CAD

I designed separate enclosure concepts for the radar and Raspberry Pi. Both have removable lids and mounting posts, while the radar housing has an open antenna aperture and the Pi lid includes ventilation slots.
<img width="1550" height="2000" alt="Radar_Assembly_Exploded" src="https://github.com/user-attachments/assets/15743413-863b-4fda-83bc-0fd8535c78c2" />
<img width="1800" height="1450" alt="Radar_Enclosure_Assembled" src="https://github.com/user-attachments/assets/c2a94037-0cdf-46a1-8263-7b1f01ce31da" />
<img width="1800" height="1450" alt="Raspberry_Pi_5_Enclosure_Isometric" src="https://github.com/user-attachments/assets/b2276c48-bdbd-4932-9d5a-367b7bbf8fd0" />


The radar enclosure measures **80.73 × 90 × 25 mm**, with a **63 × 74 mm** antenna opening. The Pi enclosure measures **105 × 80 × 40 mm**. These dimensions are based on a combination of manufacturer references and my initial design choices.

#### CAD files and source

- **Assembly STEP files:** [Radar enclosure assembly](hardware/cad/assemblies/Radar_Enclosure_AP214.step), [Raspberry Pi 5 enclosure assembly](hardware/cad/assemblies/Raspberry_Pi_5_Enclosure_AP214.step), and [two-module concept assembly](hardware/cad/RadarStation_Two_Module_V02_Concept_Assembly.step).
- **Electronics-inclusive radar assembly:** `Radar_Assembly_With_TI_RevC_Electronics.step` includes the populated TI Rev C board. The full file is **not currently hosted in this repository**; see the [assembly notes](hardware/cad/TI_ELECTRONICS_ASSEMBLY.md) for details.
- **Native FreeCAD source:** [Radar enclosure (`.FCStd`)](hardware/cad/native/Radar_Enclosure_Native_Source.FCStd) and [Raspberry Pi 5 enclosure (`.FCStd`)](hardware/cad/native/Pi5_Enclosure_Native_Source.FCStd), built as editable Part-feature documents. [FreeCAD generation script](hardware/cad/native/generate_fcstd.py) and [original parametric CadQuery source](hardware/cad/build.py) are also available.
- **Individual exports:** [STEP/STL file index](hardware/cad/CAD_DELIVERABLES.md), including enclosure bases, lids and bracket concepts.

The native FreeCAD documents are now available. The separate **populated-electronics STEP assembly still needs to be uploaded** before the requested pair of deliverables is complete. The FreeCAD source files have not been checked against physical hardware.

A few things I still need to fix or verify:

- The USB/connector cutouts and actual cable clearances.
- The Pi active cooler's space and airflow.
- Fastener fit, printing tolerances and board standoff clearances.
- Radar antenna visibility and the effect of nearby enclosure material.
- A proper bracket-to-enclosure connection. **The current bracket is only a concept and shouldn't be mounted overhead.**

For the available files and outstanding checks, see [CAD exports](hardware/cad/CAD_DELIVERABLES.md) and the [mechanical verification plan](hardware/MECHANICAL_VERIFICATION.md).

## Software

I've also been working through the radar software, particularly the UART packet format and how to turn recorded data into something useful. The current Python code handles data acquisition, packet decoding, recording, replay, basic motion features and a 3D viewer.

The next step is bringing everything onto the actual Pi and comparing the decoded data against TI's visualisation tools. I haven't claimed live tracking or classification results yet — the current demonstration is based on offline and synthetic inputs.

### Running it

You'll need Python **3.11 or newer**. On Windows, open PowerShell in the repository root:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python -m pytest -q
python -m radar.cli replay --synthetic
python -m radar.cli view --synthetic
```

The viewer uses Matplotlib, so it needs a display unless you configure a headless backend and save an image. A recorded stream can also be replayed using `python -m radar.cli replay recordings/run01`.

To discover the serial ports on a connected machine:

```bash
python -m radar.cli ports
```

For actual recording, the baud rate, firmware and configuration need to match the connected TI board. The example commands and decoder assumptions are explained in the [software and hardware notes](docs/SOFTWARE_NOTES.md).

## Bill of Materials

This is the proposed **US$500 prototype budget**, not a claim that every item has already been purchased. The full [BOM.csv](BOM.csv) includes the supplier links and funding details.

| Component | Cost (USD) |
| --- | ---: |
| TI IWR6843ISK-ODS radar | $235.55 |
| Raspberry Pi 5 (8 GB) | $191.25 |
| Raspberry Pi 5 active cooler | $6.00 |
| Official 27 W USB-C power supply | $14.20 |
| Kingston 64 GB microSD card | $16.20 |
| Shipping, taxes and contingency (provisional) | $36.80 |
| 3D-printed enclosures (existing resources) | $0.00 |
| **Total** | **$500.00** |

The shipping allowance is provisional and will need to be reconciled with actual costs. I'll also need to confirm the data cables and power requirements before assembly.

## What's Next?

The remaining work is mainly about moving from CAD and offline software into a real physical experiment. I want to inspect the STEP geometry properly, print test enclosures, check the electronics fit, and then start collecting actual sensor data.

Once the hardware is working, I'll compare mounting positions and record everyday activities alongside safely controlled fall-like movements. The important measurements will be missed events, false alarms, tracking dropouts and response time — not just whether a synthetic demonstration triggers.

## Credits and References

The radar reference models and device documentation are from [Texas Instruments](https://www.ti.com/tool/IWR6843ISK-ODS), and Raspberry Pi dimensions and setup guidance come from [Raspberry Pi](https://www.raspberrypi.com/documentation/).

### AI USAGE

AI assistance was used in parts of researching about radar technologies and attaining a greater understanding of python libraries and associated documentation. 


TI reference geometry remains TI's work.
The project is exploratory research, **not a medically validated fall detector**. Any experiments with people should be consented and carried out safely, and the output should never be relied on for emergency assistance.
