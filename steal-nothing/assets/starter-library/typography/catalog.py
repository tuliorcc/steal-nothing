"""Validate typography at build time. Search only the compact index at query time."""
import argparse
import datetime
import json
import re
import string
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
RIGHTS = 'personal commercial web app game redistribution modification'.split()
PT = string.ascii_letters + string.digits + 'ÁÀÂÃÉÊÍÓÔÕÚÜÇáàâãéêíóôõúüç'


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def require(test, field):
    if not test:
        raise ValueError('Invalid typography field: ' + str(field))


def validate_url(value):
    u = urlsplit(value)
    require(u.scheme == 'https' and u.hostname and not u.username and not re.search(r'\s', value), value)


def supports(face, weight):
    low, _, high = face['axes'].get('wght', [face['weight']] * 3)
    return low <= weight <= high


def validate(item, vocabulary):
    key = item['id']
    require({'designer','foundry','source','assessment','recommendation','technical','license'} <= item.keys(), key)
    require(re.fullmatch('[a-z0-9-]+', key) and item['name'].strip(), key)
    datetime.date.fromisoformat(item['verified'])
    for field in ['discovery', 'website', 'repository', 'download']:
        if field == 'repository' and item[field] is None:
            continue
        validate_url(item[field])
    lic, tech = item['license'], item['technical']
    approved = lic['status'] == 'verified'
    require(lic['status'] in ['verified', 'review'], key)
    require(all(type(lic[k]) is bool or lic[k] is None for k in RIGHTS), key)
    if approved:
        require(lic['name'] == 'OFL-1.1' and all(lic[k] is True for k in RIGHTS)
                and lic['attribution'] and lic['restrictions'], key)
    faces = tech['faces']
    require(faces and item['download'] == faces[0]['url'], key)
    for asset in [lic, *faces]:
        validate_url(asset['url'])
        require(re.fullmatch('[a-f0-9]{64}', asset['sha256']), key)
    for face in faces:
        require({'features','version','italic','axes','coverage','path'} <= face.keys(), key)
        for axis, limits in face['axes'].items():
            require(len(axis) == 4 and len(limits) == 3 and limits == sorted(limits), key)
        require(0 < face['weight'] <= 1000 and face['style'] and isinstance(face['features'], list), key)
        spans = [tuple(int(v, 16) for v in pair.split('-')) for pair in face['coverage'].split()]
        missing = {c for c in PT if not any(a <= ord(c) <= b for a, b in spans)}
        require(missing == set(face['missing']), key + ' coverage')
    require(tech['ptBR'] is all(not f['missing'] for f in faces), key)
    require(tech['variable'] is any(f['axes'] for f in faces), key)
    require(tech['italic'] is any(f['italic'] for f in faces), key)
    a, r = item['assessment'], item['recommendation']
    require(all(r[k] for k in ['avoid','fallback','scale','accessibility','web']) and a['distinctive'], key)
    require(any(supports(f, r['weight']) for f in faces), key + ' recommendation')
    for field, options in vocabulary.items():
        value = {**item, **a, **r}[field]
        require(value and set(value if isinstance(value, list) else [value]) <= set(options), key + ' ' + field)
    return approved


def summary(item):
    a, r, t, lic = (item[k] for k in ['assessment','recommendation','technical','license'])
    weights = sorted({f['weight'] for f in t['faces']})
    ranges = [f['axes']['wght'][::2] for f in t['faces'] if 'wght' in f['axes']]
    return dict(id=item['id'], name=item['name'], source=item['source'], kind=a['classification'],
                tags=[a['secondary'], *a['personality'], *a['aesthetic'], *r['roles'], *r['projects']], similar=a['similar'],
                pt=t['ptBR'], variable=t['variable'], weights=weights, ranges=ranges,
                license=lic['name'], status=lic['status'],
                rights=[k for k in RIGHTS if lic[k] and lic['status']=='verified'])


def compile_catalog():
    vocab = read('vocabulary.json')
    families, names, rows = {}, set(), []
    for path in sorted((ROOT / 'families').glob('*.json')):
        d = read(path)
        key = d['id']
        name = re.sub(r'[\W_]', '', d['name'].casefold())
        require(path.stem == key and key not in families and name not in names, key)
        names.add(name)
        approved = validate(d, vocab)
        specimen = ROOT / 'specimens' / (key + '.png')
        require(specimen.is_file() == approved, key + ' specimen')
        if approved:
            require(specimen.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'), key)
        families[key] = d
        rows.append(summary(d))
    pairs = read('pairs.json')
    require(len({p['proof'] for p in pairs}) == len(pairs), 'duplicate pairing')
    for d in families.values():
        require(set(d['assessment']['similar']) <= set(families) | {'Inter'}, d['id'])
        require(set(d['recommendation']['partners']) <= families.keys(), d['id'])
    for p in pairs:
        require(re.fullmatch('[a-z0-9-]+', p['proof']) and
                (ROOT / 'specimens' / (p['proof'] + '.png')).is_file(), p['project'])
        require(all(p[k] for k in ['project','personality','why','drawback','license','heading','body']), p)
        require(p['heading']['id'] != p['body']['id'], p['project'])
        for part in [p['heading'], p['body'], p['ui']]:
            if part:
                d = families[part['id']]
                require(d['license']['status']=='verified' and d['technical']['ptBR'] and
                        any(not f['italic'] and supports(f, part['weight']) for f in d['technical']['faces']), p)
    index = ''.join(json.dumps(row, ensure_ascii=False, separators=(',', ':'))+'\n' for row in rows)
    target = ROOT / 'index.jsonl'
    if not target.exists() or target.read_text(encoding='utf-8') != index:
        target.write_text(index, encoding='utf-8')
    return dict(rows=rows, families=families, pairs=pairs, proof=read('proof.json'), vocabulary=vocab, language=read('search.json'))


def search(query, weight=None, limit=3):
    language = read('search.json')
    clean = re.sub('open[ -]source', 'ofl-1.1', query.lower()).strip(' .?!')
    terms = [language['aliases'].get(t, t) for t in clean.replace(',', ' ').split()
             if t not in language['skip']]
    with (ROOT / 'index.jsonl').open(encoding='utf-8') as stream:
        for line in stream:
            row = json.loads(line)
            if row['status'] != 'verified':
                continue
            words = [row[k] for k in ['id','name','source','kind','license']] + row['tags'] + row['rights']
            if 'alternativ' in clean:
                words.extend(row['similar'])
            if row['pt']:
                words.append('pt-br portuguese')
            if row['variable']:
                words.append('variable')
            if weight and weight not in row['weights'] and not any(lo <= weight <= hi for lo,hi in row['ranges']):
                continue
            tokens = ' '.join(words).lower().split()
            if 'game' in terms and 'game' not in row['tags'] and 'embedding' not in clean:
                continue
            if all(t in tokens for t in terms):
                yield row
                limit -= 1
                if limit <= 0:
                    return


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('terms', nargs='*')
    parser.add_argument('--weight', type=int)
    parser.add_argument('--build', action='store_true')
    args = parser.parse_args()
    if args.build:
        print(len(compile_catalog()['rows']), 'families')
    else:
        for match in search(' '.join(args.terms), args.weight):
            print(match['id'], match['name'], match['kind'], match['license'])
