"""Prepare static GitHub Pages output with no extra first-screen scan.js request."""
import argparse
import shutil
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('output', type=Path)
args = parser.parse_args()
output = args.output.resolve()
if output.exists() or output == root:
    raise SystemExit('Output must be a new directory')
html = (root / 'index.html').read_text(encoding='utf-8')
script = (root / 'scan.js').read_text(encoding='utf-8')
marker = '<script src="scan.js"></script>'
if html.count(marker) != 1 or '</script' in script.lower():
    raise SystemExit('Unsafe or unexpected script marker; review the HTML integration')
output.mkdir(parents=True)
(output / 'index.html').write_text(html.replace(marker, '<script>\n' + script + '\n</script>'), encoding='utf-8')
for path in root.iterdir():
    if path.is_file() and path.suffix in {'.png', '.svg', '.css', '.webmanifest', '.js'}:
        shutil.copy2(path, output / path.name)
shutil.copytree(root / 'ocr', output / 'ocr')
print('Built pages: ' + str(output))
