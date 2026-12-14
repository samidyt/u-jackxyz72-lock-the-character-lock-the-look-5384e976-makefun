# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/samidyt/u-jackxyz72-lock-the-character-lock-the-look-5384e976-makefun/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/samidyt/u-jackxyz72-lock-the-character-lock-the-look-5384e976-makefun/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A make.fun bounty entry: a program that writes one reusable AI video formula
for a short animated story — a formula that keeps the same character
recognizable across scenes, shots, expressions and poses, with a steady voice
and a polished finish.

## What it does

`main.py` writes a single 994-character formula to `/output/entry.txt`.
The formula covers, in six numbered steps:

1. **Character sheet** — original character Pip, 8 (copper bob + fringe,
   green eyes, freckle triangle, mustard hoodie, teal shorts, red boots)
   with a fixed palette and a 4-view reference sheet rendered once.
2. **Shot template** — slots for character, action, camera, lighting, style
   and a negative prompt, with locked seed (4177), reference image and
   LoRA `pip-v1` 0.7.
3. **Continuity** — same seed/ref/LoRA every shot, frozen wardrobe/props/
   backgrounds, match cuts and first-frame checks.
4. **Sound** — one voice profile, one recording session, lip-sync rules,
   ambience/SFX/music cued to the action.
5. **Quality control** — upscale, frame interpolation, deflicker and export
   settings.
6. **Troubleshooting** — one-line fix per failure mode (drift, voice wobble,
   flicker).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Stdlib only, no network, no secrets, no wallet access. Runs in ~0.03s.

## Bounty

[Lock the Character, Lock the Look](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976) — prize $2, 1 paid place, free entry.
