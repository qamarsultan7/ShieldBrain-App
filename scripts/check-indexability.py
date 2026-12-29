"""Check sitemap pages locally; add --live to inspect public HTTP responses."""
import argparse
import json
from pathlib import Path
import re
import shutil
from urllib.parse import urljoin, urlsplit, unquote
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1] / 'website'
BASE = 'https://shieldbrain-app.lunarforge.dev/'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--live', action='store_true')
parser.add_argument('--pages-dir', type=Path, help='Write a GitHub Pages copy to a new directory after validation')
args = parser.parse_args()
urls = [node.text for node in ET.parse(ROOT / 'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
errors = []
if len(set(urls)) != len(urls):
    errors.append('Duplicate sitemap URLs')
if BASE not in urls:
    errors.append('The homepage is missing from the sitemap')
if (ROOT / 'CNAME').read_text().strip() != urlsplit(BASE).hostname:
    errors.append('CNAME does not match the production domain')
robots = RobotFileParser()
robots.parse((ROOT / 'robots.txt').read_text(encoding='utf-8').splitlines())
if BASE + 'sitemap.xml' not in (robots.site_maps() or []):
    errors.append('robots.txt is missing the production sitemap')
links = {url: set() for url in urls}
pages = {}
for url in urls:
    if not url.startswith(BASE):
        errors.append(f'{url}: wrong domain')
    for bot in ('Googlebot', 'Bingbot'):
        if not robots.can_fetch(bot, url):
            errors.append(f'{url}: robots.txt blocks {bot}')
    relative = unquote(urlsplit(url).path).lstrip('/')
    path = ROOT / (relative + 'index.html' if not relative or relative.endswith('/') else relative)
    if not path.is_file():
        errors.append(f'{url}: missing file')
        continue
    html = path.read_text(encoding='utf-8')
    # A browser opening a file:// URL lists a folder instead of serving its index.
    # Keep explicit filenames in the source, then test the exact HTML Pages serves.
    for href in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', html, re.I):
        destination = urlsplit(href)
        if not destination.scheme and not destination.netloc and destination.path.endswith('/'):
            errors.append(f'{url}: add index.html for local navigation to {href}')
    html = re.sub(r'(<a\b[^>]*?\bhref="(?:[\w.-]+/)+)index\.html(?=[#?"])', r'\1', html)
    pages[path.relative_to(ROOT)] = html
    canonical = re.findall(r'<link\s+rel="canonical"\s+href="([^"]+)"', html)
    if canonical != [url]:
        errors.append(f'{url}: canonical mismatch {canonical}')
    if re.findall(r'<meta\s+property="og:url"\s+content="([^"]+)"', html) != [url]:
        errors.append(f'{url}: Open Graph URL mismatch')
    if len(re.findall(r'<h1\b', html)) != 1:
        errors.append(f'{url}: expected one main heading')
    if re.search(r'<meta\b[^>]*(?:noindex|nofollow)', html, re.I):
        errors.append(f'{url}: restrictive meta directive')
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            json.loads(block)
        except ValueError as exc:
            errors.append(f'{url}: invalid structured data: {exc}')
    for href in re.findall(r'href="([^"]+)"', html):
        target = urlsplit(urljoin(url, href))
        if target.netloc != urlsplit(BASE).netloc:
            continue
        local = ROOT / unquote(target.path).lstrip('/')
        if local.is_dir():
            local = local / 'index.html'
        if not local.is_file():
            errors.append(f'{url}: broken link {href}')
        elif local.suffix == '.html':
            if target.fragment:
                anchor = unquote(target.fragment)
                if f'id="{anchor}"' not in local.read_text(encoding='utf-8'):
                    errors.append(f'{url}: missing anchor {href}')
            if target.path.endswith('/index.html'):
                errors.append(f'{url}: use the canonical directory URL for {href}')
    for href in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', html, re.I):
        target = urlsplit(urljoin(url, href))._replace(fragment='', query='').geturl()
        if target in links:
            links[url].add(target)
    resources = re.findall(r'<(?:img|script)\b[^>]*\bsrc="([^"]+)"', html, re.I)
    resources += re.findall(r'<meta\s+[^>]*?="(?:og|twitter):image"\s+content="([^"]+)"', html)
    for src in resources:
        target = urlsplit(urljoin(url, src))
        if target.netloc != urlsplit(BASE).netloc:
            continue
        local = ROOT / unquote(target.path).lstrip('/')
        if not local.is_file():
            errors.append(f'{url}: missing resource {src}')
    if args.live:
        try:
            with urlopen(Request(url, headers={'User-Agent': 'ShieldBrain-Indexability-Check/1.0'}), timeout=25) as response:
                live = response.read().decode('utf-8')
                if response.status != 200 or response.url != url:
                    errors.append(f'{url}: status {response.status}, final URL {response.url}')
                if 'noindex' in response.headers.get('X-Robots-Tag', '').lower():
                    errors.append(f'{url}: HTTP noindex')
                if not re.search(r'<link\s+rel="canonical"\s+href="' + re.escape(url) + '"', live):
                    errors.append(f'{url}: live canonical mismatch')
                print(f'{response.status} {url}')
        except Exception as exc:
            errors.append(f'{url}: {exc}')
reachable = set()
pending = [BASE]
while pending:
    current = pending.pop()
    if current not in reachable:
        reachable.add(current)
        pending.extend(links.get(current, ()))
for orphan in sorted(set(urls) - reachable):
    errors.append(f'{orphan}: unreachable from the homepage through sitemap pages')
if args.pages_dir and not errors:
    if ROOT in args.pages_dir.resolve().parents:
        parser.error('--pages-dir must be outside website/')
    shutil.copytree(ROOT, args.pages_dir)
    for relative_path, content in pages.items():
        (args.pages_dir / relative_path).write_text(content, encoding='utf-8')
print(f'Checked {len(urls)} sitemap pages; {len(errors)} issue(s).')
for error in errors:
    print(error)
raise SystemExit(bool(errors))
