"""Preview or send a single IndexNow notification for a ShieldBrain deployment."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import time
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET


HOST = 'shieldbrain-app.lunarforge.dev'
BASE = f'https://{HOST}/'
ENDPOINT = 'https://api.indexnow.org/indexnow'
ROOT = Path(__file__).resolve().parents[1]


def public_key(site):
    keys = [file for file in site.glob('*.txt') if re.fullmatch('[0-9a-f]{32}', file.stem)]
    if len(keys) != 1 or keys[0].read_text(encoding='utf-8').strip() != keys[0].stem:
        raise ValueError('Expected one IndexNow key file containing its filename without .txt')
    return keys[0].stem


def sitemap(xml):
    urls = {node.text for node in ET.fromstring(xml).findall('.//{*}loc')}
    if not urls or any(not url or not url.startswith(BASE) for url in urls):
        raise ValueError('Expected a sitemap containing only ShieldBrain URLs')
    return urls


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def select_urls(current, key, before):
    if before is None or before == '0' * 40:
        return current
    if not re.fullmatch('[0-9a-f]{40}', before):
        raise ValueError('Expected the previous push commit SHA')

    diff = git('diff', '--no-renames', '--name-only', before, 'HEAD', '--', 'website/')
    changed = set(diff.decode().splitlines())
    # All pages, including the homepage, changed in the recent redesign.
    if f'website/{key}.txt' in changed and not git('ls-tree', before, '--', 'scripts/indexnow.py'):
        return current

    previous = current
    if 'website/sitemap.xml' in changed:
        previous = sitemap(git('show', f'{before}:website/sitemap.xml'))
    urls = previous ^ current
    for url in current:
        path = unquote(urlsplit(url).path)
        source = 'website' + path + ('index.html' if path.endswith('/') else '')
        if source in changed:
            urls.add(url)
    return urls


def notify(key, urls):
    location = f'{BASE}{key}.txt'
    # GitHub Pages can finish deploying before the public key is available on the CDN.
    for delay in (0, 5, 10, 20, 30):
        if delay:
            time.sleep(delay)
        try:
            with urlopen(location, timeout=10) as response:
                if response.url == location and response.read(1024).strip() == key.encode():
                    break
        except (URLError, TimeoutError):
            continue
    else:
        raise RuntimeError('Public key verification failed. No URLs were submitted.')

    body = {'host': HOST, 'key': key, 'keyLocation': location, 'urlList': sorted(urls)}
    request = Request(ENDPOINT, data=json.dumps(body).encode(),
                      headers={'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urlopen(request, timeout=20) as response:
            status = response.status
    except HTTPError as error:
        raise RuntimeError(f'IndexNow rejected the request (HTTP {error.code})') from error
    if status not in (200, 202):
        raise RuntimeError(f'Unexpected IndexNow response (HTTP {status})')
    print(f'IndexNow received {len(urls)} URLs (HTTP {status}).')
    if status == 202:
        print('Key verification is pending.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', type=Path, default=ROOT / 'website')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--initial', action='store_true', help='Select all recently redesigned sitemap pages')
    mode.add_argument('--before', help='Commit SHA before the push to main')
    parser.add_argument('--send', action='store_true', help='Verify the deployed key and contact IndexNow')
    args = parser.parse_args()
    key = public_key(args.site)
    current = sitemap((args.site / 'sitemap.xml').read_bytes())
    urls = select_urls(current, key, args.before)
    if not urls:
        print('No page changes to submit.')
        return
    print(f'IndexNow batch of {len(urls)} URLs')
    for url in sorted(urls):
        print(url)
    if args.send:
        notify(key, urls)
    else:
        print('Preview only. No network requests made.')


if __name__ == '__main__':
    main()
