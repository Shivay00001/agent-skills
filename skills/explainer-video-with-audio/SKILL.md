# Explainer Video with Audio

Make a long-form explainer video with voiceover narration, in the style of the Jan Suraaj delimitation reel: one sharp question, real numbers, history, named evidence, and a closing frame that makes it everyone's issue — not a party's.

## Reference reel

- Source: @officeofprashantkishor, 2026-12-07, 7 min 35 sec, Hindi voiceover, original audio. Topic: Bihar delimitation — why Bihar (~60 MPs) gets almost the same Lok Sabha seats as Tamil Nadu (~59) despite ~13.5 crore people vs ~7.5 crore.
- What it does, beat by beat: opens with Parliament visuals and the unfairness question → explains delimitation in one line → contrasts 1971 (undivided Bihar 5.63 cr, 53 seats; Tamil Nadu 4.12 cr, 39 seats) with today → converts to per-MP burden (Tamil Nadu 12–13 lakh per MP vs Bihar 22–23 lakh, roughly double) → traces the history (2001 84th Amendment froze seats at 1971 levels; current proposal extends the freeze to 2051 while total seats rise 543 → ~815, keeping the old ratio) → shows named evidence (parliamentary voting list: RJD MPs Abhay Kumar Sinha, Rajesh Ranjan, Sudama Prasad voted 'Aye' for the Delimitation Bill 2026) → closes by framing it as crores of people's right, not one party's, and calls for accountability.

## When to use this skill

- Use it when the user shares an explainer-style reel/video and asks for "aise video banao", or asks for an explainer video with audio/voiceover on any topic.
- Use it for data-driven topics: policy, delimitation, budgets, schemes, tech comparisons, anything where numbers prove the point.
- Do NOT use it for 25–30 second stock reels — those follow the daily reels pipeline. This skill is for 3–8 minute explainers.

## The structure (6 beats, 3–8 minutes)

1. **Hook question (0:00–0:30).** One unfair/surprising contrast, stated as a question, over a strong visual. Never start with background. Example shape: "X ke paas itna, Y ke paas utna — jabki Y ki aabaadi doguni hai, kyun?"
2. **The concept in one line (0:30–1:00).** Define the mechanism simply (delimitation = redrawing seats by population for fair representation). One sentence, no jargon.
3. **The numbers (1:00–3:00).** Two or three contrasts, each with exact figures: then vs now, per-person/per-MP burden, ratio. Convert every big number into a per-person figure — that is what lands.
4. **The history (3:00–5:00).** Why it is like this: the law/amendment/year that froze it, and what the current proposal changes or extends. Dates and amendment numbers included, sourced.
5. **Named evidence (5:00–6:30).** One concrete proof on screen: a voting list, a document, a quote with name + date. Name people only with a sourced record (voting list, affidavit, official statement).
6. **Closing frame + CTA (6:30–end).** Reframe from party to people ("ye kisi ek party ka nahi, crore logon ke haq ka sawaal hai"), then one clear ask: follow, share, demand accountability. Never end on the accusation — end on what the viewer should do.

## Research and sourcing (hard rules)

- Every number carries its source next to it in the script file. Official sources first: ECI, Census, Parliament/Lok Sabha records, government datasets. No invented statistics, no rounded-up numbers, no state total presented as one village's work.
- If a number cannot be sourced, leave it as a fill-in-the-blank with a verify warning. Never turn a blank into a finished claim.
- Political topics: read `~/workspace/custom-skills/political-campaigning/SKILL.md` first and follow it — no lies, only verified real actions (good or bad) by rival or own party, each sourced; no fake audio or video; no voice impersonation without written consent; ECI AI labelling applies to synthetic media, so label AI voiceover as AI-assisted; never call anyone a criminal without a court conviction (pending case = "case darj hai", with affidavit source).
- The script writer is never the fact checker. A second pass verifies every claim against its source before render.

## Script writing

- Write the voiceover script first, in the language of the audience (Hindi for Bihar/national-issue explainers, Hinglish where the user asks, English for tech). Short sentences, one idea per sentence — TTS reads them cleanly.
- Target ~800–1,000 words for a 6–7 minute video (Hindi ~130 words/minute, English ~150). Mark chapter breaks in the script so visuals can change with each beat.
- Numbers are spoken in full ("terah point paanch crore", not "13.5 cr") so the TTS pronounces them right. Test-pronounce every figure once before the full render.
- Keep the caption file alongside the script: hook line + 2-line summary + hashtags. Never copy the reel's caption verbatim.

## Audio (voiceover)

- Voice: Chatterbox TTS 0.1.7 voice cloning, `ChatterboxTTS.from_pretrained(device="cpu")` + `generate(text, audio_prompt_path="sample.wav")` (NOT `.get()`). Cloned-voice source on file: `~/workspace/user/files/AUD-20261004-WA0001.m4a`. Pin `setuptools<81` in the venv (v81+ removed `pkg_resources`, which the `perth` dependency needs).
- Working code lives in `~/workspace/video-build/` — `auto_video.py` and the `gen_*_vo.py` scripts are the pattern for voiceover generation; `assemble_vo_*.py` scripts are the pattern for muxing voiceover with frames.
- Render in chunks (one chunk per script beat), never one giant call. Chatterbox sampling log can freeze ~73% for several minutes while the process still grinds — do NOT kill it; wait it out (a full retry took ~10 min total).
- Silence cleanup: trim, then a -40dB silence-cap pass, then a second -35dB pass for sub-threshold micro-pauses. Target: 0 silences >= 0.13s in the final muxed audio.
- Never run TTS and ffmpeg in the same process tree — the ~4.8GB torch model plus ffmpeg encoding OOMs (only ~407MB free during encode). Render frames/audio with python using a `--no-ffmpeg` flag, let python exit, then run ffmpeg assembly separately via bash.
- HF weight downloads need the proxy fix: `unset no_proxy NO_PROXY`, keep the `*_proxy` vars. Model cache: `~/workspace/video-build/chatterbox_model` and `~/workspace/hf-cache/hub/models--ResembleAI--chatterbox`.

## Video build

- Format: 1080x1920 vertical 9:16 for Instagram reels; 1920x1080 16:9 for YouTube long-form. Same script and audio serve both — reframe, do not re-render audio.
- Visuals must illustrate the script, not decorate it: Parliament/building shots for the institution, on-screen number cards for every figure, the actual document/voting list for named evidence, maps or bars for then-vs-now. No generic shapes, no abstract 3D objects.
- Kinetic text rules (from the 2026-10-28 reel rejection): before ANY publish, extract frames and verify (a) no text clipped at frame edges, (b) no visual element inside the text band, (c) visuals actually illustrate the script.
- Stock clips: Pexels (verified 200). Reference builder: `~/workspace/goals/daily-3d-reels-youtube-shorts-pipeline/hidden_files/stock-videos/build_stock_reel.py`.
- Assembly: ffmpeg, one segment per beat, ~2s per still, silent video + muxed voiceover. Cover = first frame as JPG. Keep every intermediate under `~/workspace/` (never `/tmp` — it is a 512M tmpfs and wipes on restart).

## Publish

- Instagram reel: `instagram-cli post-feed --account-id <visionquantech fbid> --file <video>.mp4 --cover <cover>.jpg --caption '<caption>'`. One attempt only — never `--retries` on post-feed (a retry can duplicate). On any ambiguous failure, read back `posts --sort-order desc` before retrying.
- YouTube: long explainers go as regular videos, not Shorts. YouTube upload via browser is blocked when the saved Google password is rejected (vqsaleschannel account, recurring) — never type a password; hand the upload to the user or use an account with a live session.
- Never claim published without a live read-back (post URL + feed check).

## Pre-publish checklist

- [ ] Every number in the script has a source line in the script file.
- [ ] Named people only with a sourced record; no criminal labels without conviction.
- [ ] AI voiceover labelled AI-assisted where the platform/political rules require it.
- [ ] Frames extracted and checked: no clipped text, no object in the text band, visuals match the script.
- [ ] Audio: 0 silences >= 0.13s, figures pronounce correctly, no TTS+ffmpeg OOM (separate steps).
- [ ] Video + cover + caption staged under `~/workspace/`; publish verified by read-back.

## Related skills

- [Political Campaigning](~/workspace/custom-skills/political-campaigning/SKILL.md) — mandatory read for any political explainer: sourcing, framing, compliance.
- [Verify Before Claim](~/workspace/custom-skills/verify_before_claim_or_filing/SKILL.md) — never assert a fact without its source.
- [Spoken Audio](/opt/muse/skills/spoken-audio/SKILL.md) — voice notes and narration delivery.
- [Social Publishing](/opt/muse/skills/social-publishing/SKILL.md) — posting copy, captions, scheduling.
