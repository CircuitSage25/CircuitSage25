"""Check local files, SVGs and badge destinations without requesting contact URLs."""
from pathlib import Path
import re
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET
from analytics import graphic, ranking, snapshot, source_sizes

for item in ('LICENSE', 'README.md', '.github/metadata.txt', '.gitignore'):
    assert Path(item).stat().st_size, item
for doc in Path('.').rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
        if link.startswith(('https://', '#')):
            continue
        if link.startswith('mailto:'):
            assert re.fullmatch(r'mailto:[^\s@]+@[^\s@]+\.[^\s@]+', link), 'Invalid mail link'
            continue
        path = doc.parent / link.split('#')[0]
        assert path.exists(), (doc, path)
        if path.suffix == '.svg':
            ET.parse(path)

markup = Path('README.md').read_text()
for asset in re.findall(r'(?:src|srcset)="(assets/[^"]+)"', markup):
    ET.parse(asset)
projects = snapshot()
# Count HDL only. Exclude automation, SPICE, build products and symlinks.
sample = {"truncated": False, "tree": [
    {"path": path, "size": size, "mode": "100644", "type": "blob"}
    for path, size in [("rtl/core.v", 110), ("rtl/constants.vh", 5), ("tb/check.sv", 39),
                       ("scripts/check.py", 37), ("spice/transfer.cir", 9),
                       ("build/netlist.v", 999), ("results/plot.py", 99), ("README.md", 70)]
]}
sample["tree"].append({"path": "alias.v", "size": 16, "type": "blob", "mode": "120000"})
try:
    source_sizes(dict(sample, truncated=True))
except ValueError:
    pass
else:
    raise AssertionError("Incomplete repository trees must be rejected")
assert ranking({"sample": source_sizes(sample)}) == (
    [("Verilog", 115), ("SystemVerilog", 39)], 154)
top, total = ranking(projects)
assert {lang for lang, _ in top} == {"Verilog", "SystemVerilog"}
assert top == sorted(top, key=lambda pair: pair[1], reverse=True)
assert "/scripts/" not in markup
analytics_section = markup.split('## Portfolio analytics', 1)[1].split('## ', 1)[0]
assert 'Python' not in analytics_section and 'SPICE' not in analytics_section
print('PASS project byte totals', total, [(lang, f'{n/total:.1%}') for lang, n in top])
assert 'HDL file counts' not in markup and 'HDL file breakdown' not in markup
for compact, name in ((False, 'portfolio-analytics.svg'), (True, 'portfolio-analytics-mobile.svg')):
    expected = graphic(projects, compact=compact)
    assert 'Python' not in expected and 'SPICE' not in expected
    assert 'source size' not in expected.lower() and 'source bytes' not in expected.lower()
    assert f'"assets/{name}"' in analytics_section
    assert (Path('assets') / name).read_text() == expected, name
    labels = [node.text for node in ET.fromstring(expected).findall('.//{*}text')]
    assert labels[:5] == ['Most Used Languages'] + [
        value for lang, n in top for value in (lang, f'{n/total:.1%}')
    ]
    assert [s for s in labels if s.endswith('%')] == [f'{n/total:.1%}' for _, n in top]
    assert not re.search(r'\d+ projects?\b', expected)
    assert ET.fromstring(expected).get('aria-label') in markup, name
print('PASS desktop and mobile analytics match the README and domain list')

groups = {
    'Primary languages': ['Verilog', 'SystemVerilog', 'Python', 'SPICE'],
    'Hardware / VLSI': ['Digital Design', 'RTL Design', 'FSM', 'FPGA roadmap'],
    'Verification': ['UVM', 'SVA', 'Functional Coverage'],
    'Simulation and debugging': ['Icarus Verilog', 'Verilator', 'GTKWave'],
    'Synthesis and analysis': ['Yosys', 'OpenSTA', 'OpenLane', 'ngspice'],
}
rows = re.findall(r'^\*\*(.+?)\*\*<br>\n(.+)$', markup, re.M)
assert [heading for heading, _ in rows] == list(groups)
pattern = r'\[!\[([^\]]+)\]\((assets/badges/[^)]+\.svg)\)\]\(([^)]+)\)'
for heading, line in rows:
    items = re.findall(pattern, line)
    assert [label for label, _, _ in items] == groups[heading], heading
    for label, path, href in items:
        assert href.startswith('https://github.com/CircuitSage25/'), href
        repo = urlsplit(href).path.split('/')[2]
        assert repo in projects or repo in {'CircuitSage25', 'ECE-Engineering-Portfolio'}, repo

links = re.findall(pattern, markup)
for label, path, _ in links:
    svg = ET.parse(path).getroot()
    assert svg.get('height') == '21' and svg.findtext('{*}title') == label, path
badges = {label: href for label, _, href in links}
assert len(badges) == len(links) == sum(map(len, groups.values())) + 3
assert urlsplit(badges['LinkedIn']).hostname in {'linkedin.com', 'www.linkedin.com'}
assert urlsplit(badges['Gmail']).scheme == 'mailto'
assert badges['GitHub'] == 'https://github.com/CircuitSage25'
print(f'PASS documentation, SVGs, {len(groups)} skill groups and {len(links)} linked badges')
