"""Prevent the inherited KDE profile from hiding account setup again."""
import configparser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class InstallerAccountsTest(unittest.TestCase):
    def test_override_restores_both_account_interfaces(self):
        config = configparser.ConfigParser()
        config.read_string('[User Interface]\nhidden_spokes = UserSpoke PasswordSpoke\n'
                           'hidden_webui_pages = anaconda-screen-accounts anaconda-screen-date-time\n')
        config.read(ROOT / 'scripts/iso-builder/99-forgeos-accounts.conf')
        self.assertNotIn('UserSpoke', config['User Interface']['hidden_spokes'].split())
        self.assertNotIn('anaconda-screen-accounts', config['User Interface']['hidden_webui_pages'].split())

    def test_lorax_emits_matching_override_without_duplicates(self):
        path = ROOT / 'scripts/iso-builder'
        template = (path / 'install_account_setup.tmpl').read_text()
        config = configparser.ConfigParser()
        config.read(path / '99-forgeos-accounts.conf')
        for key, value in config['User Interface'].items():
            self.assertIn(f'"{key} = {value}"', template)
        self.assertIn('% if not exists(', template)
        self.assertIn('COPY install_account_setup.tmpl', (path / 'Containerfile').read_text())
