#!/usr/bin/env python3
"""Lock the Character, Lock the Look - make.fun bounty entry.

Writes one reusable AI video formula (<=1000 chars) to /output/entry.txt.
Original character: Pip, 8, from the short "Pip & the Lantern Fox".
Stdlib only; no network, no secrets, no wallet access.
"""

import os

ENTRY = (
    "LOCKED-LOOK FORMULA: 'Pip & the Lantern Fox' (60s, 6x10s).\n"
    "1 SHEET: Pip, 8, round face, copper bob+fringe, green eyes, freckle triangle "
    "L cheek, mustard hoodie, teal shorts, red boots; palette "
    "#E8A33D/#2E7D6B/#C0392B. Render sheet (4 views, 6 expressions) once; "
    "paste it, never retype.\n"
    "2 SHOT: '[sheet]+[action]+[camera: low close-up]+[light: warm dusk]+"
    "[style: soft 2D cel]+NEG: extra limbs, new hair/outfit, text'. "
    "Seed 4177, ref on, LoRA pip-v1 0.7.\n"
    "3 FLOW: same seed+ref+LoRA every shot; wardrobe/props/bg frozen per scene; "
    "match-cut on action, 6f dissolve; first frame = prev last frame.\n"
    "4 SOUND: voice 'Pip: bright, 220Hz, warm, slow'; all lines one session, "
    "-14 LUFS; lip-sync: phonemes, 12fps mouths; ambience -24dB, SFX on beats, "
    "music at turns only.\n"
    "5 QC: upscale 2x, RIFE 24>30, deflicker, hands/eyes first; export 1080p "
    "H.264 12M, AAC 192k.\n"
    "6 FIX: drift? re-paste sheet+seed. Voice wobbles? re-record, no pitch-shift. "
    "Flicker? lock exposure, deflicker. Still off? reshoot that shot."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} outside 1-1000 chars")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    text.encode("utf-8")  # gate requires UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read back what was written and confirm it is exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("read-back mismatch: /output/entry.txt != ENTRY")
    if not (1 <= len(written) <= 1000):
        raise SystemExit(f"read-back length {len(written)} outside 1-1000 chars")
    print(f"wrote /output/entry.txt ({len(text)} chars, read-back verified)")


if __name__ == "__main__":
    main()
