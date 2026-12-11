---
name: viral-3d-animation-diagnosis
description: Diagnosis of two viral 3D-explainer creators (speedy_devv on Instagram, Professor of How on YouTube) distilled into copyable technique: hooks, cutaway structure, caption style, pacing numbers, and a step-by-step recipe for building one reel in the ₹0 Blender / Three.js / Remotion / Chatterbox pipeline. Read before planning a 3D explainer reel or Short.
---

# Viral 3D Animation Diagnosis

Two creators, one diagnosis, done 2026-12-10. Full evidence in `SOURCE.md`.

**The honest headline first:** only one of the two actually makes 3D animation.
`speedy_devv` makes **code-rendered 2D explainers** (flat UI, interfaces moving
on every word) — no 3D ray-tracing. `Professor of How` makes **true 3D**
(Blender-style cutaway models, 60fps, Hindi narration). Both go viral for the
same underlying reasons: a question hook, one idea per shot, numbers as proof,
and a camera that never sits still. Copy the reasons, not the render engine.

## 1. The two engines, side by side

| | speedy_devv (Instagram) | Professor of How (YouTube) |
|---|---|---|
| Scale | 287,767 followers, verified, 309 posts | 16.3M subs, 682 videos, 8.57B views |
| Format | Vertical explainers, 26–152s (sweet spot 69–115s) | Long-form Hindi 3D, ~6 min (grenade: 5m44s) |
| Render | Code-rendered 2D (Remotion-style, via his Keyframes tool) | True 3D cutaways, 60fps, Sketchfab models credited |
| Voice | Cloned/AI voice, word-by-word captions, voice-only (no music) | Hindi narration + impact SFX on mechanism beats |
| Hook | A question as line 1: "Why does X…?", "What if…?" | A dramatic incident + "you only know X, but actually Y" |
| Cadence | ~1/day (late Nov–early Dec 2026) | ~1–2/week, franchise topics ("How X Works") |
| Money | Sells Keyframes Full Visual, $99 one-time | Ad revenue on 10–30M-view evergreens |
| Outlier | Processors reel: 5M plays, 237K likes, 115s | Grenade: 30M views; Osama 28M; Rajiv Gandhi 26M |

## 2. Transferable techniques (each one verified against real posts)

### T1 — Question hook in the first 3 seconds
Both open with a question, never with an intro or logo.
- speedy: "Why does Elon Musk want to build the biggest building in human
  history?" (240K likes), "What if you left a server open to the whole
  internet and told nobody?" (2.5M plays), "Does a quantum computer really
  try every answer at once?" (34.8K likes).
- PoH: "How Grenade Works?" — then immediately the misconception: pulling
  the pin does NOT make it blast.
- **Recipe:** line 1 is the question + the consequence in the same breath.
  Write 5 hooks per script (speedy's own pack does this) and pick the one
  with a number or a stakes word in it. No "welcome back", no channel intro.

### T2 — Component-by-component cutaway (the PoH engine)
The grenade video teaches 11 named parts in order: Safety Pin, Striker,
Filling Hole, Striker Spring, Explosive Material, Percussion Cap, Chemical
Delay, Serrated Cast Iron, Detonator, Striker Lever. Each part is isolated,
named on screen, then shown moving in the mechanism.
- **Recipe (Blender):** build or import the object, cut it open with a
  Boolean / clipping plane, orbit slowly around the cut face, label each part
  with a text object or overlay card as it is introduced. One part = one
  shot (2–3.5s). Never show the whole unexploded object for more than the
  hook shot.
- **Recipe (Three.js):** same structure with a cutaway group; camera orbits
  the exposed section; labels as HTML overlays or canvas textures.

### T3 — Word-by-word captions, one keyword boxed
speedy's signature: the caption follows the spoken word exactly, and the key
term of each line sits in a box. Voice-only by default, no music bed.
- **Recipe:** use the `subtle` skill for kinetic captions; one line of
  caption per beat, keyword in a contrasting box. In the 3D route, put the
  caption in the lower safe band and keep the 3D object out of that band
  (frame-check rule). Caption speed ≈ speech speed, about 4 words/second.

### T4 — One idea per shot, 2–3.5s, camera always moving
- speedy explainers run 69–115s with a scene change on every sentence.
- PoH holds a 3D shot for a mechanism beat, then cuts; the camera pushes in,
  pans, or orbits on every shot.
- **Recipe:** no shot longer than 3.5s, no static frame over 2s (house rule).
  Every shot gets one move: push-in, pan, rise, or slow orbit. A still
  object with a moving camera beats a moving object with a still camera.

### T5 — Numbers as proof, never adjectives
- PoH grenade: "80% of the interior is explosive, 20% is chemical circuit",
  "4 more seconds for the fire to reach the detonator".
- speedy: "V4-Pro $3.48 vs GPT-5.5 $30 — 107x cheaper on Flash", "Opus is
  4x more likely to flag a flaw in code it wrote".
- **Recipe:** every claim in the script must carry one real number from the
  research (never invented). If a beat has no number, it is not a beat — cut
  it or find the number. This is also the house citations rule.

### T6 — The comment-word funnel (speedy only, and it works)
Captions say `COMMENT "FOLDER"` and the link arrives by DM. Funnel reels
collect comments far out of proportion to likes: 11,574 comments on 6,829
likes (9 Nov), 8,934 comments on 5,958 likes (15 Nov), 2,875 comments on
1,446 likes (29 Nov). Comments are reach fuel on Instagram.
- **Recipe:** end the reel with one word to comment (the thing the viewer
  wants: the setup, the prompts, the breakdown). Pin a comment with the word.
  Do NOT fake the giveaway — the DM must actually send the promised file.
  Copy the mechanic, not his product.

### T7 — Series and franchise, not one-offs
- speedy: "Every RAM size explained" as numbered episodes (4GB, then 8GB);
  "How X works" as a standing format.
- PoH: "How X Works?" is the channel keyword; evergreen topics (grenade,
  gun, coronavirus) still pull 10–30M views years later.
- **Recipe:** pick one repeatable format ("How [thing] Works", "Every [X]
  Explained") and run it as a numbered series. The format is the brand; the
  topic changes.

### T8 — Title / thumbnail formula (PoH)
`[Shocking event or object] + How/Why + 3D Animation 60fps`, in Hindi for
the Indian audience. Examples: "How Grenade Works? 3D Animation 60fps",
"26/11 Taj Hotel Mumbai Attack | What Exactly Happened?", "Beware! Nuclear
Winter is Coming…". Curiosity gap + stakes + the format promise ("3D
Animation", "60fps") in the title itself.
- **Recipe:** title = event + question + format tag. Thumbnail = the object
  mid-mechanism (cutaway, explosion frame) with 2–4 words max. Never put the
  answer in the title.

### T9 — Sound: voice first, one SFX per mechanism beat
- speedy: voice-only, no music. The caption IS the sound design.
- PoH: Hindi narration with a whoosh / click / impact on each mechanism
  step (pin pulls, spring releases, striker hits).
- **Recipe:** Chatterbox cloned voice for narration. Add exactly one SFX per
  mechanism beat (a click when a part engages, a whoosh on a camera move).
  No music bed under explainers — it fights the voice.

### T10 — Structure templates (use one, don't improvise)

**speedy 6-beat explainer (60–90s vertical):**
1. Hook question + consequence (0–3s)
2. Everyday analogy ("you run one in your head… before you tip a full cup")
3. Mechanism, one step per shot (the bulk, 60% of runtime)
4. Number proof (the T5 stat that makes it real)
5. Payoff line (what changes for the viewer)
6. CTA: comment-word funnel, or "follow for more"

**PoH long-form (5–8 min horizontal):**
1. Cold-open incident (the dramatic event, 0–15s)
2. The misconception ("you only know X, but actually Y")
3. Parts list (every named component, on screen)
4. Step-by-step mechanism (each step = one 3D shot)
5. Recap in one line + cross-links to related videos

## 3. Build recipe — one reel in Shivay's pipeline

Pick the format first: **2D explainer** (speedy route) or **3D cutaway**
(PoH route). Do not mix them in one reel.

**2D explainer route (₹0):**
1. Topic + research (numbers only, sources kept) → 6-beat script (T10).
2. Voiceover with Chatterbox clone, one chunk per beat; silence-trim
   (-40dB then -35dB), 0 silences ≥0.13s.
3. Scenes via `keyframes-free-video-system` (`~/workspace/keyframes-free/`) —
   the free equivalent of speedy's $99 Keyframes pack. Do NOT buy Keyframes.
4. Captions via `subtle` (word-by-word, keyword boxed, T3).
5. Motion via `motion-designer` — read it before animating anything; it
   wins over other skills' motion numbers. One signature transition per reel.
6. Frame-check, then publish (see §4).

**3D cutaway route (₹0):**
1. Topic must be a *mechanism* (how a thing works), not an opinion.
   If there is no mechanism, use the 2D route.
2. Model: build in Blender, or import a CC0 model (Sketchfab CC0, Kenney,
   KayKit) and credit it on screen / in the description, like PoH does.
3. Cutaway: Boolean / clipping plane on the hero object; label parts (T2).
4. Characters (only if the story needs people): `claude-3d-animated-shorts`
   (Three.js stickrig engine) — 2–4 people, one place, one object.
5. Lighting for the PoH look: warm key + cool fill, soft shadows, slight
   vignette; export 60fps for mechanism shots, 30fps is acceptable for
   talking-head beats. In Blender: Eevee for speed, Cycles for the money
   shot (the explosion / reveal frame).
6. Camera: slow orbit or push-in on every shot (T4); motion blur on fast
   moves only.
7. Voice + SFX (T9), captions (T3), frame-check (§4).

## 4. Frame-check gate (house rules — the reel fails if any fails)

- No text clipped at frame edges (check t=1.5s and every caption window).
- No 3D object inside the caption/text band.
- Visuals illustrate the script (the part being named is on screen), never
  abstract shapes.
- No static frame over 2 seconds; every shot moves.
- Hook lands in the first 3 seconds; first caption is on screen by ~1s.
- Numbers on screen match the script's sourced numbers exactly.

## 5. What NOT to copy

- **Do not buy Keyframes Full Visual ($99).** The free equivalent already
  exists: `keyframes-free-video-system`. Same workflow, own files.
- **Do not copy PoH's true-crime topics** (assassinations, attacks) as a
  shortcut to views. The transferable part is the mechanism structure, not
  the shock topic. Stick to how-it-works (tools, machines, systems, AI).
- **Do not use ElevenLabs / paid voices.** Chatterbox clone is the voice.
- **Do not fake the funnel.** If the caption promises a DM file, the file
  must exist and be sent.
- **Do not claim view counts or "25M views" style results.** speedy's
  "3 explainers, 25M views in 3 days" is his own claim, unverified here.
