"""Build both profile cards with python3 scripts/analytics.py.

Run with --refresh and an authenticated GitHub CLI to update the snapshot.
Count the bytes GitHub Linguist reports across public, non-fork repositories.
All languages contribute to the denominator, even when outside the top five.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "scripts/languages.json"
OWNER = "CircuitSage25"
COLORS = ("#f1df5c", "#327dc1", "#9752bf", "#e75531", "#3986a8")
DOMAINS = (
    ("Digital RTL", "RAM · RISC-V"),
    ("Interfaces", "UART · SPI · AXI4-Lite"),
    ("Physical design", "SKY130 · STA"),
    ("CMOS simulation", "Noise · Delay"),
    ("Design verification", "UVM · SVA"),
)


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True))


def snapshot(refresh=False):
    if refresh:
        repos = {}
        page = 1
        while True:
            entries = api(f"users/{OWNER}/repos?type=owner&per_page=100&page={page}")
            for repo in entries:
                if not repo["private"] and not repo["fork"]:
                    name = repo["name"]
                    repos[name] = api(f"repos/{OWNER}/{name}/languages")
            if len(entries) < 100:
                break
            page += 1
    else:
        repos = json.loads(SNAPSHOT.read_text())
    if not any(repos.values()) or any(
        not isinstance(size, int) or size <= 0
        for languages in repos.values() for size in languages.values()
    ):
        raise ValueError("Expected positive GitHub language byte counts")
    if refresh:
        SNAPSHOT.write_text(json.dumps(repos, sort_keys=True, indent=2) + "\n")
    return repos


def ranking(projects):
    totals = Counter()
    for languages in projects.values():
        totals.update(languages)
    ranked = sorted(totals.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:5], sum(totals.values())


def graphic(projects, compact=False):
    counts, total = ranking(projects)
    width, height = (420, 442) if compact else (852, 190)
    second = "0 252" if compact else "432 0"
    summary = ", ".join(f"{name} {n / total:.1%}" for name, n in counts)
    rest = total - sum(n for _, n in counts)
    if rest:
        summary += f", other languages {rest / total:.1%}"
    label = escape("Most Used Languages by GitHub language bytes. "
                   + summary + ". Key ECE domains include "
                   + ", ".join(name for name, _ in DOMAINS) + ".")
    bars, rows = [], []
    offset = 0
    for i, (name, n) in enumerate(counts):
        color = COLORS[i]
        x = 26 + 368 * offset / total
        bars.append(f'    <rect x="{x:.2f}" y="60" width="{368*n/total:.2f}" height="11" fill="{color}"/>')
        offset += n
        column, row = (0, i) if compact else divmod(i, 3)
        left, right = (26, 394) if compact else ((26, 221), (248, 394))[column]
        y = 102 + row * 29 if compact else 101 + row * 32
        rows.append(f'    <circle cx="{left+6}" cy="{y-5}" r="6" fill="{color}"/>'
                    f'<text x="{left+21}" y="{y}">{escape(name)}</text>'
                    f'<text x="{right}" y="{y}" text-anchor="end" class="muted">{n/total:.1%}</text>')
    domains = []
    for i, (name, example) in enumerate(DOMAINS):
        y = 68 + i * 24
        domains.append(f'    <circle cx="31" cy="{y-5}" r="3.5" fill="#14a49a"/>'
                       f'<text x="45" y="{y}">{escape(name)}</text>'
                       f'<text x="394" y="{y}" text-anchor="end" font-size="15" class="muted">{escape(example)}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}"
  width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<title>{label}</title>
<style>
  .card {{ fill:#ffffff; stroke:#d0d7de }}
  .title {{ font-weight:700; font-size:22px; fill:#2069cb }}
  text {{ font-family:Arial,DejaVu Sans,sans-serif; fill:#26364a; font-variant-numeric:tabular-nums }}
  .muted {{ fill:#55657a }}
  @media (prefers-color-scheme:dark) {{
    .card {{ fill:#0d1117; stroke:#3d444d }}
    .title {{ fill:#58a6ff }}
    text {{ fill:#edf4ff }}
    .muted {{ fill:#c9d1d9 }}
  }}
</style>
<defs>
  <clipPath id="track"><rect x="26" y="60" width="368" height="11" rx="5.5"/></clipPath>
</defs>
<g font-size="17">
  <rect class="card" x="0.5" y="0.5" width="419" height="{239 if compact else 189}" rx="10"/>
  <text class="title" x="26" y="38">Most Used Languages</text>
  <g clip-path="url(#track)">
    <rect x="26" y="60" width="368" height="11" fill="#737e8d"/>
{chr(10).join(bars)}
  </g>
  <g font-size="{17 if compact else 16}">
{chr(10).join(rows)}
  </g>
  <g transform="translate({second})">
    <rect class="card" x="0.5" y="0.5" width="419" height="189" rx="10"/>
    <text class="title" x="26" y="38">Key ECE domains</text>
{chr(10).join(domains)}
  </g>
</g>
</svg>
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="refresh language bytes for owned public repositories")
    projects = snapshot(parser.parse_args().refresh)
    desktop = graphic(projects)
    label = ET.fromstring(desktop).get("aria-label")
    readme = ROOT / "README.md"
    markup, replacements = re.subn(
        r'<img src="assets/analytics\.svg" alt="[^"]*"',
        f'<img src="assets/analytics.svg" alt="{escape(label)}"',
        readme.read_text(),
    )
    if replacements != 1:
        raise ValueError("Expected one desktop analytics image in README.md")
    (ROOT / "assets/analytics.svg").write_text(desktop)
    (ROOT / "assets/analytics-mobile.svg").write_text(graphic(projects, compact=True))
    readme.write_text(markup)
