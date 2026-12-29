"""Build the two profile cards with python3 scripts/analytics.py.

Use --refresh with an authenticated GitHub CLI to update the saved language
data. Each published design counts once. GitHub's largest language by bytes
determines the primary language, except for the SPICE lab, where GitHub
reports no language. Check its actual inverter netlist during refresh.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "scripts/languages.json"
OWNER = "CircuitSage25"
COLORS = {"Verilog": "#e56612", "SystemVerilog": "#3178cf", "SPICE": "#8b68dc"}
DOMAINS = (
    ("Digital logic and RTL", "RAM · Low power"),
    ("Serial links", "UART · SPI · I²C"),
    ("SoC interfaces", "AXI4-Lite · CDC"),
    ("CMOS simulation", "Noise · Delay"),
    ("Design verification", "UVM · SVA"),
)


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True))


def read_language(name):
    url = f"repos/{OWNER}/{name}"
    languages = api(f"{url}/languages")
    if name == "CMOS-Circuit-Simulation" and not languages:
        circuit = api(f"{url}/contents/spice/inverter.cir")
        if circuit["size"] > 0:
            return "SPICE"
    if not languages:
        raise ValueError(f"GitHub has not classified {name}")
    return max(languages, key=languages.get)


def snapshot(refresh=False):
    projects = json.loads(SNAPSHOT.read_text())
    if refresh:
        with ThreadPoolExecutor(4) as pool:
            projects = dict(zip(projects, pool.map(read_language, projects)))
    if not projects or not set(projects.values()) <= COLORS.keys():
        raise ValueError("Check language data and extend the chart palette if needed")
    if refresh:
        SNAPSHOT.write_text(json.dumps(projects, indent=2) + "\n")
    return projects


def graphic(projects, compact=False):
    counts = Counter(projects.values()).most_common()
    total = len(projects)
    width, height = (420, 432) if compact else (852, 210)
    second = "0 222" if compact else "432 0"
    summary = ", ".join(f"{name} {n / total:.0%}" for name, n in counts)
    label = escape(f"Most Used Languages by primary language across {total} projects. "
                   + summary + ". Key ECE domains include "
                   + ", ".join(name for name, _ in DOMAINS) + ".")
    bars, rows = [], []
    offset = 0
    for i, (name, n) in enumerate(counts):
        color = COLORS[name]
        x = 26 + 368 * offset / total
        bars.append(f'    <rect x="{x:.2f}" y="80" width="{368*n/total:.2f}" height="11" fill="{color}"/>')
        offset += n
        y = 120 + i * 31
        rows.append(f'    <circle cx="33" cy="{y-5}" r="6.5" fill="{color}"/>'
                    f'<text x="50" y="{y}">{escape(name)}</text>'
                    f'<text x="317" y="{y}" text-anchor="end" font-size="15" class="muted">{n} {"project" if n==1 else "projects"}</text>'
                    f'<text x="394" y="{y}" text-anchor="end" font-weight="bold">{n/total:.0%}</text>')
    domains = []
    for i, (name, example) in enumerate(DOMAINS):
        y = 76 + i * 27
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
    .card {{ fill:#101a2a; stroke:#304257 }}
    .title {{ fill:#68adff }}
    text {{ fill:#edf4ff }}
    .muted {{ fill:#b5c9df }}
  }}
</style>
<defs>
  <clipPath id="track"><rect x="26" y="80" width="368" height="11" rx="5.5"/></clipPath>
</defs>
<g font-size="17">
  <rect class="card" x="0.5" y="0.5" width="419" height="209" rx="10"/>
  <text class="title" x="26" y="38">Most Used Languages</text>
  <text class="muted" x="26" y="62" font-size="15">Primary language across {total} projects</text>
  <g clip-path="url(#track)">
{chr(10).join(bars)}
  </g>
{chr(10).join(rows)}
  <g transform="translate({second})">
    <rect class="card" x="0.5" y="0.5" width="419" height="209" rx="10"/>
    <text class="title" x="26" y="38">Key ECE domains</text>
{chr(10).join(domains)}
  </g>
</g>
</svg>
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="query GitHub for the projects in languages.json")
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
