"""Etsy and Buy Me a Coffee links stay visible, and they leave the site without a third-party script."""
from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGES = (
    'index.html',
    'about.html',
    'learn.html',
    'sources.html',
    'signals-in-the-sky.html',
    'storm-explorer-privacy.html',
    'storm-explorer-disclaimer.html',
    'expeditions/arts.html',
    'expeditions/engineering.html',
    'expeditions/mathematics.html',
    'expeditions/science.html',
    'expeditions/technology.html',
    'games.html',
    'quiz.html',
    'hunt.html',
)
ETSY = 'https://explorerslegacy.etsy.com'
COFFEE = 'https://buymeacoffee.com/explorerslegacy'
CALLOUTS = ('index.html', 'about.html', 'learn.html')


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.scripts = []
        self._footer_depth = 0

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get('id'):
            if attributes['id'] in self.ids:
                raise ValueError('Duplicate HTML id: ' + attributes['id'])
            self.ids.add(attributes['id'])
        if tag == 'footer':
            self._footer_depth += 1
        if tag == 'a' and attributes.get('href'):
            attributes['in_footer'] = self._footer_depth > 0
            self.links.append(attributes)
        if tag == 'script':
            self.scripts.append(attributes.get('src', ''))

    def handle_endtag(self, tag):
        if tag == 'footer' and self._footer_depth:
            self._footer_depth -= 1


class ShopLinkChecks(unittest.TestCase):
    def parsed(self, name):
        page = Page()
        page.feed((ROOT / name).read_text(encoding='utf-8'))
        return page

    def test_every_public_page_links_out_from_the_footer(self):
        for name in PAGES:
            page = self.parsed(name)
            text = (ROOT / name).read_text(encoding='utf-8')
            self.assertIn('© 2026 Explorers Legacy Studios LLC', text, name)
            self.assertIn('STEAM printable packs &amp; Explorer Journals', text, name)
            self.assertIn('Support the next adventure', text, name)
            for href in (ETSY, COFFEE):
                matches = [link for link in page.links if link['href'] == href]
                self.assertTrue(matches, name + ' missing ' + href)
                self.assertTrue(any(link['in_footer'] for link in matches), name + ' footer missing ' + href)
                for link in matches:
                    self.assertEqual(link.get('target'), '_blank', name)
                    rel = set((link.get('rel') or '').split())
                    self.assertTrue({'noopener', 'noreferrer'} <= rel, name)
            for src in page.scripts:
                self.assertNotIn('buymeacoffee.com', src, name)
                self.assertNotIn('etsy.com', src, name)

    def test_home_about_and_learn_have_a_shop_callout(self):
        for name in CALLOUTS:
            page = self.parsed(name)
            self.assertIn('shop-support-heading', page.ids, name)
            self.assertIn('etsy-shop-detail', page.ids, name)
            self.assertIn('coffee-support-detail', page.ids, name)


if __name__ == '__main__':
    unittest.main()
