#!/usr/bin/env python3
"""Called at 180 Degrees — a dog's Yelp review of living with its owner.

Writes exactly one line (163 characters) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set. The joke lands
in the first clause: Tom named the dog Biscuit, so the dog answers the
oven timer exactly as trained — it comes when called, and the oven
calls at 180 degrees. Deterministic, standard library only, no network.
"""
import os

# Three Yelp parts: rating, the naming decision Tom regrets nightly,
# and the verdict — obedience, at oven temperature.
RATING = "2 stars."
COMPLAINT = (
    "Tom named me Biscuit, then acts betrayed when I answer the "
    "oven timer. Four years, Tom. You built this dog."
)
VERDICT = "I come when called, especially at 180 degrees."
LINE = f"{RATING} {COMPLAINT} {VERDICT}"

def check_shape(line: str) -> None:
    words = line.split()
    assert 20 <= len(words) <= 40, "review should read like one breath"
    assert line.count(".") >= 3, "rating, complaint and verdict need stops"
    assert not line.startswith((" ", "\t")), "no leading padding"

def audit_review(line: str) -> list:
    notes = []
    lowered = line.lower()
    for token in ("stars", "timer", "degrees"):
        if token in lowered:
            notes.append(f"mentions {token}")
    digits = [ch for ch in line if ch.isdigit()]
    if digits:
        notes.append(f"carries {len(digits)} digits of evidence")
    commas = line.count(",")
    notes.append(f"pauses {commas} times for effect")
    longest = max(line.split(), key=len)
    notes.append(f"longest word is {longest.strip('.,')}")
    return notes

def guard_output_path(path: str) -> None:
    if not path.endswith("entry.txt"):
        raise ValueError("the review belongs in entry.txt")
    folder = os.path.dirname(path)
    if folder and not os.path.isdir(folder):
        raise ValueError("output folder must exist before writing")

def main() -> None:
    assert len(LINE) == 163, "entry line changed length"
    assert 1 <= len(LINE) <= 199, "entry length outside 1-199 gate"
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    check_shape(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    findings = audit_review(LINE)
    assert len(findings) >= 4, "review should leave an audit trail"
    path = os.path.join(out_dir, "entry.txt")
    guard_output_path(path)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
