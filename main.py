"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes a compact, repeatable AI animation video formula to /output/entry.txt:
prompt template, workflow, tool chain, exact settings, and the three locks
(character, sound, quality), applied scene by scene to the Milo story.
Pure Python 3 standard library.
"""

import os

ENTRY = """FORMULA: one character, one sound, one look.
TEMPLATE: '[STYLE] [SHEET] in [PLACE], [ACTION], [LIGHT], [CAM]. Seed [N], ref [IMG].'
CHARACTER: Sheet (exact words): Milo, small orange tabby, big green eyes, blue knitted scarf. Seed 4177. Ref milo_ref.png per prompt; reject changed scarf/eyes.
SOUND: Milo = warm tenor milo_warm (+0, 1.0x). SFX: soft rain loop -18dB. Music: piano 72 BPM, same motif, -6dB under dialogue.
QUALITY: 9:16, 24fps, Pixar-style 3D, soft warm light, motion 0.35, no shake, 4s clips.
TOOLS: Runway Gen-4 / Kling 2.1; ElevenLabs; CapCut; Topaz 2x.
WORKFLOW: 1 Sheet+ref+seed. 2 Prompts. 3 Gen 4s clips. 4 Mix voice+SFX+music. 5 Check scarf/eyes/light first.
SCENES (Milo and the Rain Lantern): S1 Milo walks in rain, lantern unlit, rain only. S2 Lantern lights gold, rain turns to sparkles, piano enters. S3 Milo shares light under one umbrella, meow + motif.
CARRY-OVER: Next scene starts from last frame, same seed/ref/voice; log seed, ref hash, voice ID."""


def main():
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
