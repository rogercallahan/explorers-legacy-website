"""Storm Explorer privacy and disclaimer pages stay public, static, and complete."""
from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PRIVACY = ROOT / 'storm-explorer-privacy.html'
DISCLAIMER = ROOT / 'storm-explorer-disclaimer.html'
PRIVACY_HEADINGS = (
    'Privacy Policy — Storm Explorer',
    '1. The short version',
    '2. Information the App uses',
    '8. Your choices and requests',
    '12. Contact us',
)
DISCLAIMER_HEADINGS = (
    'Weather Information Disclaimer — Storm Explorer',
    '1. This App is for information only',
    '5. Your decisions, and our limits of responsibility',
    '8. Contact',
)
PUBLIC_PAGES = (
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


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.scripts = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get('id'):
            self.ids.add(attributes['id'])
        if tag == 'a' and attributes.get('href'):
            self.links.append(attributes['href'])
        if tag == 'script':
            self.scripts.append(attributes.get('src', ''))


class StormExplorerLegalChecks(unittest.TestCase):
    def parsed(self, path):
        page = Page()
        page.feed(path.read_text(encoding='utf-8'))
        return page

    def test_privacy_and_disclaimer_pages_exist_with_headings_and_contacts(self):
        self.assertTrue(PRIVACY.is_file())
        self.assertTrue(DISCLAIMER.is_file())
        privacy = PRIVACY.read_text(encoding='utf-8')
        disclaimer = DISCLAIMER.read_text(encoding='utf-8')
        for heading in PRIVACY_HEADINGS:
            self.assertIn(heading, privacy)
        for heading in DISCLAIMER_HEADINGS:
            self.assertIn(heading, disclaimer)
        self.assertIn('privacy@explorerslegacystudios.com', privacy)
        self.assertIn('storm@explorerslegacystudios.com', privacy)
        self.assertIn('storm@explorerslegacystudios.com', disclaimer)
        privacy_page = self.parsed(PRIVACY)
        disclaimer_page = self.parsed(DISCLAIMER)
        self.assertIn('section-8', privacy_page.ids)
        self.assertIn('#section-8', privacy_page.links)
        self.assertIn('storm-explorer-disclaimer.html', privacy_page.links)
        self.assertIn('storm-explorer-privacy.html', disclaimer_page.links)
        self.assertEqual(privacy_page.scripts, [])
        self.assertEqual(disclaimer_page.scripts, [])
        self.assertNotIn('https://', ''.join(privacy_page.scripts))

    def test_public_pages_link_to_the_storm_explorer_legal_pages(self):
        for name in PUBLIC_PAGES:
            page = self.parsed(ROOT / name)
            prefix = '../' if name.startswith('expeditions/') else ''
            self.assertIn(prefix + 'storm-explorer-privacy.html', page.links, name)
            self.assertIn(prefix + 'storm-explorer-disclaimer.html', page.links, name)


if __name__ == '__main__':
    unittest.main()
