"""Offline contract tests against the public starter only."""
import json
import runpy
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

TYPE = Path(__file__).resolve().parents[1] / 'steal-nothing/assets/starter-library/typography'
catalog = runpy.run_path(str(TYPE / 'catalog.py'))
search = catalog['search']
compile_catalog = catalog['compile_catalog']


class Typography(unittest.TestCase):
    def test_index_and_pair_integrity(self):
        before = (TYPE / 'index.jsonl').read_bytes()
        data = compile_catalog()
        self.assertEqual(before, (TYPE / 'index.jsonl').read_bytes())
        self.assertGreaterEqual(len(data['pairs']), 15)
        self.assertGreaterEqual(len(data['families']), 40)
        self.assertEqual(len(data['families']), len(data['rows']))
        self.assertFalse(any(path.suffix.lower() in {'.woff','.woff2','.otf','.ttf','.zip'}
                             for path in TYPE.rglob('*')))

    def test_invalid_data(self):
        validate = catalog['validate']
        vocab = catalog['read']('vocabulary.json')
        for field, value in [('source','Unknown'), ('name',''), ('website','file:///private'),
                             ('license.status','unchecked'), ('license.game',False),
                             ('technical.ptBR',False), ('id','../bad')]:
            row = catalog['read']('families/geist.json')
            target = row
            for key in field.split('.')[:-1]:
                target = target[key]
            target[field.split('.')[-1]] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate(row, vocab)

    def test_review_and_missing_proof(self):
        row = catalog['read']('families/geist.json')
        row['license']['status'] = 'review'
        self.assertEqual(catalog['summary'](row)['rights'], [])
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'search.json').write_bytes((TYPE / 'search.json').read_bytes())
            (root / 'index.jsonl').write_text(json.dumps(catalog['summary'](row)))
            with patch.dict(search.__globals__, ROOT=root):
                self.assertFalse(list(search('geist')))
        with patch.object(Path, 'is_file', return_value=False), self.assertRaisesRegex(ValueError, 'specimen'):
            compile_catalog()

    def test_keyword_examples_and_shortlist(self):
        for query in ['Playful geometric display fonts for a mobile card game.',
                      'Professional and trustworthy typography for a financial SaaS product.',
                      'Experimental editorial fonts for a creative developer portfolio.',
                      'Distinctive alternatives to Inter with Portuguese support.',
                      'Open-source variable fonts suitable for dense dashboards.',
                      'Retro typography with commercial game embedding permissions.']:
            with self.subTest(query=query):
                results = list(search(query))
                self.assertTrue(0 < len(results) <= 3)
                self.assertFalse(any('technical' in r for r in results))
        self.assertFalse(list(search('daubenton pt-br')))
        self.assertFalse(list(search('mattone', weight=500)))
        self.assertTrue(list(search('geist variable', weight=525)))

    def test_duplicate_name_and_invalid_pair(self):
        read = catalog['read']
        def malformed(path):
            data = read(path)
            if Path(path).stem == 'archivo':
                data['name'] = 'Ab sans'
            return data
        with patch.dict(compile_catalog.__globals__, read=malformed), self.assertRaises(ValueError):
            compile_catalog()
        def bad_pair(path):
            data = read(path)
            if path == 'pairs.json':
                data[0]['heading']['weight'] = 1001
            return data
        with patch.dict(compile_catalog.__globals__, read=bad_pair), self.assertRaises(ValueError):
            compile_catalog()

    def test_project_constraints(self):
        for query, expected, right in [('game approachable ui pt-br','inclusivesans','game'),
                                       ('trustworthy finance ui pt-br','publicsans','web'),
                                       ('technical developer ui pt-br','geist','web'),
                                       ('experimental portfolio heading pt-br','bluunext','web')]:
            with self.subTest(query=query):
                row = next(r for r in search(query) if r['id']==expected)
                self.assertIn(right, row['rights'])
                self.assertTrue(row['pt'])
        self.assertIn('tnum', catalog['read']('families/publicsans.json')['technical']['faces'][0]['features'])
