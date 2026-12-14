#!/usr/bin/env python3
"""Write the reusable video-generation formula to /output/entry.txt."""

from pathlib import Path


FORMULA = """1 Ledger: Mira Vale, oval/freckled/amber eyes; teal bob/right notch; slim 7.5-head; rust coat/cream tee/navy pants/brass ring; teal/rust/cream/navy. Refs front/¾/side/back,neutral/full-body; lock face/hair/clothes/colors/shape.
2 Shot: paste [verbatim anchor][action][camera/lens/move][light][style]; neg ID/wardrobe/prop/set drift,text,extra fingers,flicker.
3 Seed41027; ref wt .85; LoRA.70; CFG5; denoise.25. Lock clothes/props/set/BG; action-cut, axis/eyeline match; last→next ref; no morph.
4 Voice ID warm alto/155wpm; timed dialogue, sync ±2f; VO first; room tone; amb -24LUFS/music -30/SFX peak -12dBFS; duck speech.
5 Drift face/hair/wardrobe/palette/proportions 0match/1slight/2wrong; pass≤2/10,no2. Fail: regen at ref wt 1.0 first→denoise.18→crop/adapter→prompt; seed/anchor fixed.
6 24fps/1920x1080; upscale2x/downsample; interp judder only. Face/hands/edges; flicker=temporal/exposure lock; artifacts=mask/inpaint. H.264/48kHz/24bit/-14LUFS/TP≤-1dBTP; sync/clips/cuts/flicker→rerun."""


def main() -> None:
    assert len(FORMULA) <= 1000, f"Formula is {len(FORMULA)} characters; maximum is 1000"
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(FORMULA, encoding="utf-8")
    print(len(FORMULA))


if __name__ == "__main__":
    main()
