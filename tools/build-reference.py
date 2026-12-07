from argparse import ArgumentParser
from html import unescape
from pathlib import Path
import json
import re
from subprocess import run
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parents[1]
parser = ArgumentParser()
parser.add_argument('--php', default='php')
args = parser.parse_args()
pages = json.loads(run([args.php, str(root / 'tools/render-reference.php')],
	capture_output=True, check=True).stdout)
version = re.search(r"->version = '([0-9]+)'", (root / 'private/libs/app_controller.php').read_text(encoding='utf-8'))[1]
origin = 'https://css.kumbia.app'
web = root / 'web'
def url(slug):
	return f'{origin}/contents/{slug}'

def prose(markup, preserve_code=False):
	if preserve_code:
		markup = re.sub(r'</?code(?:\s[^>]*)?>', '`', markup, flags=re.I)
	return ' '.join(unescape(re.sub(r'<[^>]+>', '', markup)).split())

sitemap = ET.Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
lines = [
	f'# KumbiaCSS reference ({version})', '',
	'KumbiaCSS styles native HTML without classes or client-side JavaScript.', '',
	f'- [Start in 2 minutes]({url("quick_start")})',
	f'- [Download the stylesheet]({origin}/css/kumbia.min.css)', '', '## Contents', '',
]
for slug, label, _ in pages:
	ET.SubElement(ET.SubElement(sitemap, 'url'), 'loc').text = url(slug)
	lines.append(f'- [{label}]({url(slug)})')
for slug, label, html in pages:
	lines += ['', f'## {label}', '', url(slug), '']
	# A view supplies both native examples and the rendered code examples.
	tags = 'h[2-4]|p|pre|li' if slug == 'quick_start' else 'h[2-4]|p|pre'
	for match in re.finditer(rf'<({tags})(?:\s[^>]*)?>(.*?)</\1>', html, re.S | re.I):
		tag, body = match.groups()
		if tag.lower() == 'pre':
			sample = re.fullmatch(r'<code[^>]*data-language="([a-z]+)"[^>]*>(.*?)</code>', body.strip(), re.S)
			if not sample:
				continue
			language, source = sample.groups()
			source = unescape(re.sub(r'</?span(?: [^>]*)?>', '', source)).strip()
			fence = '`' * max(3, max((len(t) + 1 for t in re.findall(r'`+', source)), default=3))
			lines += [f'{fence}{language}', source, fence, '']
		else:
			value = prose(body, preserve_code=True)
			if value:
				lines += [('### ' if tag.lower().startswith('h') else '- ' if tag.lower() == 'li' else '') + value, '']
ET.indent(sitemap)
(web / 'sitemap.xml').write_bytes(ET.tostring(sitemap, encoding='utf-8', xml_declaration=True) + b'\n')
(web / 'reference.md').write_text('\n'.join(lines).rstrip() + '\n', encoding='utf-8', newline='\n')
