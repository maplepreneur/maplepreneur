"""Regression checks for the published web kit and both portable editions."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import re
import unittest
import xml.etree.ElementTree as ET

from catalog import items
from library import render
from pack import package, publish_picker

ROOT = Path(__file__).resolve().parents[2] / 'icons'
WEB = ROOT / 'web'


class WebKitTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.icons = json.loads((WEB / 'icons.json').read_text())
        cls.by_name = {e['name']: e for e in cls.icons}

    def test_control_names_and_aliases(self):
        for control in items():
            entry = self.by_name[control['name']]
            for key, value in control.items():
                self.assertEqual(entry[key], value)
            self.assertEqual(entry['size'], 16)
            self.assertFalse(entry['motion'])

    def test_model_badges(self):
        sheets = json.loads((Path(__file__).with_name('models.json')).read_text())
        artwork = set()
        for sheet in sheets:
            preview = ROOT / 'Sheets' / f"Maplepreneur-Icon-Sheet-{sheet['number']}.png"
            self.assertTrue(preview.is_file())
            for badge in sheet['badges']:
                entry = self.by_name[badge['name']]
                self.assertEqual(entry['group'], sheet['group'])
                source = (ROOT / 'SVG' / f"Maple-{entry['name']}.svg").read_text()
                pixels = source.split('</title>')[1]
                self.assertNotIn(pixels, artwork, entry['name'])
                artwork.add(pixels)

    def test_coverage(self):
        stems = set(self.by_name)
        self.assertEqual(len(stems), len(self.icons))
        for ext in ('PNG', 'SVG'):
            self.assertEqual(stems, {p.stem[6:] for p in (ROOT / ext).glob('Maple-*.' + ext.lower())})
        expected = {e['name'] for e in self.icons if e['motion']}
        self.assertEqual(expected, {p.stem[6:-7] for p in (ROOT / 'Motion').glob('Maple-*-Motion.gif')})
        symbols = ET.parse(WEB / 'maple.svg').getroot()
        self.assertEqual(len(symbols), len(stems))
        css = (WEB / 'maple.css').read_text()
        motion = (WEB / 'maple-motion.css').read_text()
        self.assertIn('@media (prefers-reduced-motion: no-preference)', motion)
        self.assertEqual(motion.count('url('), len(expected))
        self.assertEqual(css.count('data:image/svg+xml,'), len(stems))
        keys = set()
        for item, symbol in zip(self.icons, symbols, strict=True):
            self.assertEqual(symbol.get('id'), 'mp-' + item['slug'])
            size = item['size']
            self.assertEqual(symbol.get('viewBox'), f'0 0 {size} {size}')
            for key in [item['slug'], *item['aliases']]:
                self.assertNotIn(key, keys)
                keys.add(key)
        for prefix in ('mp', 'fa'):
            pattern = r'\.mp\.' + prefix + r'-([\w-]+)'
            self.assertCountEqual(re.findall(pattern, css), keys)
            moving = [k for e in self.icons if e['motion'] for k in [e['slug'], *e['aliases']]]
            self.assertCountEqual(re.findall(pattern + r'\.mp-animate', motion), moving)

    def test_live_picker(self):
        with TemporaryDirectory() as temp:
            target = Path(temp)
            publish_picker(ROOT, target)
            self.assertTrue((target / 'index.html').read_bytes() ==
                            (ROOT.parent / 'docs/index.html').read_bytes())
            self.assertEqual(self.by_name['KimiAI']['slug'], 'kimi-ai-mark')
            self.assertIn('kimi-ai', self.by_name['Kimi']['aliases'])

    def test_match_day_variants(self):
        for prefix in ('Kimi', 'GrokBot'):
            for pose in ('Joy', 'LaughCry', 'MagicCards', 'Spurs', 'TorontoFC'):
                self.assertTrue(self.by_name[prefix + pose]['motion'])
        for stem in ('CanadaSoccerMoose', 'TorontoFCHawk', 'TorontoFCEagle'):
            self.assertFalse(self.by_name[stem]['motion'])
        self.assertEqual(self.by_name['TorontoFC']['group'], 'Toronto FC')
        self.assertEqual(self.by_name['CanadaSoccer']['group'], 'Canada Soccer')

    def test_assistants_and_projects(self):
        for prefix in ('Dot', 'Kimi', 'GrokBot'):
            for suffix in ('LaughCry', 'Baking', 'Poker', 'CoffeeSip', 'Starbucks', 'BubbleTea'):
                self.assertTrue(self.by_name[prefix + suffix]['motion'])
        for project in ('Membase', 'Voxel North'):
            original = self.by_name[project.replace(' ', '')]
            self.assertEqual(original['group'], 'Business and commerce')
            scenes = [entry for entry in self.icons if entry['group'] == project]
            self.assertGreaterEqual(len(scenes), 8)
            self.assertTrue(all(entry['motion'] for entry in scenes))

    def test_food_emoji_and_public_sets(self):
        shortcuts = [e['emoji'].replace('\ufe0f','') for e in self.icons if 'emoji' in e]
        self.assertEqual(len(set(shortcuts)), 138)
        self.assertEqual(len(shortcuts), len(set(shortcuts)))
        self.assertEqual(self.by_name['Coffee']['emoji'], '☕')
        self.assertEqual(self.by_name['Avocado']['emoji'], '🥑')
        self.assertEqual(self.by_name['ProtonMeet']['group'], 'Proton apps')
        for name in ('WallE', 'OpenCodeHex', 'ClaudeCodeCoffee'):
            self.assertFalse(self.by_name[name]['motion'])

    def test_evie_collection(self):
        self.assertIn('Evie', self.by_name)
        self.assertIn('EvieDeploy', self.by_name)
        for group, count in [('Evie reactions', 12), ('Evie at home', 6), ('Evie outdoors', 6)]:
            scenes = [e for e in self.icons if e['group'] == group]
            self.assertEqual(len(scenes), count)
            for scene in scenes:
                self.assertTrue(scene['name'].startswith('Evie'))
                self.assertTrue(scene['motion'])
                self.assertEqual(scene['size'], 32)

    def test_lakeside_arcade(self):
        arcade = [e for e in self.icons if e['group'] == 'Lakeside arcade']
        self.assertEqual([e['name'] for e in arcade], [
            'EvieDeploy', 'RaccoonSnack', 'MapleHandheld', 'ToastySmores',
            'FireflyJar', 'CabinGlobe', 'MapleThousand',
        ])
        self.assertTrue(all(e['motion'] and e['size'] == 32 for e in arcade))

    def test_rebuild_and_packages(self):
        with TemporaryDirectory() as temp:
            out = Path(temp)
            render(ROOT, out)
            for p in out.iterdir():
                self.assertTrue(p.read_bytes() == (WEB / p.name).read_bytes(), p.name)
            for label in ('UI', 'Controls'):
                bundle = out / f'Maplepreneur-{label}.zip'
                package(ROOT, bundle, controls_only=label == 'Controls')
                with ZipFile(bundle) as built, ZipFile(WEB / bundle.name) as published:
                    self.assertEqual(built.namelist(), published.namelist())
                    for key in built.namelist():
                        self.assertTrue(built.read(key) == published.read(key), key)
                    data = json.loads(built.read('Maplepreneur-UI/icons.json'))
                    expected = self.icons if label == 'UI' else items()
                    self.assertEqual([e['name'] for e in data], [e['name'] for e in expected])
                    for entry in data:
                        for ext in ('png', 'svg'):
                            path = f"{ext.upper()}/Maple-{entry['name']}.{ext}"
                            self.assertTrue(built.read('Maplepreneur-UI/' + path) == (ROOT / path).read_bytes(), path)


if __name__ == '__main__':
    unittest.main()
