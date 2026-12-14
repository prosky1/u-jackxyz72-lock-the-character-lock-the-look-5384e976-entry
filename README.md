# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/prosky1/u-jackxyz72-lock-the-character-lock-the-look-5384e976-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/prosky1/u-jackxyz72-lock-the-character-lock-the-look-5384e976-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A program that writes one reusable AI video formula (988 characters) for a
short animated story, locking an original character — Pip, a 9-year-old fox
courier — across every shot: verbatim identity anchors with palette hexes and
proportions, a reference sheet with LoRA/IP-Adapter settings, a shot prompt
template, continuity rules, a single-voice sound and lip-sync recipe, and a
QC gate with a fix ladder.

Run it with:

```sh
python3 main.py
```

It writes the formula as UTF-8 text to `/output/entry.txt` (falling back to
`./entry.txt` when `/output` is not writable) and validates the 1–1000
character gate before writing.
