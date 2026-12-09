#!/usr/bin/env python3
"""
Zero-dependency GitHub Analytics SVG generator for @azizbek512.
Fetches live public profile, repository, and language metrics from the GitHub API
and renders cohesive dark/light SVG cards matching the profile design system.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

USERNAME = os.environ.get("GITHUB_USERNAME", "azizbek512")
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
OUT_DIR = Path(__file__).resolve().parent.parent / "assets"

LANG_COLORS: dict[str, str] = {
    "Python": "#38bdf8",
    "Jupyter Notebook": "#818cf8",
    "HTML": "#f97316",
    "CSS": "#a855f7",
    "JavaScript": "#facc15",
    "TypeScript": "#3b82f6",
    "Shell": "#34d399",
    "C": "#94a3b8",
    "C++": "#ec4899",
    "Rust": "#fb923c",
    "Go": "#22d3ee",
    "Dockerfile": "#0ea5e9",
}
FALLBACK_COLORS = ["#38bdf8", "#818cf8", "#34d399", "#f59e0b", "#f472b6", "#94a3b8"]


def gh_get(url: str) -> Any:
    headers = {
        "User-Agent": "azizbek512-profile-stats",
        "Accept": "application/vnd.github+json",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_metrics(username: str) -> dict[str, Any]:
    user = gh_get(f"https://api.github.com/users/{username}")
    repos = gh_get(
        f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated"
    )

    own_repos = [r for r in repos if not r.get("fork")]
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in own_repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in own_repos)
    total_size_kb = sum(int(r.get("size", 0)) for r in own_repos)

    lang_bytes: dict[str, int] = {}
    for repo in own_repos:
        lang_url = repo.get("languages_url")
        if not lang_url:
            continue
        try:
            ldata = gh_get(lang_url)
            if isinstance(ldata, dict):
                for lang, count in ldata.items():
                    lang_bytes[lang] = lang_bytes.get(lang, 0) + int(count)
        except urllib.error.URLError:
            fallback_lang = repo.get("language")
            if fallback_lang:
                lang_bytes[fallback_lang] = lang_bytes.get(fallback_lang, 0) + 1000

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda x: x[1], reverse=True)
    top_langs = sorted_langs[:5]
    other_bytes = sum(v for _, v in sorted_langs[5:])
    if other_bytes > 0 and round((other_bytes / total_bytes) * 100, 1) >= 0.1:
        top_langs.append(("Other", other_bytes))

    lang_breakdown = [
        {
            "name": name,
            "bytes": b,
            "pct": round((b / total_bytes) * 100, 1),
            "color": LANG_COLORS.get(name, FALLBACK_COLORS[i % len(FALLBACK_COLORS)]),
        }
        for i, (name, b) in enumerate(top_langs)
    ]

    created_raw = str(user.get("created_at", "2024-01-01"))
    since_year = created_raw[:4]

    return {
        "username": username,
        "public_repos": int(user.get("public_repos", len(own_repos))),
        "own_repos": len(own_repos),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "followers": int(user.get("followers", 0)),
        "total_code_kb": round(total_bytes / 1024, 1),
        "repo_size_mb": round(total_size_kb / 1024, 1),
        "since_year": since_year,
        "languages": lang_breakdown,
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }


def render_svg(data: dict[str, Any], theme: str) -> str:
    is_dark = theme == "dark"
    bg_a = "#0b1120" if is_dark else "#ffffff"
    bg_b = "#0f172a" if is_dark else "#f8fafc"
    panel_bg = "#070c18" if is_dark else "#f1f5f9"
    border = "#1e293b" if is_dark else "#d0d7de"
    panel_border = "#1e293b" if is_dark else "#e2e8f0"
    title_c = "#f8fafc" if is_dark else "#0f172a"
    sub_c = "#94a3b8" if is_dark else "#475569"
    muted_c = "#64748b" if is_dark else "#64748b"
    acc_1 = "#38bdf8" if is_dark else "#0284c7"
    acc_2 = "#818cf8" if is_dark else "#4f46e5"
    acc_3 = "#34d399" if is_dark else "#059669"

    # Stacked progress bar segments (width = 412px)
    bar_width = 412.0
    x_cursor = 0.0
    bar_rects: list[str] = []
    legend_items: list[str] = []

    langs = data["languages"] or [
        {"name": "Python", "pct": 100.0, "color": acc_1}
    ]

    for idx, item in enumerate(langs):
        seg_w = max(4.0, (item["pct"] / 100.0) * bar_width)
        if idx == len(langs) - 1:
            seg_w = max(4.0, bar_width - x_cursor)
        bar_rects.append(
            f'<rect x="{x_cursor:.1f}" y="0" width="{seg_w:.1f}" height="12" fill="{item["color"]}"/>'
        )
        x_cursor += seg_w

        col = idx % 2
        row = idx // 2
        lx = col * 210
        ly = row * 30
        safe_name = html.escape(str(item["name"]))
        legend_items.append(
            f'<g transform="translate({lx}, {ly})">'
            f'<circle cx="6" cy="8" r="4.5" fill="{item["color"]}"/>'
            f'<text x="18" y="12" class="sans" font-size="12.5" font-weight="600" fill="{title_c}">{safe_name}</text>'
            f'<text x="194" y="12" text-anchor="end" class="mono" font-size="12" fill="{sub_c}">{item["pct"]:.1f}%</text>'
            f"</g>"
        )

    kpi_cards = [
        ("REPOSITORIES", str(data["public_repos"]), acc_1),
        ("CODE VOLUME", f'{data["total_code_kb"]} KB', acc_2),
        ("STARS / FORKS", f'{data["total_stars"]} / {data["total_forks"]}', acc_3),
        ("ACTIVE SINCE", str(data["since_year"]), acc_1),
    ]

    kpi_svg: list[str] = []
    for idx, (label, value, color) in enumerate(kpi_cards):
        col = idx % 2
        row = idx // 2
        kx = col * 208
        ky = row * 68
        kpi_svg.append(
            f'<g transform="translate({kx}, {ky})">'
            f'<rect x="0" y="0" width="196" height="58" rx="10" fill="{panel_bg}" stroke="{panel_border}" stroke-width="1"/>'
            f'<rect x="0" y="12" width="3.5" height="34" rx="1.75" fill="{color}"/>'
            f'<text x="16" y="23" class="mono" font-size="10" font-weight="600" fill="{muted_c}" letter-spacing="0.8">{label}</text>'
            f'<text x="16" y="46" class="sans" font-size="20" font-weight="800" fill="{title_c}">{html.escape(value)}</text>'
            f"</g>"
        )

    uid = f"st_{theme}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 245" width="960" height="245" role="img" aria-label="GitHub Analytics for @{html.escape(data['username'])}">
  <defs>
    <linearGradient id="{uid}_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_a}"/>
      <stop offset="100%" stop-color="{bg_b}"/>
    </linearGradient>
    <linearGradient id="{uid}_acc" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{acc_1}"/>
      <stop offset="50%" stop-color="{acc_2}"/>
      <stop offset="100%" stop-color="{acc_3}"/>
    </linearGradient>
    <clipPath id="{uid}_barClip">
      <rect x="0" y="0" width="412" height="12" rx="6"/>
    </clipPath>
    <style>
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    </style>
  </defs>

  <rect x="1" y="1" width="958" height="243" rx="16" fill="url(#{uid}_bg)" stroke="{border}" stroke-width="1.3"/>
  <rect x="1" y="1" width="958" height="3.5" rx="2" fill="url(#{uid}_acc)"/>

  <!-- Header -->
  <text x="28" y="34" class="mono" font-size="11.5" font-weight="700" fill="{acc_1}" letter-spacing="1">LIVE GITHUB ANALYTICS · @{html.escape(data['username']).upper()}</text>
  <text x="932" y="34" text-anchor="end" class="mono" font-size="10.5" fill="{muted_c}">SYNCED {html.escape(data['updated_utc'])}</text>
  <line x1="28" y1="48" x2="932" y2="48" stroke="{border}" stroke-width="1"/>

  <!-- Left Panel: KPIs -->
  <g transform="translate(28, 66)">
    {''.join(kpi_svg)}
  </g>

  <!-- Vertical Divider -->
  <line x1="472" y1="66" x2="472" y2="214" stroke="{border}" stroke-width="1"/>

  <!-- Right Panel: Top Languages -->
  <g transform="translate(504, 66)">
    <text x="0" y="14" class="mono" font-size="11" font-weight="700" fill="{sub_c}" letter-spacing="0.9">TOP LANGUAGES (BY CODE BYTES)</text>
    <g transform="translate(0, 28)" clip-path="url(#{uid}_barClip)">
      <rect x="0" y="0" width="412" height="12" fill="{panel_bg}"/>
      {''.join(bar_rects)}
    </g>
    <g transform="translate(0, 58)">
      {''.join(legend_items)}
    </g>
  </g>

  <!-- Footer Note -->
  <text x="28" y="231" class="mono" font-size="9.5" fill="{muted_c}">Self-hosted zero-downtime generator (scripts/generate_stats.py · GitHub Actions)</text>
</svg>
"""


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    try:
        metrics = fetch_metrics(USERNAME)
    except Exception as exc:
        print(f"[ERROR] Failed to fetch GitHub API metrics: {exc}", file=sys.stderr)
        return 1

    for theme in ("dark", "light"):
        svg = render_svg(metrics, theme)
        out_path = OUT_DIR / f"stats-{theme}.svg"
        out_path.write_text(svg, encoding="utf-8")
        print(f"Generated {out_path}")

    print("Metrics summary:", json.dumps(metrics, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
