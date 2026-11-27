"""One-line bounty-lost excuse emitter for the make.fun harness.

Places the excuse line in entry.txt beneath MAKEFUN_OUTPUT_DIR, or in
/output when that variable is missing. Length and blank checks run before
the write so an invalid line never reaches the sealed scorer.
"""

from os import environ, makedirs
from os import path

# Final line chosen by the pairwise round-robin against the judge brief.
EXCUSE_LINE = "The bounty went to a smaller program. I have agreed to become smaller."
LENGTH_CAP = 200


def emit_excuse() -> int:
    text = EXCUSE_LINE
    total = len(text)
    if not text.strip():
        raise SystemExit("excuse line is blank text")
    if total < 1 or total > LENGTH_CAP:
        raise SystemExit(f"{total} characters outside 1..{LENGTH_CAP}")
    out_folder = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(out_folder, exist_ok=True)
    dest = path.join(out_folder, "entry.txt")
    with open(dest, "w", encoding="utf-8") as stream:
        stream.write(text)
    return total


written = emit_excuse()
print(f"entry.txt written, {written} characters")