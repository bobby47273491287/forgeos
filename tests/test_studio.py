"""Validate the packaged desktop assets and launch integration."""
from pathlib import Path
import configparser
import importlib.util
import json
import unittest
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
SYSTEM=ROOT/'files/system'

class StudioTest(unittest.TestCase):
    def test_theme_references_packaged_resources(self):
        theme=SYSTEM/'usr/share/plasma/look-and-feel/org.forgeos.studio'
        self.assertEqual(json.loads((theme/'metadata.json').read_text())['KPlugin']['Id'], 'org.forgeos.studio')
        defaults=(theme/'contents/defaults').read_text()
        self.assertIn('ColorScheme=ForgeStudio', defaults)
        self.assertIn('Theme=forge-studio', defaults)
        self.assertTrue((SYSTEM/'usr/share/color-schemes/ForgeStudio.colors').is_file())
        self.assertTrue((SYSTEM/'usr/share/icons/forge-studio/index.theme').is_file())
        self.assertTrue((theme/'contents/splash/Splash.qml').is_file())
        for icon in (SYSTEM/'usr/share/icons/forge-studio').rglob('*.svg'):
            ET.parse(icon)

    def test_preinstalled_app_launches_are_fixed_argv(self):
        module_path=SYSTEM/'usr/share/forgeos/forgeos_core.py'
        spec=importlib.util.spec_from_file_location('studio_core', module_path)
        core=importlib.util.module_from_spec(spec);spec.loader.exec_module(core)
        for name in ('gimp','inkscape','audacity','vlc','filelight','kate'):
            self.assertEqual(core.plan_open(name), [[name]])
        for name in ('gimp','inkscape','audacity','vlc'):
            self.assertIn(f'    - {name}\n', (ROOT/'recipes/recipe.yml').read_text())

    def test_login_appearance_does_not_configure_autologin(self):
        script=(ROOT/'files/scripts/studio-theme.py').read_text()
        self.assertIn("'/etc/plasmalogin.conf'", script)
        self.assertNotIn("'Autologin'", script)
        self.assertNotIn('pam.d', script)
