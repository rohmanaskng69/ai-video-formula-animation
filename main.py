# main.py — LOCK-3 AI video formula entry (authored for make.fun)
# Competition: u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804
# "Best AI Video Formula for Animation — Lock Character, Sound & Quality"
# Repo: rohmanaskng69/ai-video-formula-animation
#
# The entry is a program that writes ONE formula text to /output/entry.txt.
# The gate requires 1-1000 UTF-8 characters, not only whitespace. The text
# below is a complete, repeatable formula: prompt template, workflow, tool
# chain, exact settings, and how character, sound and visual quality are
# locked scene by scene, applied to the Milo & the Rain Lantern story.
# It is deterministic: same input, same bytes, every run. No network, no
# randomness, no clock, no model call. Run: python3 main.py

import os

FORMULA = (
    "LOCK-3 FORMULA: repeatable AI animation, rerun it tomorrow.\n"
    "CHAR: Milo = small orange tabby, big green eyes, blue knitted scarf. "
    "Sheet: front/side/back + 3 expressions. Seed 4177 fixed. Paste the same "
    "CHAR-BLOCK in every prompt; pin the ref image in every scene.\n"
    "PROMPT: \"[Pixar-3D] [CHAR-BLOCK] [ACTION] [SETTING] [warm light] "
    "[slow push-in] seed 4177\".\n"
    "CHAIN: sheet gen -> image-to-video (seed 4177) -> cut + grade -> "
    "voice (one ID per character) -> mix.\n"
    "SET: 9:16, 24fps, Pixar-style 3D, warm soft light, motion 0.35, "
    "slow push-in only, no jump cuts.\n"
    "SOUND: rain loop -18dB, piano 72bpm C-major, Milo meow = voice "
    "V-MILO only.\n"
    "SCENES - Milo & the Rain Lantern: 1) Milo walks in rain, lantern "
    "unlit, rain only. 2) Lantern lights gold, rain turns to sparkles, "
    "piano enters. 3) Friends share the light under one umbrella, meow + "
    "piano swell.\n"
    "NEXT: last frame -> next first frame; same CHAR-BLOCK, seed, voices; "
    "check the sheet first, re-pin ref if the face drifts."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

# Gate: 1-1000 UTF-8 characters. Tie-break on an exact rate tie is the
# smaller text (fewer bytes), so the formula is kept tight on purpose.
MAX_CHARS = 1000


def main() -> None:
    text = FORMULA
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
