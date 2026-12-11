#!/usr/bin/env python3
"""Groq hook-pattern extraction for VQ Viral Idea Engine.

Reads a JSON file of scanned videos (top-N with outlier multiples) and asks
Groq openai/gpt-oss-120b for:
  (a) 3-5 recurring hook patterns (anchor words, numbers, formats)
  (b) one adapted video idea per top video, rewritten for Shivay's niche
      (AI agents / AI tools for Indian SMBs, VisionQuantech voice).

Usage:
  python3 groq_hook.py --input <scan-report.json> --output <hooks.json>

Falls back gracefully: on any Groq error it exits non-zero and prints the
error; scan.py then keeps the rule-based hooks only and records the failure.
Credential reaches the request only via the surrogate exchange; the key value
never appears in code, args, or output.
"""
import argparse
import json
import os
import sys
import urllib.request

# Sandbox proxy fix (see AGENTS.md): urllib rejects the NO_PROXY patterns;
# drop them, keep the *_proxy vars so outbound still goes via the egress proxy.
os.environ.pop("no_proxy", None)
os.environ.pop("NO_PROXY", None)

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

MODEL = "openai/gpt-oss-120b"
API_URL = "https://api.groq.com/openai/v1/chat/completions"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


PROMPT = """You are the hook analyst for a YouTube Shorts/reels channel about AI agents and AI tools for Indian small businesses (VisionQuantech, India, Hinglish-friendly, practical SMB pain points: missed calls, no-shows, manual follow-ups, hiring costs).

Below are the top outlier videos from competitor channels. Each line: outlier multiple (views divided by that channel's median views for the same format), format, channel, title, views.

Tasks:
1. Name 3-5 recurring HOOK PATTERNS across these titles. For each: pattern name, the anchor words/numbers/format it uses, and 1 example title from the list.
2. For EACH of the top 12 videos, write ONE adapted video idea for VisionQuantech: a working title (under 70 chars, English, same hook structure), the format (short/long), and one line on the angle for an Indian SMB audience. Keep the hook, change the subject to AI agents/tools for Indian SMBs. Do not invent view counts or multiples — only reuse the ones given.

Return ONLY valid JSON, no markdown fences, in this shape:
{"patterns": [{"name": "...", "anchors": ["..."], "format": "...", "example": "..."}], "adapted": [{"rank": 1, "source_title": "...", "outlier": 0.0, "format": "short", "adapted_title": "...", "angle": "..."}]}

Videos:
{videos}
"""


def build_video_lines(report):
    lines = []
    for v in report.get("top12", []):
        lines.append(
            f"{v['outlier']:.1f}x | {v['format']} | @{v['channel_handle']} | "
            f"{v['title']} | {v['views']:,} views"
        )
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    report = json.load(open(args.input))
    prompt = PROMPT.replace("{videos}", build_video_lines(report))

    body = json.dumps({
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
        "max_tokens": 4000,
        "response_format": {"type": "json_object"},
    }).encode()

    request = urllib.request.Request(
        API_URL, data=body,
        headers={"Content-Type": "application/json", "Accept": "application/json", "User-Agent": UA},
        method="POST",
    )
    add_surrogate_to_request(request, "custom.groq", allowed_hosts=["api.groq.com"])
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=120) as resp:
        data = read_json_response(resp)

    text = data["choices"][0]["message"]["content"]
    parsed = json.loads(text)
    parsed["_meta"] = {"model": MODEL, "source_report": args.input}
    json.dump(parsed, open(args.output, "w"), indent=2, ensure_ascii=False)
    print(f"groq_hook: wrote {args.output} ({len(parsed.get('adapted', []))} adapted ideas, "
          f"{len(parsed.get('patterns', []))} patterns)")


if __name__ == "__main__":
    main()
