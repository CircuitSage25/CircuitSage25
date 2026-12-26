"""Check local files, SVGs and badge destinations without requesting contact URLs."""
from pathlib import Path
import re
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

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
badges = dict(re.findall(r'\[!\[([^\]]+)\]\(assets/badges/[^)]+\)\]\(([^)]+)\)', markup))
assert set(badges) == {'Verilog', 'SystemVerilog', 'FPGA roadmap', 'RTL Design',
                       'Digital Design', 'FSM', 'LinkedIn', 'Gmail', 'GitHub'}
assert urlsplit(badges['LinkedIn']).hostname in {'linkedin.com', 'www.linkedin.com'}
assert urlsplit(badges['Gmail']).scheme == 'mailto'
assert badges['GitHub'] == 'https://github.com/CircuitSage25'
print('PASS documentation, SVGs and nine linked badges')
