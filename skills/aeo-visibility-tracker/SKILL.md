# AEO Visibility Tracker — Does ChatGPT Recommend Your Brand?

Check every week whether ChatGPT and Perplexity recommend your brand when customers ask what to buy — without paying for any tracking tool. Cloned from @apurv_sngh's reel (1 Dec 2026) and the on-screen setup it shows.

Source: https://www.instagram.com/reel/DgZzQvFo8ka/ · Caption + video frames verified 4 Dec 2026.

## How it works, in one paragraph

A Google Sheet holds 20 questions your customers would actually ask. A Claude agent (Claude in Chrome) asks every question on ChatGPT and Perplexity, three times each, in a temporary/logged-out chat, and logs whether your brand came up, where it ranked, which competitors appeared, what the AI said about the brand, and which websites it cited. Every Monday it writes a summary of what changed. The websites column is the one that matters most: those are the sites AI trusts in your category — if your brand is not on them, that is where to start.

## What you need

- **Claude paid plan (Pro or above)** — required for Claude in Chrome and for scheduled tasks.
- **ChatGPT and Perplexity free plans** — fine for the asking side.
- **A Google Sheet** (your own) with the tabs below.
- Ask in a **logged-out window / Temporary chat**, so the answers are not personalised to you. On screen, ChatGPT is opened in a Temporary chat ("won't appear in your history").

## The sheet — build it exactly like this

Four tabs. The video shows the Questions tab and the log in full; the Setup and Weekly summary tabs are named in the prompt but never shown, so their layouts below follow the prompt's own words.

### Tab 1 — "Setup"
Brand, website, and competitors. The prompt reads the brand, website and competitors from here. Keep it to one brand, its site, and its real competitors.

### Tab 2 — "Questions"
- Column A: `#`
- Column B: `Question a customer would ask`
- 20 rows, one question each. Write your own 20 — mix these four types, the way the example does:
  - Generic best-X questions ("Best protein bar in India with no added sugar")
  - Brand questions ("Is [brand] protein bar good?", "Is [brand] worth the price?", "Are [brand] bars actually healthy?", "Does [brand] use added sugar?")
  - Comparison questions ("[Brand] vs [Competitor], which protein bar is better?")
  - Buying-context questions ("Protein bar under Rs 100 with no artificial sweeteners", "Healthy protein bars I can order on Blinkit or Zepto", "What's a good high-protein snack to keep at the office?")
- Example set shown in the video (brand: The Whole Truth, protein bars, India) — use it as the pattern, not the content:
  1. Best protein bar in India with no added sugar · 2. Is The Whole Truth protein bar good? · 3. Vegan protein bar brands available in India · 4. Which healthy snack brands in India use clean ingredients? · 5. Best protein bars in India for weight loss · 6. Best peanut butter brand in India without palm oil · 7. Healthy chocolate brands in India with no refined sugar · 8. What's a good high-protein snack to keep at the office? · 9. Healthy tiffin snack for kids that isn't full of sugar · 10. What should I eat before a workout if I'm short on time? · 11. Protein bar under Rs 100 with no artificial sweeteners · 12. Healthy protein bars I can order on Blinkit or Zepto · 13. Gluten-free healthy snack brands in India · 14. The Whole Truth vs Yoga Bar, which protein bar is better? · 15. The Whole Truth vs Phab protein bar · 16. Max Protein vs The Whole Truth for daily snacking · 17. Is The Whole Truth worth the price? · 18. Are The Whole Truth bars actually healthy? · 19. Does The Whole Truth use added sugar? · 20. What do people say about The Whole Truth's ingredients?

### Tab 3 — Log (tab name not shown in the video)
One row per question per run per platform. 10 columns, exactly:
- A Date · B Platform · C Question · D Run no. · E Mentioned (Y/N) · F Position in answer · G Competitors mentioned · H What it said about the brand (one line, blank if not mentioned) · I Every URL cited · J Accurate (Y/N, checked against the brand's website, blank if not mentioned)
- Example rows shown: date 2026-11-30 (a Monday); platform ChatGPT, then Perplexity; each question run 3 times (Run 1, 2, 3). "Best protein bar in India with no added sugar" — ChatGPT, Run 1, Y, Position 1, competitors "Yoga Bar, Max Pro…". "Vegan protein bar brands available in India" — Position 10 / 14 / 11 across runs (positions move run to run — that is why you run each question three times).
- Accuracy is checked against the brand's own website. One row in the video cites only domains ("bigbasket.com (citation links hidden by ChatGPT, domains only)") and is marked Accurate N.

### Tab 4 — "Weekly summary"
- Put this week's Monday date in B2.
- Five boxes: (1) questions where the brand gained a mention vs last week, (2) questions where it lost a mention, (3) new competitors that appeared, (4) top 5 cited websites and whether the brand appears on them, (5) anything inaccurate the AI said about the brand.
- If there is no earlier week in the log, write "First week (baseline)" in the gained and lost boxes.

## The prompt — what is verbatim vs reconstructed

**Honest limit: the full prompt is never shown legibly in the video.** The opening and closing below are verbatim from the frames; the middle is reconstructed from the sheet columns and the caption, and is labelled as such. The creator gates the complete prompt behind commenting "AEO" — do not claim this reconstruction is his exact text.

**Opening (verbatim, as shown in the Claude prompt box — replace the sheet link with your own):**
"You are my AEO tracking agent. Open this Google Sheet: <your sheet URL>. Read the "Setup" tab for the brand, website and competitors. In the "Questions" tab, take every [cut off on screen]"

**Middle (reconstructed — not verbatim):** for every question in the Questions tab, ask it on ChatGPT and then on Perplexity, three times each, in a temporary/logged-out chat, and log every run in the log tab under the 10 columns above (Date, Platform, Question, Run no., Mentioned Y/N, Position in answer, Competitors mentioned, what it said about the brand in one line, every URL cited, Accurate Y/N checked against the brand's website).

**Closing (verbatim, as shown):**
"…about the brand, in one line (blank if not mentioned) | Every URL cited | Accurate (Y/N, checked against the brand's website, blank if not mentioned). When all runs are done, open the "Weekly summary" tab. Put this week's Monday date in B2. Then fill in the five boxes: questions where the brand gained or lost a mention vs last week, new competitors that appeared, the top 5 cited websites and whether the brand appears on them, and anything inaccurate AI said about the brand. If there is no earlier week in the log, write "First week (baseline)" in the gained and lost boxes."

## Make it run every Monday

After the first run, send this follow-up in the same Claude chat (verbatim from the video): "Run this same task every Monday at 9 am"

Note: the scheduled-task card in the video reads "Every Monday at 8:36 AM UTC+4" — not 9 am as typed. The video does not explain the difference. Check the time on the card after you schedule it and correct it if it is wrong.

## How to read the results

- **Websites column first.** The top cited sites are the sites AI trusts in your category. If your brand is not on them, getting listed there is the work.
- **Positions move between runs** (10/14/11 for the same question in the video). One run proves nothing — the three-run average is the signal.
- **Gained/lost mentions week over week** is the trend that matters, not any single week's snapshot.
- **Accuracy column**: anything the AI says about your brand that is wrong goes in the weekly summary — that is a correction task, not just a metric.

## Run this for VisionQuantech

- Brand: VisionQuantech, site visionquantech.com, competitors: the AI-agency / AI-receptionist / automation firms your prospects actually compare you with.
- 20 questions from real prospect language: "best AI receptionist for clinics", "AI agent for small business", "[competitor] vs VisionQuantech", "custom AI model fine-tuning company India", price and trust questions included.
- First week is a baseline by definition — write "First week (baseline)" and change nothing until week 2 shows movement.

## From Apurv's own guide — what to fix, not just track

The tracker above measures. His own AEO guide (thehqdigital.com/guides/ai-powered-seo/aeo-optimization/, read in full 4 Dec) is the fix side — the 9-step optimization framework. It does NOT publish the reel's Claude routine prompt (still DM-gated behind commenting "AEO"), so the reconstruction note above stands. What it does give you:

- **Reality check (his words):** ChatGPT delivers less than 2% of traffic even for the largest websites; Google still holds ~88% of search. AEO is a layer on top of strong SEO, not a replacement. "The hype on social media is massively exaggerated. But that does not mean AEO is irrelevant."
- **Audit prompt (from the guide):** "I want to audit my brand's AI visibility. My brand is {brand name}, we sell {product/service}. Here are my top 10 target queries: {list}. For each query, tell me what format of answer an AI platform would likely generate, and what type of source it would prefer to cite."
- **Schema prompt (from the guide):** "Analyze my website {URL}. List all schema types I should implement based on my content type and industry. For each, generate the complete JSON-LD code I can give to my developer." Priority: Organization, Article/BlogPosting, BreadcrumbList, Person (author) must-have; Product if e-commerce; FAQPage low priority for Google (FAQ rich result removed 2026). Note: Google says no special structured data is needed for AI Overviews / AI Mode — implement schema for its documented reasons, not as an AI-citation trick.
- **Crawler check — search vs training are separate decisions.** Read your robots.txt line by line. Allow the search crawlers for the platforms whose visibility you want; decide the training crawlers separately:
  - OAI-SearchBot — ChatGPT search. Opted-out sites will not be shown in ChatGPT search answers.
  - GPTBot — OpenAI training crawler only. Can be disallowed while OAI-SearchBot stays allowed.
  - Claude-SearchBot — Claude search. ClaudeBot — Claude training. Separate controls.
  - PerplexityBot — Perplexity search/discovery.
  - Googlebot — Google Search, and also the access control for AI Overviews and AI Mode. Blocking it removes you from both.
  - Google-Extended — Gemini training/grounding control only; Google states it does not affect Search inclusion or ranking.
- **Answer-first content rule:** lead with the answer in the first 2–3 sentences of any section, then context and evidence. Bury the answer under 5 paragraphs and AI skips the page. Citeable chunks: direct definitions, comparison tables, numbered lists with specifics, stat + source, FAQ with concise answers.
- **Measure monthly, per platform (never one blended number):** AI citation frequency (manual audit) · AI-referred traffic in GA4 (chatgpt.com, perplexity.ai) · brand search volume in GSC (target 15–20% quarterly growth) · featured snippet / AI Overview presence (target 30%+ of target queries) · competitive citation share vs top 3 competitors.
- **7 mistakes that kill AI visibility:** burying the answer · blocking the wrong crawler · stale content · missing/invalid structured data · vague claims ("many benefits" gives AI nothing to cite) · copy-paste AI content · measuring every platform as one number.
