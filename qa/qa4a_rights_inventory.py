"""Asset use and registration scope check, not a legal opinion or rights provenance proof."""
from pathlib import Path
import csv,collections
root=Path(__file__).resolve().parents[1]
with (root/'registry'/'asset_rights.tsv').open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
assert len({r['id'] for r in rows})==len(rows)
local=[r for r in rows if 'link' not in r['use'].lower()];assert [r['id'] for r in local]==['AS-004']
files=collections.Counter(p.suffix for p in (root/'assets').rglob('*') if p.is_file());assert files=={'.svg':446,'.py':13}
print(f'{len(rows)} rights registrations; {len(rows)-1} link-only records; AS-004 local original-artwork declaration; {files[".svg"]} local SVGs; {files[".py"]} generation scripts; no other asset files. No legal/third-party text copyright clearance claimed.')
