"""Pitch a Game in One Line.

Writes a one-line game pitch (local judge winner) to /output/entry.txt.
"""
import os

PITCH = (
    "ECHO THIEF: steal sounds from a silent city to rebuild your own "
    "voice, one stolen laugh at a time."
)


def write_pitch() -> None:
    if not PITCH.strip():
        raise ValueError("pitch must not be blank")
    if len(PITCH) > 140:
        raise ValueError("pitch exceeds 140 characters")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PITCH)


if __name__ == "__main__":
    write_pitch()
