# Human Writing Gate — AI text ko insaan jaisa likhna (quality gate, detector-bypass nahi)

Source reel: @build_andlift (Ali Furqan), 2026-12-08. Verified 2026-12-12.

## Verified facts
- `blader/humanizer` — MIT, ~79.7k★ (reel said 78.3k), agent skill that removes signs of AI-generated writing.
- `guillaumemeyer/watermarks-remover` — MIT, ~30.3k★ (reel said 30.0k), strips invisible characters (zero-width spaces etc.) + scores AI-styled text, rewrites only when score high.
- StoryScope paper real: Russell et al., Univ. of Maryland + Google DeepMind, arXiv:2604.03136, COLM 2026. 61,608 stories, 10,272 prompts, human + 5 LLMs. Finding: AI fiction over-explains themes, tidy single-track plots; narrative features alone separate human/AI at 93.2% macro-F1.

## Honest limits (reel khud bolta hai, hum bhi)
- Ye skills writing patterns hatati hain. Detector score ki koi guarantee nahi — reel ke apne test me ZeroGPT ne fixed post ko bhi 100% AI mark kiya.
- VQ use = quality gate hai, detector dhokha nahi. Client ko "detector-proof / humanizer service" kabhi claim nahi karna. Google ko content quality chahiye, chhupana nahi.

## VQ application — har blog/post/email se pehle ye gate
1. **5 strongest AI tells hatao:** "Not X but Y" turns, one-line dramatic closers, deep-sounding sayings, staged run-ups ("Here's the thing"), arguing with no one.
2. **Invisible characters strip karo** (zero-width, smart-dash ranges jaise 8–20, Title Case headings) — watermarks-remover pattern, apne text pe hi.
3. **StoryScope lesson:** theme over-explain mat karo, tidy single-track structure todo — real number, asli story, opinion daalo jo sirf hum jaante hain (honest numbers rule ke saath).
4. **Read-aloud test:** jo line bolne me kabhi nahi bologe, cut karo.
5. Mega-blog (8,000+ words) aur outreach emails dono pe lagao — reply rate aur ranking dono ke liye asli fayda yahi hai.

## Licence
Dono repos MIT — commercial use OK, attribution rakho jab code/skill text reuse ho.
