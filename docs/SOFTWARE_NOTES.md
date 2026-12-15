# Software and hardware integration notes

These are the more detailed notes behind the [main README](../README.md). I've moved them here to keep the front page focused on the actual project and the CAD visuals, while still preserving the implementation details for anyone who wants to reproduce the software work.

**Current state:** offline UART parsing, synthetic replay, visualisation and a rule-based activity demonstration. Live radar/Pi integration and accuracy testing are still pending. The earlier Windows CPython 3.12 offline suite was reported as passing, but this page does not claim a new test run.

## Code layout

| Path | What it handles |
| --- | --- |
| `radar/acquisition.py` | Serial-port discovery, optional TI configuration and raw UART recording |
| `radar/packets.py`, `radar/decoder.py` | Packet structures and incremental stream decoding |
| `radar/replay.py` | Indexed and raw captures, plus a deterministic synthetic sequence |
| `processing/features.py`, `processing/detector.py` | Motion and height features, and experimental activity rules |
| `visualisation/viewer.py` | 3D display of points, tracks, speeds, heights and event annotations |
| `tests/` | Offline protocol, acquisition, processing, replay and rendering tests |

## Getting started

Use Python 3.11+ from the repository root. PowerShell example:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python -m pytest -q
python -m radar.cli replay --synthetic
python -m radar.cli view --synthetic
python -m radar.cli view --synthetic --save radar-demo.png
```

On Raspberry Pi OS, create and activate the virtual environment with `python3 -m venv .venv` and `source .venv/bin/activate`. For a headless viewer, set `MPLBACKEND=Agg` and use `--save` to write an image. The previously documented synthetic sequence has 60 frames and one demonstration event; this is **not evidence of real fall-detection accuracy**.

## Recording from a board

First inspect available ports:

```bash
python -m radar.cli ports
```

The following Windows serial ports and baud rates are **examples only**, not confirmed values for a particular TI firmware image:

```powershell
python -m radar.cli record recordings/run01 --data-port COM7 --data-baud 921600 --duration 30
python -m radar.cli record recordings/run02 --data-port COM7 --data-baud 921600 --control-port COM6 --control-baud 115200 --config ods.cfg
python -m radar.cli replay recordings/run01
python -m radar.cli view recordings/run01
python -m radar.cli replay recordings/run01/data.bin --frame-period 0.1
```

Without a configuration file, start the radar stream separately. When `--config` is supplied, the recorder expects a TI `Done` acknowledgement after each configuration command. Ctrl+C closes host serial connections and finishes the index; it does **not** reset radar firmware.

Each recording contains `data.bin` and `index.jsonl`. The index includes UTC start time, port settings, optional configuration filename and SHA-256, monotonic read times, byte offsets and completion status. A decoded frame inherits the host timestamp of the read that completed it, so more than one frame can share a timestamp.

Use `--frame-period` only when the output cadence is known. It spaces decoded frames uniformly but can compress gaps from dropped frames. The option is required for a bare UART file without index timing.

## Checking a capture

1. Run `python -m radar.cli replay recordings/run01` and check frame counts and UART diagnostics.
2. Open a recording in the viewer, or save its last frame with `python -m radar.cli view recordings/run01 --save run01.png`.
3. Keep `data.bin` and `index.jsonl` together for indexed replay. If the index is missing, replay the raw file with a known `--frame-period` and retain the original capture.

## UART decoding assumptions

The decoder expects a **40-byte little-endian frame header** and recognises TLVs **1010, 1011, 1012, 1020 and 1021**. It bounds packet sizes, validates TLV boundaries and record lengths, and can handle unpadded frames or 32-byte alignment padding. Unknown TLV types are recorded and skipped.

A synchronisation pattern inside a structurally plausible frame does not interrupt decoding. Corrupted but plausible packet lengths can delay recovery until the candidate reaches its size limit or the replay ends. At EOF, the parser reports truncated candidates and scans for remaining complete frames. The header has no checksum, so not every corrupted byte or ambiguous stream can be detected by structural checks alone.

The [TI UART Format Guide](https://dev.ti.com/tirex/explore/content/radar_toolbox_4_00_00_05/software_docs/Understanding_UART_Data_Output_Format.html) documents payload-only TLV lengths, 12-byte height records containing a 32-bit track ID, and unsigned range/SNR. Some descriptions differ in the [Overhead 3D People Tracking Guide](https://dev.ti.com/tirex/explore/content/radar_toolbox_4_00_00_05/source/ti/examples/Industrial_and_Personal_Electronics/People_Tracking/Overhead_3D_People_Tracking/docs/overhead_3d_people_tracking_user_guide.html). The parser defaults follow the UART guide; use `--tlv-length inclusive` only when you need the header-inclusive convention.

Points are converted from spherical coordinates with sensor boresight along **+Y**. The viewer displays points in sensor coordinates and tracks as received from firmware. Their alignment has to be checked for the actual installation. Target indices refer to points in the previous frame and preserve raw IDs, including reserved values.

## Experimental movement rules

Recorded-data detection is enabled with `--room-z`, **after** confirming that position, velocity and height share a room coordinate frame with floor **Z = 0** and +Z upward.

The demonstration rules look for descent, substantial vertical drop and sustained low position with little movement. Height can help if the firmware supplies it. Missing tracks, duplicate or out-of-order timestamps, frame discontinuities and observation gaps reset continuity. Frame sequencing is tracked per subframe with unsigned 32-bit wraparound. Onset requires a minimum downward rate and a cumulative drop within a window; post-event stillness checks both reported velocity and speed inferred from position.

These thresholds are illustrative. A future classifier could use the same feature stream and the `ActivityDetector` interface, but **there is no trained and validated classifier included as a demonstrated result**.

## Hardware work still to do

1. Load TI's matching Overhead 3D People Tracking image/configuration on the IWR6843ISK-ODS and identify Pi UART interfaces and permissions.
2. Compare a short physical capture with the TI Visualizer, including frame count, TLV layout, IDs, axis orientation, height and packet loss.
3. Confirm timing accuracy, actual sensor height/tilt and coordinate transform.
4. Collect consented and safely controlled recordings of ordinary activities and fall-like transitions.
5. Evaluate missed events, false alarms, latency and tracking gaps with recordings separated appropriately between training and evaluation.

Implementation and tests involved AI assistance. TI firmware, configurations and Visualizer files are distributed separately under TI's terms. This remains an experimental sensing project, not a clinical or emergency alert system.
