# mmWave Radar Station

I'm building a camera-free radar station to explore how much we can learn about human movement without recording people on camera. The main question I'm trying to answer is whether radar measurements can distinguish ordinary activities from movements that resemble a fall.

> **Where things stand (December 2026):** the offline Python prototype and CAD concepts are available, including a separate TI electronics-inclusive STEP export. Live hardware integration, physical fit checks and real-world performance testing are still to come. This is an experiment, **not a working emergency alert system**.

## Why I'm building this

I've been interested in alternatives to camera-based monitoring, particularly in spaces where privacy matters. Radar seemed worth investigating because it can provide spatial and motion information without collecting ordinary video or audio. That doesn't automatically make it accurate, though — and that's what I want to test.

For this Hack Club Fabricate project, the plan is to use a **60 GHz TI IWR6843ISK-ODS radar** with a **Raspberry Pi 5** to collect and inspect 3D point clouds and tracked-object information. I want to compare everyday activities with carefully controlled, fall-like movements and see what happens when the sensor is mounted differently. Movement near the floor, occlusion from furniture and false alarms are all important parts of the experiment.

## Bill of materials (Fabricate)

The [BOM.csv](BOM.csv) contains the proposed parts and costs in USD. I've kept the individual prices here too, so the budget is easier to follow.

| Part | Qty | Unit cost (USD) | Line total (USD) | Funding | Supplier |
| --- | ---: | ---: | ---: | --- | --- |
| [TI IWR6843ISK-ODS radar](https://www.ti.com/tool/IWR6843ISK-ODS) | 1 | $235.55 | $235.55 | Grant | Texas Instruments |
| [Raspberry Pi 5 Model B 8GB](https://core-electronics.com.au/raspberry-pi-5-model-b-8gb.html) | 1 | $191.25 | $191.25 | Grant | Core Electronics |
| [Raspberry Pi 5 Active Cooler](https://core-electronics.com.au/raspberry-pi-5-active-cooler.html) | 1 | $6.00 | $6.00 | Grant | Core Electronics |
| [Official Raspberry Pi 5 27W USB-C power supply](https://core-electronics.com.au/raspberry-pi-5-power-supply-usb-c-pd-27w-white.html) | 1 | $14.20 | $14.20 | Grant | Core Electronics |
| Shipping, VAT, taxes and contingency | 1 | $36.80 | $36.80 | Grant | Provisional allowance |
| 3D-printed casings (self-supplied) | 1 | $0.00 | $0.00 | Already owned | Self-supplied |
| [Kingston Canvas Select Plus 64GB microSD card](https://www.umart.com.au/product/kingston-canvas-select-plus-64gb-100mb-s-microsd-card-with-adapter-sdcs3-64gb-89541) | 1 | $16.20 | $16.20 | Grant | Umart |
| **Total** | | | **$500.00** | | |

The planned grant-funded total is **US$500.00**. The US$36.80 shipping/tax allowance is a placeholder, not money I've already spent; I'll need to reconcile it against actual receipts. The 3D-printed parts are intended to use existing equipment, and the microSD card is included for boot storage. USB data cables still need checking against what comes with the hardware. The table is a proposed budget, **not a list of purchases already made**.

## What I want to investigate

1. **Radar acquisition:** bring up the TI radar development board, inspect supported tracking demonstrations and capture timestamped point-cloud / track output.
2. **Mechanical design:** model and fabricate a secure radar housing and adjustable mounting bracket, with cable strain relief and unobstructed radar aperture.
3. **Mounting study:** compare overhead and high-wall arrangements, recording sensor height, tilt, tracked region and visibility near the floor.
4. **Activity experiments:** collect data for walking, sitting, bending, kneeling and lying down, as well as safely simulated fall-like transitions.
5. **Prototype classification:** explore interpretable radar-derived features and basic classification; distinguish fall-like events from confounding daily activities.
6. **Evaluation:** report event recall, false-alarm frequency, latency, tracking dropouts and sensitivity to furniture and placement changes.

I don't want to claim detection performance based on synthetic examples. Once I have real data, I'll need to measure missed events, false alarms and response time. Any eventual model evaluation should also separate recording sessions properly — overlapping windows from the same session shouldn't end up on both sides of the train/test split.

## Radar processing software

Before getting to the physical setup, I worked on the software needed to capture the radar's UART stream, replay recorded frames and visualise tracks in 3D. There's also a basic rule-based demonstration for fall-like movement. **It currently runs on offline and synthetic data; that isn't the same as testing the actual sensor and Raspberry Pi together.**

| Path | Role |
| --- | --- |
| `radar/acquisition.py` | Discovers serial ports, optionally sends a TI configuration, and records the raw stream. |
| `radar/packets.py`, `radar/decoder.py` | Define the wire format and decode incremental byte streams into immutable frames. |
| `radar/replay.py` | Produces timestamped frames from indexed captures, bare UART files, or a deterministic synthetic trajectory. |
| `processing/features.py`, `processing/detector.py` | Extract per-track motion and height features and apply the demonstration rules. |
| `visualisation/viewer.py` | Shows the point cloud, track IDs, speeds, height estimates, frame information and event annotations. |
| `tests/` | Tests the UART wire format, recording, replay, features, detector and static rendering offline. |

### Install and run offline

Here's how to try the software without any radar hardware. Use **Python 3.11+**; the example below is for PowerShell in the repository root. On Raspberry Pi OS, use `python3 -m venv .venv` and `source .venv/bin/activate` instead.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python -m pytest -q
python -m radar.cli replay --synthetic
python -m radar.cli view --synthetic
python -m radar.cli view --synthetic --save radar-demo.png
```

The viewer needs a Matplotlib GUI backend. On a machine without a display, set `MPLBACKEND=Agg` and use `--save` instead. In the previously documented Windows/CPython 3.12 offline test, the suite passed using generated UART frames, mocked serial connections and headless rendering. The synthetic sequence contains 60 frames and triggers one demonstration event. **That result shouldn't be mistaken for a real fall-detection trial.**

### Capture and replay

For an eventual live capture, first run `python -m radar.cli ports` to see which serial interfaces are available. The ports and baud rates below are **examples**, not confirmed settings for my board. Each run should use its own folder.

```powershell
python -m radar.cli record recordings/run01 --data-port COM7 --data-baud 921600 --duration 30
python -m radar.cli record recordings/run02 --data-port COM7 --data-baud 921600 --control-port COM6 --control-baud 115200 --config ods.cfg
python -m radar.cli replay recordings/run01
python -m radar.cli view recordings/run01
python -m radar.cli replay recordings/run01/data.bin --frame-period 0.1
```

A little detail that matters: without `--config`, the radar stream needs to be started separately. With `--config`, the recorder waits for TI's `Done` acknowledgement after each command. Ctrl+C closes the host serial connections and finishes writing the index; it doesn't reset the radar firmware.

A capture creates `data.bin` (raw UART bytes) and `index.jsonl` (the recording index). The index stores the UTC start time, port settings, any configuration filename and SHA-256, monotonic read times, offsets and completion status. Frame timing takes a little care: frames inherit the timestamp of the read that completed them, so several frames may share a host timestamp. `--frame-period` uses a known output cadence to space decoded frames evenly, although this **compresses gaps caused by dropped frames**. For a bare UART file without an index, that option is required.

### Check a capture offline

1. Run `python -m radar.cli replay recordings/run01` and check the decoded frame count and any UART diagnostics. Keep `data.bin` and `index.jsonl` together for indexed replay.
2. Save a snapshot with `python -m radar.cli view recordings/run01 --save run01.png`. On Raspberry Pi OS without a desktop, run `MPLBACKEND=Agg python -m radar.cli view recordings/run01 --save run01.png`.
3. If the index is missing or incomplete, replay `data.bin` directly with `--frame-period` set to the configured output interval in seconds. Keep the original capture for troubleshooting.

### What the decoder assumes (and where it can go wrong)

- The decoder uses the 40-byte little-endian frame header and recognises TLVs 1010, 1011, 1012, 1020 and 1021. It bounds packet length, checks TLV boundaries and record sizes, accepts unpadded frames or 32-byte alignment padding, and reports recovery statistics. It records unknown TLV type IDs and skips their payloads. TLV headers are validated as bytes arrive, and a sync pattern within a structurally plausible frame cannot interrupt it. A plausible corrupted length can delay recovery until the size limit for that candidate is reached or replay reaches EOF. At EOF, replay reports truncated candidates and scans for any remaining complete frames. The documented header provides no checksum, so structural checks cannot detect every corrupted byte or resolve every ambiguous stream.
- The [TI UART Format Guide](https://dev.ti.com/tirex/explore/content/radar_toolbox_4_00_00_05/software_docs/Understanding_UART_Data_Output_Format.html) specifies payload-only TLV lengths, 12-byte height records with a 32-bit track ID, and unsigned range and SNR. The [TI Overhead 3D People Tracking Guide](https://dev.ti.com/tirex/explore/content/radar_toolbox_4_00_00_05/source/ti/examples/Industrial_and_Personal_Electronics/People_Tracking/Overhead_3D_People_Tracking/docs/overhead_3d_people_tracking_user_guide.html) describes some of these differently. The parser defaults follow the UART guide and agree with the TI Visualizer parser inspected in a public mirror. `--tlv-length inclusive` selects the documented header-inclusive length convention explicitly.
- Points are converted from spherical coordinates with boresight along +Y. The viewer plots points in sensor coordinates and tracks as delivered by firmware. Verify their alignment for the mounting configuration. Target indices refer to points in the previous frame and are preserved as raw byte IDs, including the firmware's reserved values.
- Recorded-data detection requires `--room-z` after verifying track position, speed and height share a room frame with the floor at Z=0 and +Z pointing up. The rules look for descent, a substantial drop, and sustained low position with little movement. Height helps when available. Missing tracks, duplicate or out-of-order timestamps, non-consecutive frame numbers and observation gaps reset continuity. Frame continuity is checked per subframe with unsigned 32-bit wraparound. Onset requires a minimum descent rate and a cumulative drop within a time window, so the drop threshold does not depend on frame rate. Post-event stillness checks both reported velocity and position-derived speed. Rule thresholds are demonstration values. A future Random Forest can use the `ActivityDetector` interface and the same feature stream.
- Implementation and tests were developed with AI assistance. TI firmware, configuration files and Visualizer source are distributed separately under TI's terms.

### What I'm doing next with the hardware

1. Load an Overhead 3D People Tracking image and matching configuration from TI for the IWR6843ISK-ODS. Identify the UART interfaces, permissions and baud rates on the Raspberry Pi.
2. Capture a short stream and compare frame counts, TLV layouts, track IDs, axes and height with the TI Visualizer. Measure packet loss and confirm whether capture timestamps are adequate for motion features.
3. Verify the coordinate transform for the actual mounting height and tilt. Collect consented, labelled recordings for ordinary activities and carefully controlled fall-like movement. Assess false alarms, latency and missed events before considering a trained classifier.

## CAD, enclosures and wiring

- **[CAD export index and preview images](hardware/cad/CAD_DELIVERABLES.md):** individual enclosure/lid/bracket STEP and STL exports, parametric source and a two-module concept assembly.
- **[Proposed wiring diagram](hardware/wiring/Wiring_Diagram.svg):** radar-to-Pi USB data path, Pi power and unresolved radar power requirements.
- **[Mechanical review and assembly checklist](hardware/MECHANICAL_VERIFICATION.md):** geometry assumptions, inspection steps and outstanding fit, cooling, fastener, RF and mounting questions.

I've modelled the enclosure components and exported STEP/STL concepts so the geometry can be inspected rather than discussed purely in theory. The two-module STEP tracked in the repository uses a **simplified Pi board footprint**, while a larger TI electronics-inclusive assembly is documented [separately](hardware/cad/TI_ELECTRONICS_ASSEMBLY.md) and is **not committed here**. Neither counts as a physical fit test. The mounting bracket is still a separate concept and **must not be used overhead** without a properly designed and tested attachment. Some code, CAD and documentation were developed with AI assistance; the project journal should distinguish that work from my own design decisions and real testing.

## Software and references

- [TI IWR6843ISK-ODS](https://www.ti.com/tool/IWR6843ISK-ODS)
- [TI Radar Toolbox](https://www.ti.com/tool/RADAR-TOOLBOX)
- [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/)

## Safety and privacy

I want to explore privacy-preserving sensing, but that only makes sense if the experiments respect people's privacy too. Any recordings should be consented, collected safely and handled without publishing identifiable data. The prototype is **not** a clinical fall detector and must never be relied upon for emergency assistance.

## License

This repository includes an [MIT License](LICENSE). Review licensing separately for any future hardware design files and research datasets.
