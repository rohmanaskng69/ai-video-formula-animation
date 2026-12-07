# LOCK-3 — Best AI Video Formula for Animation

A compact, repeatable formula for AI animation video. Another creator can
follow it tomorrow and get the same character, the same sound and the same
look in every scene. The graded entry text is the 964-character version
that `main.py` writes to `/output/entry.txt`; this document is the same
formula, expanded so every choice is checkable.

## 1. The character lock

**Character sheet first, video second.** Before any scene is generated,
make one sheet for Milo: front, side and back views, plus three
expressions (curious, delighted, warm). The sheet is the single source of
truth for the character.

- **Fixed description (CHAR-BLOCK), pasted verbatim in every prompt:**
  `small orange tabby cat, big green eyes, blue knitted scarf`.
- **Fixed seed: 4177.** Same seed in every generation, every scene.
- **Reference image pinned in every scene.** The sheet's front view is
  attached as the reference image for each image-to-video call. Never
  re-describe Milo from memory — always paste the same CHAR-BLOCK.

## 2. The prompt template

```
[Pixar-3D] [CHAR-BLOCK] [ACTION] [SETTING] [warm light] [slow push-in] seed 4177
```

Each slot has exactly one job: style, character, action, setting, light,
camera. Nothing else goes in the prompt. If a scene needs a new element
(the lantern, the umbrella), it goes in `[SETTING]` or `[ACTION]`, never
by rewriting the character.

## 3. The workflow and tool chain

1. **Sheet gen** — generate the character sheet (image model).
2. **Image-to-video** — one clip per scene, seeded 4177, reference image
   pinned.
3. **Cut + grade** — trim to the beat, one colour grade for all scenes.
4. **Voice** — one voice ID per character, same ID in every scene.
5. **Mix** — dialogue, SFX and score on fixed levels (see §4).

## 4. The sound lock

- **One voice per character.** Milo's meow is voice `V-MILO` only —
  no other voice ever speaks for him, and no other character uses it.
- **Sound design:** a single rain loop at −18 dB under every scene, so
  the world sounds continuous even when the picture cuts.
- **Music plan:** gentle piano, 72 bpm, C major, entering in scene 2 and
  swelling in scene 3. Same tempo, same key, same instrument throughout.

## 5. The quality lock

- **Resolution:** 9:16 vertical, 24 fps.
- **One style:** Pixar-style 3D, soft warm lighting — stated in every
  prompt, never varied.
- **Motion:** motion strength 0.35, slow push-in camera only, no jump
  cuts. Motion stays smooth because the camera never changes direction
  mid-scene and the strength never changes between scenes.

## 6. Applied scene by scene — Milo & the Rain Lantern

- **Scene 1:** Milo walks alone through gentle rain, lantern unlit.
  Sound: rain loop only. Motion: slow push-in on Milo walking.
- **Scene 2:** The lantern lights up warm gold and rain turns to
  sparkles. Sound: piano enters over the rain. Same Milo, same seed,
  same ref image.
- **Scene 3:** Milo shares the light with his friends under one big
  umbrella. Sound: Milo's meow (V-MILO) + piano swell. Same framing
  rules, same grade.

## 7. Carrying consistency to the next scene

The last frame of one scene is the first frame of the next. Before
rendering a new scene, check the character sheet: same CHAR-BLOCK, same
seed 4177, same voice IDs. If the face drifts, re-pin the reference
image and re-render — never accept a drifted frame and "fix it later".
That one rule is what keeps the character the same on scene 3 as on
scene 1.
