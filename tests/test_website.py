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
                elif parsed.fragment:
                    self.assertIn(parsed.fragment, page.ids)

    def test_site_does_not_offer_an_unpublished_iso(self):
        source = (DOCS / 'index.html').read_text(encoding='utf-8')
        self.assertIn('No public installer download yet.', source)
        self.assertNotIn('href="forgeos.iso"', source)
