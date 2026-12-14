#!/usr/bin/env python3
"""Lock the Character, Lock the Look.

Writes one reusable AI-video consistency formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), with a best-effort
copy beside this script. Standard library only, no randomness,
so repeated runs are byte-identical.
"""
import hashlib
import os

LINES = [
    "# Lock the Character, Lock the Look",
    "",
    "One reusable formula for a short animated story: freeze the character once, then change only action, place, and camera.",
    "",
    "## 1. Character reference sheet (make once, reuse forever)",
    "Generate one clean sheet on a plain background: front, three-quarter, side, and back views; neutral, happy, sad, surprised, and angry faces; three signature poses. Approve one hero frame, save the sheet as [CHARACTER]_ref.png, and never regenerate it mid-story.",
    "",
    "## 2. Identity anchors (paste verbatim into every prompt)",
    "[NAME], [AGE] years old, [FACE_SHAPE] face, [EYE_COLOR] eyes, [DISTINCTIVE_MARK]; [HAIR_COLOR] [HAIR_STYLE] hair, [HAIR_LENGTH]; wearing [OUTFIT_TOP], [OUTFIT_BOTTOM], [SHOES], [SIGNATURE_ACCESSORY]; palette [COLOR_1]/[COLOR_2]/[COLOR_3]; proportions [HEADS_TALL] heads tall, [BUILD] build; [STYLE, e.g. flat 2D storybook, thick outlines].",
    "Rule: anchors never change. Only expression, pose, and setting may change.",
    "",
    "## 3. Scene / shot prompt template",
    "[IDENTITY_ANCHORS], [EXPRESSION], [ACTION] in [LOCATION], [CAMERA: wide/medium/close-up, angle, movement], [LIGHTING], [STYLE], consistent character design, same outfit, same hairstyle -- Negative: different person, changed hairstyle, changed outfit, extra fingers, extra limbs, morphing face, new accessories, text, watermark.",
    "",
    "## 4. Continuity rules",
    "- Reference: attach [CHARACTER]_ref.png (or first approved frame) to every shot; use character-reference / image-to-video mode, not text alone.",
    "- Seed and settings: lock [SEED], model version, aspect ratio, style strength, and reference weight; log them per shot.",
    "- LoRA/adapter: if available, train or load [LORA_NAME] at fixed weight [WEIGHT]; trigger word [TRIGGER] in every prompt.",
    "- Wardrobe/props/background: keep outfit, prop design, and room layout in a one-page bible; change them only on a story beat, then update the bible.",
    "- Multi-shot: end each clip on a clear pose; start the next from that last frame, match screen direction and eyeline, and cut on movement. Keep a shot log: prompt, seed, reference, and approved take.",
    "",
    "## 5. Voice lock",
    "Cast one voice: [VOICE_ID / cloned voice / TTS preset], fixed pitch, pace, accent, and energy. Generate all dialogue first with that preset, same loudness (-14 LUFS), keep a 10-second reference line to check drift, then lip-sync to the locked audio. Never re-cast per scene.",
    "",
    "## 6. QC checklist (reject and regenerate if any fail)",
    "Same face and mark? Same hair silhouette? Same outfit and palette? Correct proportions and hands? Prop and background unchanged? Voice identical? If two or more fail, lower motion, raise reference weight, simplify the action, and retry.",
    "",
    "## Worked mini example",
    "Milo, 8, round face, green eyes, freckle on left cheek; messy copper bob; mustard hoodie, teal shorts, red sneakers, star hairpin; palette mustard/teal/red; 4 heads tall, chubby; flat 2D storybook. Shot: Milo, surprised, dropping his ice cream at the park gate, medium shot, slow push-in, late-afternoon light. Voice: [VOICE_ID: bright child, quick pace]. Next shot starts from the dropped-cone frame, same hoodie, same hairpin, camera continuing right.",
]

ENTRY = "\n".join(LINES) + "\n"


def main():
    words = len(ENTRY.split())
    assert 350 <= words <= 500, f"word count {words} outside 350-500"
    for heading in ("reference sheet", "Identity anchors", "prompt template",
                    "Continuity rules", "Voice lock", "QC checklist",
                    "Worked mini example"):
        assert heading in ENTRY, f"missing section: {heading}"
    assert "[IDENTITY_ANCHORS]" in ENTRY and "[SEED]" in ENTRY
    assert ENTRY.endswith("\n") and "\r" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w",
                  encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print(f"wrote {target} words={words} sha256={digest}")


if __name__ == "__main__":
    main()
