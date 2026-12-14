#!/usr/bin/env python3
"""Lock the Character, Lock the Look: write the locked-character formula."""
import os

TEXT = """LOCK (paste verbatim): Pip, 9yo fox courier, round amber face #E8A33D, cream muzzle #FFF3D6, backwards teal cap #0E7C7B, coral scarf #FF6B57, navy satchel #1D3557 left hip, head:body 1:2.5, 3 freckles/cheek.
1 SHEET: front/side/back, 6 expressions, 4 poses on white=REF.png. LoRA (15 crops) or IP-Adapter 0.75+face ref; seed 4217 fixed.
2 SHOT: "[LOCK]+[1 action]+[place], 35mm eye-level, soft window light, flat 2D storybook, clean outline; negative: extra fingers, new outfit, text, morph." 3-5s, 24fps, 9:16.
3 CONTINUITY: REF+last frame seeds next shot; accessories/props/background plate unchanged; cut on movement, match eyeline. Reroll on any palette/freckle/accessory drift.
4 SOUND: record lines first, one voice (bright child +2st, 150wpm), -14 LUFS, viseme lip-sync, room tone+marimba, SFX only for visible actions.
5 QC: frame-vs-sheet check; deflicker, stabilize, upscale 2x, interpolate 24fps; H.264 1080x1920+captions. Fail 2x: simplify action, lock camera, regen from REF."""


def validate(text):
    """Guard the gate: UTF-8 text of 1-1000 chars, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry text must be str")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1-1000")
    if not text.strip():
        raise ValueError("entry text is only whitespace")
    if len(text) != 988:
        raise ValueError(f"locked formula drifted: {len(text)} != 988 chars")
    for anchor in ("Pip", "#E8A33D", "REF.png", "viseme lip-sync", "regen from REF"):
        if anchor not in text:
            raise ValueError(f"missing identity anchor: {anchor}")
    text.encode("utf-8")  # must encode cleanly
    return text


def main():
    validate(TEXT)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(TEXT)


if __name__ == "__main__":
    main()
