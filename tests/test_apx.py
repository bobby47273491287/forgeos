"""Validate the Apx and wallpaper integration across the desktop recipes."""
import json
import unittest
from pathlib import Path


class ApxTest(unittest.TestCase):
    root = Path(__file__).resolve().parents[1]
    system = root / 'files/system'

    def test_all_editions(self):
        recipes = list((self.root / 'recipes').glob('*.yml'))
        self.assertEqual(len(recipes), 4)
        for path in recipes:
            text = path.read_text()
            self.assertGreater(text.index('apx-wallpaper.sh'), text.index('finalize.sh'))

    def test_stacks(self):
        config = json.loads((self.system / 'etc/apx/config.json').read_text())
        self.assertEqual(config['distroboxPath'], '/usr/bin/distrobox')
        share = self.system / config['apxPath'].lstrip('/')
        for name, manager in [('arch', 'pacman'), ('debian', 'apt'), ('ubuntu', 'apt'), ('fedora', 'dnf')]:
            data = (share / 'stacks' / (name + '.yaml')).read_text()
            self.assertIn('pkgmanager: ' + manager, data)
            commands = (share / 'package-managers' / (manager + '.yaml')).read_text()
            self.assertIn('model: 2', commands)
            self.assertIn('cmdinstall: ', commands)
            self.assertIn('cmdupdate: ', commands)

    def test_desktop_launcher(self):
        info = (self.system / 'usr/share/applications/forgeos-apx.desktop').read_text()
        self.assertIn('Terminal=true', info)
        self.assertIn('Exec=/usr/bin/forgeos-apx', info)
        self.assertTrue((self.system / 'usr/bin/forgeos-apx').is_file())
