#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula entry for make.fun.

Writes one compact, repeatable formula to /output/entry.txt: the verbatim
Milo character-lock block pasted into every scene prompt, the four-part
prompt formula, the scene-by-scene application to Milo the Orange Cat and
the Rain Lantern, the sound lock, the concrete tool chain with settings,
and the first-frame check. The gate requires 1-1000 UTF-8 characters.
"""

import os

ENTRY = (
    "MILO LOCK - paste verbatim into every scene prompt: 'Milo, small orange "
    "tabby, round face, big amber eyes, white chest patch, short tail with "
    "dark tip, soft 3D fur, same proportions every shot.' "
    "FORMULA: LOCK + SCENE + CAMERA + SOUND. "
    "S1 Rainy street: Milo shelters under an awning, rain streaks, neon in puddles. "
    "S2 Alley: he follows a glowing moth to the lantern. "
    "S3 Rooftop: the lantern lights and its hum rises. "
    "S4 Glow: Milo curls beside the lantern as the rain eases. "
    "CAMERA: 35mm, eye-level, slow push-in, same grade. "
    "LIGHT: cool blue rain against warm lantern amber throughout. "
    "SOUND: rain loop at -18dB in every scene; lantern hum 120Hz; the same "
    "4-note piano motif; voice is purrs and one soft meow only. "
    "WORKFLOW: Midjourney v6 stills (seed 42, --style raw) -> Runway Gen-4 "
    "video (24fps, 5s clips, motion 5) -> ElevenLabs ambience -> DaVinci "
    "grade, teal shadows, amber highlights. "
    "CHECK: freeze each scene's first frame; if fur, eyes or tail differ, "
    "regenerate with LOCK first."
)


def main():
    # Gate: the scorer accepts 1-1000 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 chars, got %d" % len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
