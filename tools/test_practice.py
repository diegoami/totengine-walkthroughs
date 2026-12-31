"""Run from the walkthrough root. Set CIVTOT_HOME for full replay checks."""
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Practice(unittest.TestCase):
    def test_trees(self):
        for path in (ROOT / 'campaigns').glob('*/*.json'):
            node = json.loads(path.read_text())
            self.assertTrue(node['practice'])
            self.assertEqual(len(node['visible_sha256']), 64)
            game = node['game']
            if 'checkpoint' in node:
                reference = path.with_name(node['checkpoint']['node'] + '.json')
                source_game = json.loads(reference.read_text())['game']
                self.assertEqual(source_game['orders'][:len(game['orders'])], game['orders'])
                self.assertIn(f"turn {node['checkpoint']['turn']} ", node['summary'])
            visited = {path.stem}
            while node['parent']:
                name = node['parent']
                self.assertNotIn(name, visited)
                visited.add(name)
                node = json.loads(path.with_name(name + '.json').read_text())
                ancestor = node['game']
                for key in ('scenario', 'seed', 'policy', 'civ', 'difficulty', 'barbarian_level', 'corrections', 'commit'):
                    self.assertEqual(ancestor[key], game[key])
                self.assertEqual(ancestor['orders'], game['orders'][:len(ancestor['orders'])])

    @unittest.skipUnless(os.getenv('CIVTOT_HOME'), 'needs local scenarios')
    def test_replay(self):
        for path in (ROOT / 'campaigns').glob('*/*.json'):
            with self.subTest(path=path):
                subprocess.run([sys.executable, ROOT / 'tools/practice.py', path.parent.name,
                                'show', path.stem], check=True, stdout=subprocess.DEVNULL)


if __name__ == '__main__':
    unittest.main()
