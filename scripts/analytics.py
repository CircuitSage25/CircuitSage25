"""Refresh the portfolio snapshot with python3 scripts/analytics.py.

Keep the published design repositories beside this checkout. The chart counts
tracked HDL files by language. It does not use GitHub's byte-based language metric.
"""
from pathlib import Path
from subprocess import check_output
from math import pi

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = (
    "Verilog-Digital-Logic-Library",
    "Verilog-Arithmetic-Circuits",
    "Verilog-Sequential-Circuits",
    "HDLBits-Verilog-Solutions",
    "FSM-Design-Collection",
    "ALU32-RTL-Design",
    "UART-Controller-RTL",
    "SPI-I2C-Protocol-Controllers",
    "Asynchronous-FIFO-Design",
    "AXI4-Lite-Controller",
)
GOAL = 50


def read_snapshot():
    verilog = benches = runs = faults = 0
    for name in PROJECTS:
        path = ROOT.parent / name
        files = check_output(["git", "ls-files"], cwd=path, text=True).splitlines()
        implementations = [f for f in files if f.startswith("rtl/") and f.endswith(".v")]
        tests = [f for f in files if f.startswith("tb/") and f.endswith(".sv")]
        assert implementations and tests, name
        verilog += len(implementations)
        if "tb/check_v.v" in files:
            verilog += 1
            extra = (path / "results/verilog.txt").read_text().splitlines()
            assert extra[0] == "IEEE 1364-2005 | Icarus RTL and Yosys netlist"
            assert len(extra) == 2 and extra[1].startswith("PASS ")
            runs += 2
        benches += len(tests)
        summary = (path / "results/summary.txt").read_text().splitlines()
        passes = [s for s in summary if s.startswith("PASS ")]
        assert len(passes) == 3 and len(set(passes)) == 1, name
        runs += len(passes)
        detections = (path / "results/faults.txt").read_text().splitlines()
        assert len(detections) == 3 and all(s.startswith("DETECTED ") for s in detections)
        faults += len(detections)
    return verilog, benches, runs, faults


def graphic(verilog, benches, runs, faults, compact=False):
    total = verilog + benches
    count = len(PROJECTS)
    split = 362 * verilog / total
    width, height = (420, 432) if compact else (852, 210)
    second = "0 222" if compact else "432 0"
    arc = 2 * pi * 54
    label = (f"{verilog} Verilog files and {benches} SystemVerilog testbenches. "
             f"{count} of {GOAL} projects published, {runs} passing runs, "
             f"{faults} test faults detected.")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}"
  width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<title>{label}</title>
<defs>
  <linearGradient id="bg" x2="1" y2=".4"><stop stop-color="#09172b"/><stop offset="1" stop-color="#102643"/></linearGradient>
  <clipPath id="track"><rect x="28" y="81" width="364" height="14" rx="7"/></clipPath>
</defs>
<g font-family="Arial, DejaVu Sans, sans-serif" fill="#f0f6ff">
  <rect width="420" height="210" rx="14" fill="url(#bg)"/>
  <text x="28" y="44" font-size="23" font-weight="bold">HDL file breakdown</text>
  <text x="392" y="43" text-anchor="end" font-size="16" fill="#b2c9e6">{total} files</text>
  <g clip-path="url(#track)">
    <rect x="28" y="81" width="{split:.2f}" height="14" fill="#50e0cd"/>
    <rect x="{30+split:.2f}" y="81" width="{362-split:.2f}" height="14" fill="#559aff"/>
  </g>
  <g font-size="18">
    <circle cx="34" cy="131" r="6" fill="#50e0cd"/><text x="51" y="137">Verilog</text>
    <circle cx="34" cy="169" r="6" fill="#559aff"/><text x="51" y="175">SystemVerilog</text>
    <g text-anchor="end" fill="#c6daf2">
      <text x="392" y="137">{verilog} files  ·  {verilog/total:.1%}</text>
      <text x="392" y="175">{benches} files  ·  {benches/total:.1%}</text>
    </g>
  </g>
  <g transform="translate({second})">
    <rect width="420" height="210" rx="14" fill="url(#bg)"/>
    <text x="28" y="44" font-size="23" font-weight="bold">Portfolio progress</text>
    <g fill="none" stroke-width="10">
      <circle cx="87" cy="126" r="54" stroke="#244368"/>
      <circle cx="87" cy="126" r="54" stroke="#50e0cd" stroke-linecap="round"
        stroke-dasharray="{arc*count/GOAL:.2f} {arc:.2f}" transform="rotate(-90 87 126)"/>
    </g>
    <text x="87" y="135" text-anchor="middle" font-size="28" font-weight="bold">{count/GOAL:.0%}</text>
    <text x="170" y="104" font-size="23" font-weight="bold">{count} of {GOAL} published</text>
    <g font-size="17" fill="#c6daf2">
      <text x="170" y="140">{runs} simulation runs passed</text>
      <text x="170" y="169">{faults} injected faults caught</text>
    </g>
  </g>
</g>
</svg>
"""


if __name__ == "__main__":
    snapshot = read_snapshot()
    for filename, compact in (("analytics.svg", False), ("analytics-mobile.svg", True)):
        (ROOT / "assets" / filename).write_text(graphic(*snapshot, compact=compact))
