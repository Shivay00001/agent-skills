#!/usr/bin/env python3
"""VQ Viral Idea Engine — competitor-format-decoder runner (₹0).

Method (from the Suresh Malani "Viral Idea Engine" reel, verified on screen):
  scan each competitor's last ~40 videos, score by OUTLIER MULTIPLE
  (views / channel median views for the same format — NEVER raw views),
  score Shorts and long-form SEPARATELY, extract hook patterns
  (anchor words, numbers, formats), output top 12 ideas.

Data: vidIQ connector (connected). Every view count / title / multiple in
the output comes from live vidIQ data. Nothing is invented: a competitor
vidIQ cannot resolve is dropped and recorded.

Usage:
  python3 scan.py [--competitors competitors.json] [--per 40] [--top 12]
                  [--out <dir>] [--no-groq]
  # shell note: run with `unset no_proxy NO_PROXY` (urllib proxy fix, AGENTS.md)

Outputs in <out>:
  raw/<handle>-<format>.json   raw vidIQ responses (audit trail)
  report.json                  full computed data
  report.md                    human-readable top-12 report
  hooks.json                   Groq hook patterns + adapted ideas (unless --no-groq)

vidIQ cost: 5 credits per channel_videos call (2 per channel: long + short).
"""
import argparse
import json
import math
import os
import re
import statistics
import subprocess
import sys
from datetime import datetime, timezone

VIDIQ = "/opt/hatch/bin/vidiq-mcp"
HERE = os.path.dirname(os.path.abspath(__file__))

ANCHOR_WORDS = [
    "free", "secret", "best", "top", "how to", "stop", "never", "nobody",
    "everyone", "new", "insane", "crazy", "ultimate", "complete", "full",
    "beginner", "mistake", "truth", "real", "honest", "vs", "without",
    "in 2026", "in 2027", "automate", "automation", "replaces", "clone",
]
FORMAT_TAGS = [
    (r"\b\d+\s*(ways|things|tools|tips|tricks|ideas|reasons|mistakes|secrets|apps|sites|prompts|commands)\b", "listicle"),
    (r"\b(course|tutorial|guide|masterclass|crash course)\b", "course/guide"),
    (r"\b(vs|versus|better than)\b", "versus"),
    (r"\b(i built|i made|i created|i tried|i tested|i spent)\b", "i-built/tested"),
    (r"\b(step[- ]by[- ]step|from scratch|in \d+ (minutes|hours|days))\b", "how-to build"),
    (r"\b(make money|earn|\$|₹|revenue|profit)\b", "money angle"),
    (r"\b(free|without paying|no cost)\b", "free angle"),
    (r"\b(challenge|30 days|90 days|7 days)\b", "challenge"),
]


def run_vidiq(tool, args):
    cmd = [VIDIQ, "call-tool", "--name", tool, "--arguments-json", json.dumps(args)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if r.returncode != 0:
        raise RuntimeError(f"vidiq {tool} failed rc={r.returncode}: {r.stderr[:500]}")
    return json.loads(r.stdout)


def extract_hooks(title):
    t = title.lower()
    numbers = re.findall(r"\b\d+(?:\.\d+)?\s*(?:x|k|m|%)?\b", t)
    anchors = [w for w in ANCHOR_WORDS if w in t]
    formats = sorted({tag for pat, tag in FORMAT_TAGS if re.search(pat, t)})
    return {"numbers": numbers[:4], "anchors": anchors, "formats": formats}


def scan_channel(channel, per, raw_dir):
    """Return list of video dicts with outlier multiples, both formats."""
    out = []
    for fmt in ("long", "short"):
        data = run_vidiq("vidiq_channel_videos", {
            "channelId": channel["channelId"], "videoFormat": fmt, "popular": False,
        })
        sc = data.get("structuredContent", {})
        vids = (sc.get("videos") or [])[:per]
        raw_path = os.path.join(raw_dir, f"{channel['handle'].lstrip('@')}-{fmt}.json")
        json.dump(data, open(raw_path, "w"), indent=2)
        views = [v["viewCount"] for v in vids if isinstance(v.get("viewCount"), (int, float))]
        median = statistics.median(views) if views else 0
        for v in vids:
            vc = v.get("viewCount") or 0
            out.append({
                "channel": channel["name"],
                "channel_handle": channel["handle"].lstrip("@"),
                "channel_id": channel["channelId"],
                "format": fmt,
                "video_id": v.get("videoId"),
                "title": v.get("title"),
                "url": f"https://www.youtube.com/watch?v={v.get('videoId')}",
                "views": vc,
                "published_at": v.get("publishedAt"),
                "duration": v.get("duration"),
                "median_views_same_format": median,
                "outlier": (vc / median) if median else 0.0,
                "vidiq_breakout": v.get("breakoutScore"),
                "vph": v.get("vph"),
                "likes": v.get("likeCount"),
                "comments": v.get("commentCount"),
                "hooks": extract_hooks(v.get("title") or ""),
            })
        print(f"  {channel['handle']} {fmt}: {len(vids)} videos, median {median:,.0f} views")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--competitors", default=os.path.join(HERE, "competitors.json"))
    ap.add_argument("--per", type=int, default=40)
    ap.add_argument("--top", type=int, default=12)
    ap.add_argument("--out", default=None)
    ap.add_argument("--no-groq", action="store_true")
    args = ap.parse_args()

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    out_dir = args.out or os.path.join(HERE, "..", "runs", stamp)
    raw_dir = os.path.join(out_dir, "raw")
    os.makedirs(raw_dir, exist_ok=True)

    cfg = json.load(open(args.competitors))
    competitors = cfg["competitors"]
    niche = cfg.get("niche", "")

    all_videos, dropped, scanned = [], [], []
    credits_used = 0
    for ch in competitors:
        print(f"Scanning {ch['handle']} ({ch['name']}) ...")
        try:
            vids = scan_channel(ch, args.per, raw_dir)
            credits_used += 10  # 2 calls x 5 credits
        except Exception as e:
            print(f"  DROPPED {ch['handle']}: {e}")
            dropped.append({"handle": ch["handle"], "reason": str(e)[:200]})
            continue
        all_videos.extend(vids)
        scanned.append({
            "handle": ch["handle"].lstrip("@"), "name": ch["name"], "channel_id": ch["channelId"],
            "videos_scanned": len(vids),
            "long": sum(1 for v in vids if v["format"] == "long"),
            "short": sum(1 for v in vids if v["format"] == "short"),
        })

    ranked = sorted(all_videos, key=lambda v: v["outlier"], reverse=True)
    top = ranked[:args.top]
    top_long = sorted([v for v in all_videos if v["format"] == "long"],
                      key=lambda v: v["outlier"], reverse=True)[:6]
    top_short = sorted([v for v in all_videos if v["format"] == "short"],
                       key=lambda v: v["outlier"], reverse=True)[:6]

    report = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "niche": niche,
        "method": "outlier = views / channel median views (same format); Shorts and long-form scored separately; never raw views",
        "per_channel_per_format": args.per,
        "creators_scanned": scanned,
        "creators_dropped": dropped,
        "videos_scanned_total": len(all_videos),
        "vidiq_credits_used_estimate": credits_used,
        "top12": top,
        "top_long": top_long,
        "top_short": top_short,
    }
    json.dump(report, open(os.path.join(out_dir, "report.json"), "w"), indent=2)

    # Groq hook pass (optional; rule-based hooks already in report.json)
    groq_ok, groq_err = False, ""
    if not args.no_groq:
        try:
            r = subprocess.run([sys.executable, os.path.join(HERE, "groq_hook.py"),
                                "--input", os.path.join(out_dir, "report.json"),
                                "--output", os.path.join(out_dir, "hooks.json")],
                               capture_output=True, text=True, timeout=300)
            groq_ok = r.returncode == 0
            groq_err = "" if groq_ok else (r.stderr or r.stdout)[:300]
            print(r.stdout.strip() or r.stderr.strip()[:300])
        except Exception as e:
            groq_err = str(e)[:300]
    report["groq_hook_pass"] = {"ok": groq_ok, "error": groq_err}
    json.dump(report, open(os.path.join(out_dir, "report.json"), "w"), indent=2)

    # Markdown report
    hooks = {}
    hp = os.path.join(out_dir, "hooks.json")
    if os.path.exists(hp):
        hooks = json.load(open(hp))
    lines = [
        f"# VQ Viral Idea Engine — first run ({datetime.now(timezone.utc).date()})",
        "",
        f"Niche: {niche}",
        f"Method: outlier multiple = views / channel median views (same format). Shorts and long-form scored separately. Never raw views.",
        "",
        f"Scanned: {len(scanned)} creators, {len(all_videos)} videos "
        f"({sum(s['long'] for s in scanned)} long + {sum(s['short'] for s in scanned)} Shorts). "
        f"vidIQ credits used (est.): {credits_used}.",
        "",
        "## Creators scanned",
        "",
    ]
    for s in scanned:
        lines.append(f"- {s['name']} (@{s['handle']}) — {s['videos_scanned']} videos "
                     f"({s['long']} long, {s['short']} Shorts)")
    if dropped:
        lines.append("")
        lines.append("## Dropped (no vidIQ data — not invented)")
        lines.append("")
        for d in dropped:
            lines.append(f"- {d['handle']}: {d['reason']}")
    lines += ["", "## Top 12 outlier ideas (all formats)", ""]
    adapted = {a.get("rank"): a for a in hooks.get("adapted", [])}
    for i, v in enumerate(top, 1):
        lines.append(f"{i}. **{v['outlier']:.1f}x** — {v['title']}")
        lines.append(f"   {v['format']} · @{v['channel_handle']} · {v['views']:,} views "
                     f"(median {v['median_views_same_format']:,.0f}) · {v['url']}")
        h = v["hooks"]
        lines.append(f"   Hooks: numbers {h['numbers'] or '—'} · anchors {', '.join(h['anchors']) or '—'} "
                     f"· formats {', '.join(h['formats']) or '—'}")
        a = adapted.get(i)
        if a:
            lines.append(f"   → VQ idea: **{a['adapted_title']}** ({a['format']}) — {a['angle']}")
    if hooks.get("patterns"):
        lines += ["", "## Recurring hook patterns (Groq)", ""]
        for p in hooks["patterns"]:
            lines.append(f"- **{p['name']}** — anchors: {', '.join(p.get('anchors', []))} · "
                         f"format: {p.get('format', '')} · e.g. _{p.get('example', '')}_")
    lines += ["", "## Top long-form", ""]
    for v in top_long:
        lines.append(f"- **{v['outlier']:.1f}x** — {v['title']} (@{v['channel_handle']}, {v['views']:,} views)")
    lines += ["", "## Top Shorts", ""]
    for v in top_short:
        lines.append(f"- **{v['outlier']:.1f}x** — {v['title']} (@{v['channel_handle']}, {v['views']:,} views)")
    lines += ["", f"_Generated {report['generated_utc']}. All numbers from live vidIQ data; "
              f"Groq hook pass: {'OK' if groq_ok else 'FAILED — ' + groq_err}_"]
    md = "\n".join(lines) + "\n"
    open(os.path.join(out_dir, "report.md"), "w").write(md)
    print(f"\nDONE: {len(all_videos)} videos, top {args.top} written to {out_dir}/report.md")
    print(f"Groq hook pass: {'OK' if groq_ok else 'FAILED: ' + groq_err}")


if __name__ == "__main__":
    main()
