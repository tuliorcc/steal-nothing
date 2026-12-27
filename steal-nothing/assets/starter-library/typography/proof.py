"""Optional maintenance only. Inspect exact, locally acquired release files without redistributing them."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
from catalog import ROOT, PT, read, require, supports


def inspect(path):
    data = path.read_bytes()
    font = TTFont(BytesIO(data))
    chars = sorted(font.getBestCmap())
    ranges = []
    for code in chars:
        if ranges and ranges[-1][1] + 1 == code:
            ranges[-1][1] = code
        else:
            ranges.append([code, code])
    axes = {a.axisTag: [a.minValue, a.defaultValue, a.maxValue]
            for a in font['fvar'].axes} if 'fvar' in font else {}
    features = {r.FeatureTag for table in ('GSUB','GPOS')
                if table in font and font[table].table.FeatureList
                for r in font[table].table.FeatureList.FeatureRecord}
    return dict(weight=font['OS/2'].usWeightClass, axes=axes,
                version=font['name'].getDebugName(5), features=sorted(features),
                missing=''.join(c for c in PT if ord(c) not in chars),
                coverage=' '.join('%x-%x' % tuple(r) for r in ranges),
                sha256=sha256(data).hexdigest())


def resolve(base, item, face):
    path = (base / item['id'] / face['path']).resolve()
    require(base in path.parents and item['license']['status'] == 'verified', path)
    require(sha256(path.read_bytes()).hexdigest() == face['sha256'], path)
    return path


def line(draw, path, copy, size, baseline, weight=None):
    while size > 8:
        font = ImageFont.truetype(str(path), size)
        if weight and 'fvar' in (tt := TTFont(path, lazy=True)):
            font.set_variation_by_axes([weight if a.axisTag == 'wght' else a.defaultValue
                                        for a in tt['fvar'].axes])
        if font.getlength(copy) < 1120:
            break
        size -= 2
    draw.text((36, baseline), copy, font=font, fill=0, anchor='ls')


def proof(base, key):
    item = read('families/' + key + '.json')
    paths = []
    for face in item['technical']['faces']:
        path = resolve(base, item, face)
        for field, value in inspect(path).items():
            require(value == face[field], (key, field))
        paths.append(path)
    image = Image.new('L', (1200, 820), 255)
    text = [item['name'], *read('proof.json')]
    for copy, size, y in zip(text, [144,52,54,40,36,52,54,46,34], [166,270,345,429,501,580,650,721,786]):
        line(ImageDraw.Draw(image), paths[0], copy, size, y)
    image.save(ROOT / 'specimens' / (key + '.png'), optimize=True)


def pair_proof(base, pair):
    image = Image.new('L', (1200, 402), 255)
    draw = ImageDraw.Draw(image)
    for role, lines in [
        ('heading', [('Ponto de partida', 112, 133)]),
        ('body', [('São Paulo, domingo. A cidade acorda cedo.', 46, 222),
                  ('Antes do café, as ruas já têm histórias para contar.', 46, 281)]),
        ('ui', [('Projetos     0123456789     R$ 1.234,56', 36, 362)])]:
        part = pair[role] or pair['body']
        item = read('families/' + part['id'] + '.json')
        face = next(f for f in item['technical']['faces']
                    if not f['italic'] and supports(f, part['weight']))
        path = resolve(base, item, face)
        for text, size, y in lines:
            line(draw, path, text, size, y, part['weight'])
    image.save(ROOT / 'specimens' / (pair['proof'] + '.png'), optimize=True)


if __name__ == '__main__':
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', type=Path)
    parser.add_argument('--family')
    parser.add_argument('--pairs', action='store_true')
    args = parser.parse_args()
    if args.pairs:
        for pair in read('pairs.json'):
            pair_proof(args.path.resolve(), pair)
    elif args.family:
        proof(args.path.resolve(), args.family)
    else:
        print(json.dumps(inspect(args.path), indent=2))
