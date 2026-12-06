from argparse import ArgumentParser
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
from subprocess import run

from highlight import highlight

root = Path(__file__).resolve().parents[1]
parser = ArgumentParser()
parser.add_argument('--php', default='php')
args = parser.parse_args()
rendered = run([args.php, str(root / 'tools/render-examples.php')], cwd=root,
	capture_output=True, check=True).stdout.decode('utf-8').replace('\r\n', '\n')
examples = {}
for example, lang, content in re.findall(r'<code data-example="([^"]+)" data-language="([^"]+)">(.*?)</code>', rendered, re.S):
	source = unescape(re.sub(r'</?span(?: [^>]*)?>', '', content))
	variants = [source]
	if example == 'aside_nav':
		# The live demo still uses the underscored ID. Do not change its markup.
		variants.append(source.replace('id="aside-nav"', 'id="aside_nav"').replace('href="#aside-nav"', 'href="#aside_nav"'))
	for variant in variants:
		digest = sha256(f'{lang}\n{variant}'.encode()).hexdigest()
		examples[digest] = highlight(variant, lang)
if not examples:
	raise RuntimeError('No documentation snippets captured')
(root / 'private/libs/snippets.json').write_text(
	json.dumps(examples, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8', newline='\n'
)
for name, extension in [('css', 'css'), ('javascript', 'js')]:
	directory = root / 'web' / name
	source = '\n'.join(path.read_text(encoding='utf-8') for path in sorted((directory / 'web').glob(f'*.{extension}')))
	(directory / f'web.min.{extension}').write_text(source, encoding='utf-8', newline='\n')
print(f'Built {len(examples)} distinct documentation examples.')
