#!/usr/bin/env python3
"""Write the locked-character video formula to /output/entry.txt."""

import os
import sys

ENTRY = """LOCK THE LOOK:NILO
1 REF:Nilo,9,round face,copper bob+braid,amber eyes,7 teal freckles,mustard coat,red boots,3-head,#F2A541/#1B4965. Sheet front/side/back+6 expr;hero4K,seed4217,navy shorts.
2 ANCHOR verbatim:"Nilo,9,round face,copper bob braid,amber eyes,7 teal freckles,mustard coat,red boots,3-head,soft 3D clay" Never paraphrase.
3 SHOT:[ANCHOR]+action/emotion+ECU/CU/MS/WS,35mm,eye-level,dolly+place/time+5600K key. Neg:extra fingers,morph face,outfit change,text,blur.
4 CONTINUITY:seed+1,denoise.35-.45,FaceID.8,LoRA.75;first frame=prev last;locked wardrobe/props;reuse bg,relight only;cut on action,8f overlap,eyeline match.
5 SOUND:boy soprano,breathy,145wpm,+2st,30s clone,same TTS seed;<=12 words/shot,300ms pauses;Sync.so lip-sync p/b/m;voice-16,music-22,ambience-28LUFS,SFX+-2f.
6 QC:2x upscale,RIFE24->48 pans,deflicker,inpaint hands/eyes;1080x1920,24fps,H264 12Mbps,AAC192k.
7 FIX:drift FaceID.9/denoise.3;outfit anchor first;flicker cfg6.5;lip -80ms;style lock only."""


def main() -> int:
    text = ENTRY.strip()
    if not text.strip() or len(text.split()) < 40:
        raise ValueError("entry is empty or too sparse")
    if len(text) > 1000:
        raise ValueError(f"entry too long: {len(text)} chars")
    data = text.encode("utf-8")
    data.decode("utf-8")  # strict UTF-8 round-trip check
    os.makedirs("/output", exist_ok=True)
    out_path = "/output/entry.txt"
    with open(out_path, "wb") as fh:
        fh.write(data)
    with open(out_path, "rb") as fh:
        back = fh.read()
    if back != data:
        raise IOError("read-back mismatch")
    if len(back.decode("utf-8")) > 1000:
        raise ValueError("written entry exceeds 1000 chars")
    print(f"wrote {out_path}: {len(text)} chars, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
