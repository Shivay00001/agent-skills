# Keyframes-Free Video System

Build a polished, fact-checked explainer reel from one topic — the free,
from-scratch equivalent of the Keyframes prompt pack ($99–$249, paid, no
free tier). Same workflow, our own files: research → 6-beat script →
cloned-voice narration → templated scenes → rendered, frame-checked reel.
$0. No Keyframes files, no piracy, no invented stats, no view-count claims.

## When to use this skill

- User shares a Keyframes-style reel (or any "how does X work" reel) and
  asks for it free / "aise video banao".
- Any "why/how does X work" explainer reel, 60–90 seconds.
- Do NOT use for 25–30s stock reels (daily reels pipeline) or 3–8 min
  long-form explainers (use `explainer-video-with-audio` instead).

## The pack

`~/workspace/keyframes-free/` — README + prompts + templates + render:

| Step | What | File |
|---|---|---|
| Research | Facts + sources + myths, VERIFY list | `prompts/research-prompt.md` |
| Script | 6-beat script + voiceover + visual plan | `prompts/script-prompt.md` |
| Master | One prompt that does research + script + plan | `prompts/system-prompt.md` |
| Scenes | 6 reusable scene templates (hook, name card, process, split-screen, number card, closing) | `templates/scene-templates.md` |
| Style | Dark-navy video-frame design language, safe zones | `templates/visual-style.md` |
| Voice | Chunked Chatterbox TTS (cloned voice) | `render/gen_vo.py` |
| Cleanup | Silence trim (-40dB, then -35dB), concat | `render/clean_audio.sh` |
| Frames | PIL renderer, 1080×1920, safe zones enforced | `render/make_frames.py` |
| Assemble | ffmpeg frames + VO → MP4 (separate process from TTS) | `render/assemble.sh` |
| Check | Frame-check (clipping, text band, tech) + contact sheet | `render/framecheck.py` |

## Workflow — topic in, reel out

1. **Research + script.** Paste `prompts/system-prompt.md` with the topic
   into Claude Code / Muse. Output per topic goes in
   `proof/<slug>/` (or a new folder per reel): `research.md`, `script.md`,
   `voiceover.txt`, `visual-plan.md`, `scenes.json` (machine form of the
   visual plan — see `render/make_frames.py` for the schema).
2. **Voiceover.** Run detached (CPU TTS is slow; the sampling log can
   freeze ~73% for several minutes — do NOT kill it, wait it out):
   ```bash
   unset no_proxy NO_PROXY
   nohup ~/workspace/chatterbox-venv/bin/python render/gen_vo.py \
     --script <dir>/voiceover.txt --outdir <dir>/audio \
     > <dir>/audio/gen_vo.log 2>&1 &
   ```
   One chunk per beat, never one giant call. Voice prompt is
   `~/workspace/video-build/sample.wav` (Shivay clone).
3. **Audio cleanup** (bash, AFTER python exits — never TTS + ffmpeg together):
   ```bash
   bash render/clean_audio.sh <dir>/audio
   ```
   Verifies 0 silences ≥ 0.13s at -35dB in the final audio.
4. **Frames:**
   ```bash
   python3 render/make_frames.py --scenes <dir>/scenes.json \
     --audio <dir>/audio/manifest.txt --outdir <dir>/frames
   ```
   Safe zones are enforced by assertion — a violation fails the build
   instead of shipping a clipped frame.
5. **Assemble + frame-check:**
   ```bash
   bash render/assemble.sh <dir>
   python3 render/framecheck.py <dir>/reel.mp4
   ```
   Then READ the contact sheet (`<dir>/framecheck/contact-sheet.jpg`)
   yourself: rule 3 (visuals match the words at that second) is a human
   check. Do not publish until you have read it.

## 3D rule (from the v2 rejection, 2026-12-08)

v2 of the tyres-hairs proof was rejected by the user: "ye 2d motion
graphics hai image based, 3d animation nhi" and "naa hi uski tarah" (not
even like the AADANT28 3D-animated story reel). He was right: v2 was Ken
Burns zooms on flat photos + kinetic text — 2D motion graphics, not 3D.
**2D motion graphics (photo zoom + kinetic text) is NOT 3D animation.**
When the user says 3D, or shares a 3D-animated reference reel, build
geometry in Three.js — no photo base layer, no flat slides:

- **Pipeline:** `~/workspace/video-3d-pipeline` — Three.js `scene.html` +
  `render.js` (Puppeteer headless frame renderer) + ffmpeg mux + Chatterbox
  VO. Render cost is low (~0.7s/frame @1080×1920 with simple materials).
  QUIRKS: `render.js` hardcodes `http://localhost:8902/scene.html` — start
  the static server on **8902**, NOT 8901. TTS + ffmpeg in the same process
  tree OOMs — render frames first, let python exit, then ffmpeg mux
  separately. Puppeteer was NOT installed (no `node_modules`) — `npm
  install puppeteer` in the pipeline dir.
- **What counts as 3D:** geometry that exists in 3D space (torus carcass +
  instanced tread blocks + instanced strand cylinders + steel mould discs +
  cross-section slabs), with a camera that orbits/dollies/pushes through
  the scene. Every second must show depth + motion. A photo with a zoom on
  it is 2D, however smooth the zoom.
- **Hero objects must be the subject itself** (tyre, mould, vent, strand).
  The pipeline's default heroes (torus knot, icosahedron, octahedron,
  generic cubes/bars) are BANNED — the 2026-10-28 reel was rejected for
  exactly that (generic shapes tell no story).
- **Text band rule (from the same 2026-10-28 rejection):** text lives in
  the TOP band, 3D objects in the LOWER zone — the two never overlap on
  screen. Verify per beat with the camera at its CLOSEST push-in: compute
  the visible y-range at the text plane and keep every text line inside it.
  Long lines auto-fit small — keep lines short (≤12 chars) so titles stay
  big; split long lines instead of shrinking them.
- **Frame-check for 3D:** same 1fps diff test (≥2.0) PLUS a visual read of
  the contact sheet for (a) no clipped text, (b) no object in the text
  band, (c) the subject (tyre/mould/vent) visible in every frame.
- **Proof:** `~/workspace/keyframes-free/proof/v3/tyres-hairs-reel-v3.mp4`
  — same 6 beats, same cloned VO as v1/v2, rebuilt as true 3D. v1 and v2
  stay untouched for comparison.

## MOTION rule (from the v1 rejection, 2026-12-08)

v1 of the tyres-hairs proof was rejected by the user as a STATIC SLIDESHOW —
and he was right: frozen slides held 6–15s, a faint dark-on-dark tyre
diagram, walls of small text, huge empty dark space. v2 was rebuilt from
scratch to fix exactly that. These rules are now hard requirements for every
reel this system produces:

- **No static frame held longer than 3 seconds — no exceptions.** Cut or
  animate; a scene change or major motion event every 2–3s.
- **Motion in every second:** kinetic text (words/lines animating in —
  slide/scale/stagger, never a whole slide fading in), Ken Burns zoom/pan on
  EVERY still, animated diagram elements (particles, growing strands, a
  highlight that moves WITH a zoom). A top progress bar is a cheap
  always-moving element.
- **Real photos/footage as the base layer for every beat** (copyright-free:
  Pexels / Unsplash / Wikimedia Commons, HTTP-200-verified, viewed by the
  builder to confirm it is actually the subject). PIL diagrams are SMALL
  overlays on top of real photos, never the full frame. If no good free
  photo of the exact subject is found, say so explicitly — never silently
  reuse a faint diagram as the base.
- **Frame-check must compare consecutive seconds for change:** extract 1fps
  frames, compute mean absolute pixel difference between consecutive sampled
  frames, report the numbers; threshold ≥ 2.0 on a 0–255 downscaled diff.
  NO two consecutive sampled frames may be identical/near-identical. The
  motion report (per-second diff values) is part of the deliverable.
- **"Visuals match script" now means:** a real photo/footage base showing
  the subject + the script's mechanism visible as an animated overlay —
  not a flat diagram on an empty background.
- **Contrast + scale:** title ≥ 90px, body ≥ 54px at 1080×1920; bright text
  on dark via a scrim/gradient behind text; 60px safe margin; no text
  clipped at any edge (check mid-animation frames too — a slide-in that
  crosses the frame edge counts as clipped text).
- **Never render a number the sources don't support** — e.g. an odometer
  must not land on a specific figure when the source only says "a few".

## Hard rules (from the parent skills)

- Every number carries a source in `research.md`. Unverifiable = blank with
  a verify warning, never a finished claim. No view counts, no follower
  counts, no invented stats — ever.
- Visuals illustrate the script (diagram of the mechanism, split-screen for
  the myth-bust, labelled close-up for the hook). No generic 3D shapes, no
  abstract objects, no stock-style photo as a beat's hero.
- Frame-check before ANY publish: no clipped text, no object in the text
  band, visuals match the script. Proof video is NOT published — publish is
  always the user's call.
- No paid stock footage (copyright-free Pexels verified-200 or generated
  graphics only). Voice is cloned TTS — label AI voiceover as AI-assisted
  where platform rules require it.
- Never depend on HF Spaces video generation (currently AppError). Render
  is local only.
- Political topics: read `political-campaigning` skill first; no lies, only
  verified real actions, each sourced; no fake audio/video.

## Proof

`~/workspace/keyframes-free/proof/tyres-hairs-reel.mp4` — "Why do new tyres
have hairs?", built end-to-end with this system. See `proof/README.md`.

## Related skills

- [Explainer Video with Audio](~/workspace/custom-skills/explainer-video-with-audio/SKILL.md) — 3–8 min long-form version of the same workflow.
- [Verify Before Claim](~/workspace/custom-skills/verify_before_claim_or_filing/SKILL.md) — sourcing discipline.
- [Spoken Audio](/opt/muse/skills/spoken-audio/SKILL.md) — narration delivery.
- [Social Publishing](/opt/muse/skills/social-publishing/SKILL.md) — posting copy, captions, scheduling.
