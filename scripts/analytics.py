"""Build the profile cards from measured source bytes in public ECE projects.

Run python3 scripts/analytics.py --refresh with an authenticated GitHub CLI.
Measure authored designs, firmware and verification code in the five
portfolio languages on public default branches. Count Arduino .ino as
C++, C headers as C and processor test programs as Assembly. Skip build
outputs, vendored code and automation. A file contributes once per project.
The percentages describe these five languages, including test harnesses.
"""
import argparse
from collections import Counter
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "scripts/languages.json"
OWNER = "CircuitSage25"
LANGUAGES = {
    "C": ("#28a489", {".c", ".h"}),
    "C++": ("#ef527e", {".cpp", ".cc", ".cxx", ".hpp", ".ino"}),
    "Assembly": ("#e67d32", {".asm", ".s"}),
    "Verilog": ("#f1df5c", {".v", ".vh"}),
    "SystemVerilog": ("#327dc1", {".sv", ".svh"}),
}
SKIP = {"vendor", "third_party", "build", "results", "evidence", "generated", ".venv", "scripts", ".github"}
INDEXES = {OWNER, "ECE-Engineering-Portfolio"}
DOMAINS = (
    ("Digital RTL", "FPGA · RISC-V"),
    ("Interfaces", "UART · SPI · AXI4-Lite"),
    ("Physical design", "SKY130 · STA"),
    ("CMOS simulation", "Noise · Delay"),
    ("Design verification", "UVM · SVA"),
    ("Embedded systems", "FreeRTOS · AVR"),
    ("Communications", "OFDM · QAM · BER"),
)


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True))


def source_sizes(tree):
    if tree["truncated"]:
        raise ValueError("Cannot use an incomplete repository tree")
    sizes = Counter()
    for entry in tree["tree"]:
        path = PurePosixPath(entry["path"])
        if entry["type"] != "blob" or entry["mode"] == "120000" or SKIP.intersection(path.parts):
            continue
        for language, (_, extensions) in LANGUAGES.items():
            if path.suffix.lower() in extensions and entry["size"]:
                sizes[language] += entry["size"]
                break
    return dict(sizes)


def snapshot(refresh=False):
    if refresh:
        repos = {}
        page = 1
        while True:
            entries = api(f"users/{OWNER}/repos?type=owner&per_page=100&page={page}")
            for repo in entries:
                if not repo["private"] and not repo["fork"] and repo["name"] not in INDEXES:
                    name = repo["name"]
                    branch = repo["default_branch"]
                    tree = api(f"repos/{OWNER}/{name}/git/trees/{branch}?recursive=1")
                    repos[name] = source_sizes(tree)
            if len(entries) < 100:
                break
            page += 1
    else:
        repos = json.loads(SNAPSHOT.read_text())
    if not any(repos.values()) or any(
        name not in LANGUAGES or type(size) is not int or size <= 0
        for languages in repos.values() for name, size in languages.items()
    ):
        raise ValueError("Expected positive GitHub language byte counts")
    ranking(repos)
    if refresh:
        SNAPSHOT.write_text(json.dumps(repos, sort_keys=True, indent=2) + "\n")
    return repos


def ranking(projects):
    totals = Counter()
    for sizes in projects.values():
        totals.update(sizes)
    if not all(totals[name] for name in LANGUAGES):
        raise ValueError("Every listed language must have measured source bytes")
    return sorted(totals.items(), key=lambda row: (-row[1], row[0])), sum(totals.values())


def graphic(projects, compact=False):
    counts, total = ranking(projects)
    width, height = (420, 460) if compact else (852, 224)
    second = "0 236" if compact else "432 0"
    summary = ", ".join(f"{name} {n / total:.1%}" for name, n in counts)
    label = escape("Most Used Languages. "
                   + summary + ". Key ECE domains include "
                   + ", ".join(name for name, _ in DOMAINS) + ".")
    bars, rows = [], []
    offset = 0
    for i, (name, n) in enumerate(counts):
        color = LANGUAGES[name][0]
        x = 26 + 368 * offset / total
        bars.append(f'    <rect x="{x:.2f}" y="61" width="{368*n/total:.2f}" height="11" fill="{color}"/>')
        offset += n
        left, right = 26, 394
        y = 98 + i * 27
        rows.append(f'    <circle cx="{left+6}" cy="{y-5}" r="6" fill="{color}"/>'
                    f'<text x="{left+21}" y="{y}">{escape(name)}</text>'
                    f'<text x="{right}" y="{y}" text-anchor="end" class="muted">{n/total:.1%}</text>')
    domains = []
    for i, (name, example) in enumerate(DOMAINS):
        y = 62 + i * 24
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
  <clipPath id="track"><rect x="26" y="61" width="368" height="11" rx="5.5"/></clipPath>
</defs>
<g font-size="17">
  <rect class="card" x="0.5" y="0.5" width="419" height="223" rx="10"/>
  <text class="title" x="26" y="38">Most Used Languages</text>
  <g clip-path="url(#track)">
{chr(10).join(bars)}
  </g>
  <g>
{chr(10).join(rows)}
  </g>
  <g transform="translate({second})">
    <rect class="card" x="0.5" y="0.5" width="419" height="223" rx="10"/>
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
        r'<img src="assets/portfolio-analytics\.svg" alt="[^"]*"',
        f'<img src="assets/portfolio-analytics.svg" alt="{escape(label)}"',
        readme.read_text(),
    )
    if replacements != 1:
        raise ValueError("Expected one desktop analytics image in README.md")
    (ROOT / "assets/portfolio-analytics.svg").write_text(desktop)
    (ROOT / "assets/portfolio-analytics-mobile.svg").write_text(graphic(projects, compact=True))
    readme.write_text(markup)
