"""Check the website's internal links and bundled assets before publication."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import unittest

DOCS = Path(__file__).resolve().parents[1] / 'docs'

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = set(), []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                raise ValueError('Duplicate HTML id: ' + attrs['id'])
            self.ids.add(attrs['id'])
        for key in ('href', 'src'):
            if key in attrs:
                self.links.append(attrs[key])

class WebsiteTest(unittest.TestCase):
    def test_local_assets_and_anchor_targets_exist(self):
        for source in DOCS.glob('*.html'):
            page = Page()
            page.feed(source.read_text(encoding='utf-8'))
            for link in page.links:
                parsed = urlsplit(link)
                if parsed.scheme or parsed.netloc:
                    continue
                if parsed.path:
                    self.assertTrue((source.parent / unquote(parsed.path)).is_file(), link)
                    if parsed.fragment:
                        target = Page()
                        target.feed((source.parent / unquote(parsed.path)).read_text(encoding='utf8'))
                        self.assertIn(parsed.fragment, target.ids, link)
                elif parsed.fragment:
                    self.assertIn(parsed.fragment, page.ids)

    def test_navigation_and_installers(self):
        for source in DOCS.glob('*.html'):
            page = Page()
            page.feed(source.read_text(encoding='utf8'))
            for link in ('downloads.html', 'install.html', 'index.html#editions', 'ai.html', 'help.html'):
                self.assertIn(link, page.links, source.name)
        for slug in ('kde', 'gnome', 'hyprland', 'harbour'):
            link = f'https://forgeos-studio.pages.dev/download/forgeos-0.5.1-{slug}-alpha.iso'
            for file in ('index.html', 'downloads.html', 'install.html', slug + '.html'):
                self.assertIn(link, (DOCS / file).read_text(encoding='utf8'))

    def test_full_iso_links(self):
        source = (DOCS / 'index.html').read_text(encoding='utf-8')
        self.assertIn('https://forgeos-studio.pages.dev/download/forgeos-0.5.1-kde-alpha.iso', source)
        self.assertIn('https://forgeos-studio.pages.dev/download/forgeos-0.5.1-kde-alpha.iso', (DOCS / 'install.html').read_text(encoding='utf-8'))
        self.assertNotIn('href="forgeos.iso"', source)

    def test_pages_use_local_assets_compatible_with_strict_csp(self):
        for source in DOCS.glob('*.html'):
            text = source.read_text(encoding='utf-8')
            self.assertIn('Content-Security-Policy', text, source.name)
            self.assertNotIn('<style', text, source.name)
            self.assertNotIn(' style=', text, source.name)
            self.assertNotIn('<script>', text, source.name)
            page = Page(); page.feed(text)
            for link in page.links:
                if link.endswith(('.js', '.css', '.png', '.svg')):
                    self.assertFalse(urlsplit(link).netloc, link)
