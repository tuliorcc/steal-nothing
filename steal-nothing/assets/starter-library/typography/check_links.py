"""Opt-in, sequential checks of reviewed files on the public GitHub distribution host."""
import hashlib
import json
import time
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent


def check():
    failures = 0
    for path in sorted((ROOT / 'families').glob('*.json')):
        item = json.loads(path.read_text(encoding='utf-8'))
        for asset in [item['license'], *item['technical']['faces']]:
            url = asset['url']
            if not url.startswith('https://raw.githubusercontent.com/'):
                print('Manual check required', url)
                failures += 1
                continue
            time.sleep(1)
            try:
                with urlopen(url, timeout=20) as response:
                    actual = hashlib.sha256(response.read()).hexdigest()
                if actual != asset['sha256']:
                    raise ValueError('Changed bytes, review before using')
            except Exception as error:
                print(path.stem, url, error, flush=True)
                failures += 1
    return failures


if __name__ == '__main__':
    raise SystemExit(bool(check()))
