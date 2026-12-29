"""Refresh the portfolio snapshot with python3 scripts/analytics.py.

Keep the published design repositories beside this checkout. The chart counts
tracked HDL files by language. It does not use GitHub's byte-based language metric.
"""
from pathlib import Path
from subprocess import check_output
from xml.sax.saxutils import escape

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
    "SystemVerilog-Fundamentals",
    "SystemVerilog-OOP-Lab",
    "SystemVerilog-Assertions",
    "Constrained-Random-Verification",
    "Functional-Coverage-Lab",
    "Dual-Port-RAM-Verification",
    "UVM-Verification-Lab",
    "AXI4-Lite-Protocol-Verification",
    "Low-Power-RTL-Design",
)
DOMAINS = (
    ("Digital logic and RTL", "RAM · Low power"),
    ("Serial links", "UART · SPI · I²C"),
    ("SoC interfaces", "AXI4-Lite · CDC"),
    ("CMOS simulation", "Noise · Delay"),
    ("Design verification", "UVM · SVA"),
)


def read_snapshot():
    verilog = systemverilog = 0
    for name in PROJECTS:
        path = ROOT.parent / name
        files = check_output(["git", "ls-files"], cwd=path, text=True).splitlines()
        hdl = [f for f in files if f.startswith(("rtl/", "tb/", "synth/"))]
        assert any(f.startswith("rtl/") for f in hdl), name
        assert any(f.startswith("tb/") for f in hdl), name
        verilog += sum(f.endswith(".v") for f in hdl)
        systemverilog += sum(f.endswith(".sv") for f in hdl)
        summary = (path / "results/summary.txt").read_text().splitlines()
        passes = [line for line in summary if line.startswith("PASS ")]
        if "scripts/simulator.py" in files and "tb/bench.sv" in files:
            assert len(passes) == 1, name
            assert any(line.startswith("DETECTED ") for line in summary), name
            assert (path / "results/simulation.png").is_file(), name
            continue
        if "tb/check_v.v" in files:
            extra = (path / "results/verilog.txt").read_text().splitlines()
            assert extra[0] == "IEEE 1364-2005 | Icarus RTL and Yosys netlist"
            assert len(extra) == 2 and extra[1].startswith("PASS ")
        assert len(passes) == 3 and len(set(passes)) == 1, name
        detections = (path / "results/faults.txt").read_text().splitlines()
        assert len(detections) == 3 and all(s.startswith("DETECTED ") for s in detections)
    return verilog, systemverilog


def graphic(verilog, systemverilog, compact=False):
    total = verilog + systemverilog
    split = 362 * verilog / total
    width, height = (420, 432) if compact else (852, 210)
    second = "0 222" if compact else "432 0"
    label = (f"{verilog} Verilog files and {systemverilog} SystemVerilog files. "
             "Key ECE domains include " + ", ".join(name for name, _ in DOMAINS) + ".")
    domain_rows = "\n".join(
        f'      <g transform="translate(0 {77 + 27 * i})">'
        f'<circle cx="32" cy="-6" r="3.5" fill="#50e0cd"/>'
        f'<text x="46">{escape(name)}</text>'
        f'<text x="392" text-anchor="end" font-size="15" fill="#a9cbff">{escape(example)}</text></g>'
        for i, (name, example) in enumerate(DOMAINS)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{escape(label)}"
  width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<title>{escape(label)}</title>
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
      <text x="392" y="175">{systemverilog} files  ·  {systemverilog/total:.1%}</text>
    </g>
  </g>
  <g transform="translate({second})">
    <rect width="420" height="210" rx="14" fill="url(#bg)"/>
    <text x="28" y="44" font-size="23" font-weight="bold">Key ECE domains</text>
    <g font-size="17">
{domain_rows}
    </g>
  </g>
</g>
</svg>
"""


if __name__ == "__main__":
    snapshot = read_snapshot()
    for filename, compact in (("analytics.svg", False), ("analytics-mobile.svg", True)):
        (ROOT / "assets" / filename).write_text(graphic(*snapshot, compact=compact))
