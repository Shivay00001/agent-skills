# VQ Viral Idea Engine

Competitor-format decoder for VisionQuantech's YouTube Shorts / reels machine.
Clones the method from the Suresh Malani "Viral Idea Engine" reel
(triage: `~/workspace/goals/daily-digital-product-factory/hidden_files/suresh-malani-viral-idea-engine-2026-12-10.md`)
— the method, not the DM-gated skill. ₹0 stack: vidIQ (connected) + Groq
`openai/gpt-oss-120b` (fallback: local Ollama `gemma3:4b`). No paid APIs, no
new keys, never contact anyone.

## The method (verbatim from the reel, verified on screen)

1. **Scan** each competitor's last ~40 videos: `scan.py @competitor1 @competitor2 @competitor3 --per 40 --top 12`.
2. **Score by OUTLIER MULTIPLE, never raw views:**
   `outlier = video views / channel median views (same format)`.
   A 20k-view video on a 5k-median channel (4.0x) beats a 500k-view video on
   a 400k-median channel (1.25x).
3. **Shorts and long-form scored SEPARATELY.** Different medians, different
   leaderboards — a Short's 3x and a long video's 3x are different games.
4. **Extract hook patterns** from the top titles: anchor words
   (free / secret / best / nobody / vs / without …), numbers
   ("33 Ways", "12.7x"), formats (listicle, course/guide, versus,
   I-built/tested, how-to build, money angle, free angle, challenge).
5. **Output top 12** with title, hook, outlier multiple, format — plus one
   adapted VQ idea per winner, rewritten for AI agents / AI tools for
   Indian SMBs.

## When to use it

- Before the daily reels/shorts pipeline picks its next topic: run a scan,
  take the top format, feed it into the next script (same rule as the
  Vansh Verma triage's competitor-format-decoder step).
- Weekly outlier scan (Abhijeet triage): ~30 under-50k creators, import one
  proven format per week, judge on conversions not views.
- Feeds the 10,000-followers goal: ideas come from proven outliers, not
  guesses.

## How to run it

```bash
unset no_proxy NO_PROXY   # urllib proxy fix (see AGENTS.md)
cd ~/workspace/custom-skills/vq-viral-idea-engine/scripts
python3 scan.py [--per 40] [--top 12] [--out <dir>] [--no-groq]
```

- `--per` — videos per competitor per format (default 40; vidIQ returns up
  to 50 recent uploads per call, so 40 is the cap that keeps the sample
  "last 40").
- `--top` — ideas in the report (default 12).
- `--no-groq` — skip the Groq hook-pattern pass (rule-based hooks in
  `report.json` still work). Use when Groq is down; never invent hooks.
- Competitor list: `scripts/competitors.json`. Edit it to change the niche.
  Only channels vidIQ resolves are scanned; unresolvable handles are
  dropped and recorded in the report, never guessed.

## Costs (vidIQ Free plan, 150 renewable credits/cycle)

- 5 credits per `vidiq_channel_videos` call; 2 calls per creator (long +
  short) = 10 credits/creator. A 4-creator run costs ~40 credits.
- Groq `gpt-oss-120b` via the custom.groq connector (free tier). One short
  chat call per run (~2-4k tokens).

## Outputs

- `runs/<timestamp>/report.json` — full computed data (every video, median,
  outlier, vidIQ breakout score, rule-based hooks).
- `runs/<timestamp>/report.md` — top 12 + top long + top Shorts + Groq
  patterns + adapted VQ ideas.
- `runs/<timestamp>/hooks.json` — Groq patterns + adapted ideas.
- `runs/<timestamp>/raw/` — raw vidIQ responses (audit trail: every number
  traceable to live data).

## Rules (non-negotiable)

- **Verify-before-claim:** every view count, multiple and title comes from
  live vidIQ data. If vidIQ returns no data for a creator, drop them and
  say so. Never invent numbers.
- **Never** comment, DM, like, follow, or contact anyone. No publishing.
- **Never** run anything needing a password, OTP, or payment.
- Median, not mean: a channel's one mega-viral video must not inflate the
  baseline. Outlier multiples are rounded to 1 decimal in reports.
- The ₹2 lakh guarantee / ₹1.25 lakh Razorpay claims from the reel are
  unverified marketing — never repeat them as fact.
