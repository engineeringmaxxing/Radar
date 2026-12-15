"""Lightweight file-integrity check; not a solid-geometry or physical-fit validation."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import sys

EXPECTED_SIZE = 73_599_244
EXPECTED_SHA256 = "ceb84f8f75b90a1d173ccd15512137e0ea8389c8f88389bd939697c15bc4957a"
REQUIRED_MARKERS = (
    b"ISO-10303-21;",
    b"HearthSense_Radar_TiBoard_Assembly_V02",
    b"TI_RevC_Board_Manufacturer_Reference",
)


def verify(path: Path) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"File not found: {path}"]
    digest = hashlib.sha256()
    markers_seen: set[bytes] = set()
    # A rolling carry allows product names to straddle chunk boundaries.
    carry = b""
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
            window = carry + chunk
            markers_seen.update(m for m in REQUIRED_MARKERS if m in window)
            carry = window[-128:]
    if path.stat().st_size != EXPECTED_SIZE:
        errors.append(f"Unexpected size: {path.stat().st_size} bytes")
    if digest.hexdigest() != EXPECTED_SHA256:
        errors.append(f"SHA-256 mismatch: {digest.hexdigest()}")
    missing = [m.decode() for m in REQUIRED_MARKERS if m not in markers_seen]
    if missing:
        errors.append(f"Missing STEP identifiers: {missing}")
    with path.open("rb") as source:
        source.seek(max(0, path.stat().st_size - 4096))
        if b"END-ISO-10303-21;" not in source.read():
            errors.append("Missing STEP end marker")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step_file", type=Path)
    args = parser.parse_args()
    problems = verify(args.step_file)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(1)
    print("Integrity check passed; NOT a geometry, fit or safety validation.")
