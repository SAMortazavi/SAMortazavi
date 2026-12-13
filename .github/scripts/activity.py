"""Refresh the two profile graphics with Python 3.10+ and GitHub's GraphQL API."""

import json
import os
import math
from collections import Counter
from datetime import date, datetime, timezone
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree

ASSETS = Path(__file__).resolve().parents[2] / "assets" / "profile"
OWNER = "SAMortazavi"
QUERY = """
query Profile($owner: String!, $after: String) {
  user(login: $owner) {
    createdAt
    repositories(first: 100, after: $after, privacy: PUBLIC, isFork: false,
                 ownerAffiliations: [OWNER]) {
      nodes { id stargazerCount primaryLanguage { name } }
      pageInfo { endCursor hasNextPage }
    }
  }
}
"""


CALENDAR = """
query Year($owner: String!, $start: DateTime!, $end: DateTime!) {
  user(login: $owner) {
    contributionsCollection(from: $start, to: $end) {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}
"""


def query(document, variables):
    token = os.environ.get("GH_TOKEN")
    if not token:
        raise RuntimeError("Set GH_TOKEN or use the included GitHub Actions workflow.")
    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": document, "variables": {"owner": OWNER, **variables}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    with urlopen(request, timeout=30) as reply:
        result = json.load(reply)
    if result.get("errors"):
        raise RuntimeError("GitHub query failed. Keeping the last successful charts.")
    return result["data"]["user"]


def fetch(now=None):
    now = now or datetime.now(timezone.utc)
    repositories, after, days = {}, None, {}
    while True:
        user = query(QUERY, {"after": after})
        page = user["repositories"]
        repositories.update({repo["id"]: repo for repo in page["nodes"]})
        if not page["pageInfo"]["hasNextPage"]:
            break
        after = page["pageInfo"]["endCursor"]

    joined = date.fromisoformat(user["createdAt"][:10])
    # Each query covers one calendar year. Ignore padding days outside it.
    for year in range(joined.year, now.year+1):
        end = min(now, datetime(year, 12, 31, 23, 59, 59, tzinfo=timezone.utc))
        profile = query(CALENDAR, {"start": f"{year}-01-01T00:00:00Z",
                                   "end": end.strftime("%Y-%m-%dT%H:%M:%SZ")})
        weeks = profile["contributionsCollection"]["contributionCalendar"]["weeks"]
        for week in weeks:
            for cell in week["contributionDays"]:
                day = date.fromisoformat(cell["date"])
                if day.year == year and joined <= day <= now.date():
                    days[day] = cell["contributionCount"]
    if len(days) != (now.date()-joined).days+1:
        raise ValueError("Incomplete history. Keeping the previous charts.")
    return days, list(repositories.values())


def label(x, y, value, size, color="#eaf4ff", weight=500, anchor="start"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}">{escape(str(value))}</text>')


def box(x, y, w, h, color, radius=3):
    return (f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h}" '
            f'rx="{radius}" fill="{color}"/>')


def chart(days, repos, compact=False):
    first, last = min(days), max(days)
    if not repos or (last-first).days + 1 != len(days):
        raise ValueError("Missing or incomplete public data. Previous graphics retained.")
    years = range(first.year, last.year+1)
    w, h = (680, 673) if compact else (1120, 488)
    pad, end = (32, 648) if compact else (42, 1078)
    width = end - pad
    start_y, step_y = (318, 31) if compact else (201, 28)
    h += (len(years)-5)*step_y
    left = pad + 73
    stride = (width-146)/53
    colors = ("#16304b", "#21619d", "#238fdd", "#60c9ff", "#abebff")
    stars = sum(r["stargazerCount"] for r in repos)
    totals = [(sum(days.values()), "Contributions"), (sum(v > 0 for v in days.values()), "Active days"),
              (len(repos), "Original repos"), (stars, "Stars received")]
    counts = Counter((r.get("primaryLanguage") or {}).get("name") for r in repos)
    counts.pop(None, None)
    top = sorted(counts.items(), key=lambda t: (-t[1], t[0]))[:3]
    if sum(counts.values()) > sum(k for _, k in top):
        top.append(("Other", sum(counts.values())-sum(k for _, k in top)))
    palette = ("#82dcff", "#409dff", "#3873da", "#7891b3")
    period = f"Updated {last.day} {last:%b %Y}"
    summary = ". ".join(f"{a} {b.lower()}" for a,b in totals)
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="title" font-family="Arial, Helvetica, sans-serif">',
        f'<title id="title">Since {first.year}. {period}. {escape(summary)}. Public repositories excluding forks.</title>',
        """<defs>
<linearGradient id="back" x2="95%" y2="65%"><stop stop-color="#07111f"/><stop offset="1" stop-color="#0a2039"/></linearGradient>
<linearGradient id="shine"><stop stop-color="#6fcfff" stop-opacity="0"/><stop offset="1" stop-color="#b6edff" stop-opacity=".16"/></linearGradient>
</defs>
<style>
@keyframes rise{0%,100%{opacity:.84}50%{opacity:1}}
@keyframes sweep{0%{transform:translateX(-22%)}88%,100%{transform:translateX(112%)}}
@media (prefers-reduced-motion:no-preference){.line{animation:rise 3.8s ease-in-out infinite}.sweep{animation:sweep 14s linear infinite}}
</style>""",
        box(0, 0, w, h, "url(#back)", 25),
        label(pad, 47, f"SINCE {first.year}", 21, "#8bd5ff", 700),
        label(end, 47, period, 21 if compact else 19, "#b2cee8", 500, "end"),
    ]
    for i, (count, name) in enumerate(totals):
        x = pad + (i % 2)*332 if compact else pad + i*268
        y = 114 + (i // 2)*104 if compact else 114
        lines.extend([label(x, y, f"{count:,}", 50, "#f5faff", 700),
                      label(x, y+31, name, 23 if compact else 21, "#a9c8e8")])
    # Consecutive seven-day bins within each calendar year. The final bin is partial.
    grid = Counter()
    for day, count in days.items():
        grid[day.year, (day.timetuple().tm_yday-1)//7] += count
    peak = math.log1p(max(1, max(grid.values())))
    for month in range(1, 13, 3 if compact else 1):
        d = date(2025, month, 1)
        x = left + stride * (d.timetuple().tm_yday-1)/7
        lines.append(label(round(x), start_y-10, d.strftime("%b"), 18 if compact else 16, "#9cbdda"))
    for row, year in enumerate(years):
        top_y = start_y+row*step_y
        text_y = top_y + (19 if compact else 17)
        lines.append(label(pad, text_y, year, 21 if compact else 18, "#c8ddf6"))
        total = sum(grid[year, i] for i in range(53))
        lines.append(label(end, text_y, f"{total:,}", 21 if compact else 19, "#a2e3ff", 700, "end"))
        for week in range(53):
            if (year, week) not in grid:
                continue
            count = grid[year, week]
            index = 0 if count==0 else max(1, round(4*math.log1p(count)/peak))
            lines.append(box(left+week*stride, top_y, stride-2.5, step_y-6, colors[index], 2.5))
    gh = len(years)*step_y
    lines += [f'<clipPath id="grid"><rect x="{left}" y="{start_y}" width="{width-146}" height="{gh}"/></clipPath>',
              f'<g clip-path="url(#grid)"><g class="sweep">{box(-140,start_y,140,gh,"url(#shine)",0)}</g></g>']
    y = start_y+gh+(62 if compact else 59)
    lines.append(label(pad, y-18, "Primary language by repository", 22 if compact else 18, "#c6ddf7", 600))
    lines.append(f'<g class="line" style="transform-origin:{pad}px {y}px">')
    pos = pad
    for i, (_, value) in enumerate(top):
        length = value*width/sum(counts.values())
        lines.append(box(pos, y, max(1,length-3), 9, palette[i], 4))
        pos += length
    lines.append('</g>')
    for i,(name, value) in enumerate(top):
        x = pad + (i % 2)*332 if compact else pad + i*268
        y0 = y+51+(i//2)*45 if compact else y+45
        shown = name if len(name)<=17 else name[:15]+"…"
        lines += [box(x, y0-13, 13, 13, palette[i], 6.5),
                  label(x+23, y0, f"{shown} · {value}", 22 if compact else 19, "#dceeff", 500)]
    return "\n".join(lines)+"\n</svg>\n"


def main():
    days, repos = fetch()
    charts = {"activity.svg": chart(days, repos), "activity-small.svg": chart(days, repos, True)}
    for name, svg in list(charts.items()):
        still = svg.split("<style>")[0] + svg.split("</style>")[1]
        charts[name.replace(".svg", "-still.svg")] = still
    for content in charts.values():
        ElementTree.fromstring(content)
    for name, content in charts.items():
        (ASSETS/name).write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
