"""Check the STEP AP214 solid-model format of CAD deliverables."""

import argparse
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[2]
SCHEMA = re.compile(
    rb"FILE_SCHEMA\s*\(\s*\(\s*'AUTOMOTIVE_DESIGN(?:\s+\{[^']*\})?'\s*\)\s*\)\s*;"
)
SOLID = re.compile(rb"(?m)^\s*#\d+\s*=\s*(?:MANIFOLD_SOLID_BREP|BREP_WITH_VOIDS)\s*\(")
FACE = re.compile(rb"(?m)^\s*#\d+\s*=\s*ADVANCED_FACE\s*\(")
FACETED = re.compile(rb"(?m)^\s*#\d+\s*=\s*(?:FACETED_BREP|TRIANGULATED_FACE_SET|TESSELLATED_SOLID)\s*\(")


def tracked_steps():
    paths = subprocess.check_output(
        ["git", "ls-files", "-z", "--", "hardware/cad"], cwd=ROOT
    ).decode().split("\0")
    return [ROOT / path for path in paths if Path(path).suffix.lower() in {".step", ".stp"}]


def check_step(path):
    contents = path.read_bytes().strip().upper()
    header, data_marker, body = contents.partition(b"DATA;")
    if not contents.startswith(b"ISO-10303-21;") or not contents.endswith(b"END-ISO-10303-21;"):
        return "expected a complete ISO 10303-21 STEP file"
    if not data_marker or not SCHEMA.search(header):
        return "expected the STEP AP214 AUTOMOTIVE_DESIGN schema"
    if not SOLID.search(body) or not FACE.search(body) or FACETED.search(body):
        return "expected solid B-rep geometry with advanced faces"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="files to check instead of tracked CAD exports")
    paths = parser.parse_args().files or tracked_steps()
    if not paths:
        parser.exit(1, "No STEP files found.\n")
    failed = False
    for path in paths:
        try:
            problem = check_step(path)
        except OSError as error:
            problem = str(error)
        if problem:
            print(f"{path}: {problem}")
            failed = True
    if failed:
        return 1
    print(f"Verified STEP AP214 solid-model format in {len(paths)} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
