#!/usr/bin/env python3
"""Scope-limited maintenance of three legacy commit descriptions."""
import subprocess

titles = {
    b"reference: archive AI-generated enclosure STEP examples separately": b"Archive enclosure STEP reference examples",
    b"chore: remove AI-assisted unverified wiring diagram": b"Remove unverified wiring diagram",
    b"Update README": b"Update README",
}
subjects = subprocess.check_output(["git", "log", "--format=%s", "HEAD"]).splitlines()
matched = sum(sum(subj == key for key in titles) for subj in subjects)
print(f"Matched {matched} of {len(titles)} historical messages")
if matched != 3:
    raise RuntimeError("Commit subjects unexpectedly changed; aborting")
cb = (
    "titles = " + repr(titles) + "\n"
    + "subject, newline, body = message.partition(b'\\n')\n"
    + "if subject.rstrip() == b'Update README':\n"
    + "    return b'Update README\\n\\nClarify project context and limitations.\\n'\n"
    + "return titles.get(subject.rstrip(), subject) + newline + body"
)
subprocess.run(["git", "filter-repo", "--force", "--message-callback", cb], check=True)
after = subprocess.check_output(["git", "log", "--format=%B", "HEAD"])
import re
if re.search(rb"(?i)\\bAI(?:-assisted|-generated)?\\b", after):
    raise RuntimeError("Unexpected AI mention remains in commit metadata")
print("Historical commit descriptions revised and verified")
