#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula (make.fun program/v1).

Deterministic, stdlib-only, no network, no clock, no randomness.
Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt (default:
./output/entry.txt) as UTF-8 with no trailing newline, mode 0644.

Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 1000 characters, not only white space.
"""

import os

FORMULA = (
    "MILO LOCK - paste verbatim every shot. "
    "CAT: Milo, small orange tabby, 3 dark forehead stripes, cream belly/chest, "
    "amber eyes, pink nose, faded red scarf, eye-level "
    "50mm, 4:3 body. "
    "SOUND: rain bed -18dB always; lantern hum 220Hz -24dB; no music; "
    "Milo meows only on cue. "
    "LOOK: teal-blue night, amber lantern key light, 24fps, 1280x720, "
    "seed 7701 fixed, CFG 7, 28 steps. "
    "TEMPLATE: [CAT] + [SCENE] + [ACTION, one line] + [SOUND] + [LOOK]. "
    "NEG: no extra cats, no text, no drift. "
    "SCENES: 1 rainy street, Milo shakes rain off, lantern lights; "
    "2 alley, follows the glow, hum rises; 3 puddle reflection, ears up; "
    "4 doorstep, paw on lantern, glow warms fur; 5 rooftops, rain eases, "
    "hum steady; 6 dawn, lantern glow shared, Milo sleeps curled beside it. "
    "WORKFLOW: storyboard > keyframe still (Flux, seed 7701) > img2vid "
    "(Kling 1.6, 5s, CFG 7) > voice (ElevenLabs whisper) > cut "
    "(DaVinci, -14 LUFS) > QC: cat-check every cut; reject any "
    "stripe/eye/scarf change. "
    "SERIES: same CAT/SOUND/LOOK, new SCENE only."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = FORMULA.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
