"""Games hub, quiz data, virtual hunt, and the site-wide social footer."""
from html.parser import HTMLParser
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = (
    'index.html', 'about.html', 'learn.html', 'sources.html', 'signals-in-the-sky.html',
    'games.html', 'quiz.html', 'hunt.html',
    'storm-explorer-privacy.html', 'storm-explorer-disclaimer.html',
    'expeditions/arts.html', 'expeditions/engineering.html', 'expeditions/mathematics.html',
    'expeditions/science.html', 'expeditions/technology.html',
)
SOCIAL = (
    'https://www.youtube.com/@ExplorersLegacyStudios',
    'https://www.tiktok.com/@explorerslegacystudios',
    'https://www.instagram.com/explorerslegacystudios',
    'https://www.facebook.com/ExplorersLegacyStudios',
    'https://x.com/ExplorersLegacy',
    'https://explorerslegacy.etsy.com',
    'https://buymeacoffee.com/explorerslegacy',
    'mailto:info@explorerslegacystudios.com',
)
FORBIDDEN_SCRIPT_HOSTS = (
    'googletagmanager', 'google-analytics', 'facebook.net', 'tiktok.com/embed',
    'platform.twitter', 'cdn.', 'unpkg.com', 'jsdelivr',
)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.scripts = []
        self.text = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get('id'):
            self.ids.add(attributes['id'])
        if tag == 'a' and attributes.get('href'):
            self.links.append(attributes)
        if tag == 'script':
            self.scripts.append(attributes.get('src', ''))

    def handle_data(self, data):
        self.text.append(data)


def parse(name):
    page = Page()
    page.feed((ROOT / name).read_text(encoding='utf-8'))
    return page


class GameChecks(unittest.TestCase):
    def test_hub_lists_quizzes_hunt_and_coming_soon(self):
        text = (ROOT / 'games.html').read_text(encoding='utf-8')
        for needle in (
            'Can You Lick It?',
            'Pluto: Planet or Not?',
            'Meteor Shower Basics',
            'The Case of Professor Quill',
            'Daily STEAM Puzzles',
            'Explorer Badges',
            'Mars Mission Simulator',
            'Coming soon',
            'https://www.youtube.com/@ExplorersLegacyStudios',
        ):
            self.assertIn(needle, text)
        self.assertIn('quiz.html?id=lick-it', text)
        self.assertIn('quiz.html?id=pluto', text)
        self.assertIn('quiz.html?id=meteors', text)

    def test_quiz_data_contract(self):
        pack = json.loads((ROOT / 'assets/games/quizzes.json').read_text(encoding='utf-8'))
        quizzes = pack['quizzes']
        self.assertEqual([q['id'] for q in quizzes], ['lick-it', 'pluto', 'meteors'])
        sources = {entry['id'] for entry in json.loads((ROOT / 'assets/learn/sources.json').read_text(encoding='utf-8'))}
        source_page = parse('sources.html')
        for quiz in quizzes:
            self.assertGreaterEqual(len(quiz['questions']), 5)
            self.assertTrue(quiz['sources'])
            for source_id in quiz['sources']:
                self.assertIn(source_id, sources)
                self.assertIn(source_id, source_page.ids)
            for question in quiz['questions']:
                self.assertTrue(question['why'].strip())
                self.assertGreaterEqual(len(question['choices']), 2)
                self.assertIn(question['answer'], range(len(question['choices'])))
        lick = quizzes[0]
        blob = json.dumps(lick).lower()
        self.assertIn('never', blob)
        self.assertIn('lick', blob)
        self.assertNotIn('try licking', blob)
        pluto = json.dumps(quizzes[1], ensure_ascii=False)
        self.assertIn('24 August 2006', pluto)
        meteors = json.dumps(quizzes[2], ensure_ascii=False)
        self.assertIn('3–4 January 2027', meteors)

    def test_hunt_has_six_spread_clues(self):
        hunt = json.loads((ROOT / 'assets/games/hunt.json').read_text(encoding='utf-8'))
        self.assertEqual(len(hunt['clues']), 6)
        pages = {clue['page'] for clue in hunt['clues']}
        self.assertTrue({'index.html', 'learn.html', 'about.html', 'signals-in-the-sky.html', 'sources.html', 'hunt.html'} <= pages)
        for clue in hunt['clues']:
            page = parse(clue['page'])
            self.assertIn(clue['anchor'], page.ids, clue['id'])
        hunt_page = (ROOT / 'hunt.html').read_text(encoding='utf-8')
        self.assertIn('Explorer certificate', hunt_page)
        self.assertIn('Leave No Trace', hunt_page)
        self.assertIn('els-quill-hunt', hunt_page)
        self.assertNotIn('name="child', hunt_page.lower())
        self.assertNotIn('your name', hunt_page.lower())

    def test_games_nav_points_to_hub(self):
        for name in ('index.html', 'about.html', 'learn.html', 'sources.html', 'signals-in-the-sky.html', 'games.html'):
            text = (ROOT / name).read_text(encoding='utf-8')
            self.assertIn('href="games.html"', text, name)
            self.assertNotIn('href="index.html#games"', text, name)

    def test_no_third_party_scripts_or_trackers(self):
        for name in PUBLIC:
            page = parse(name)
            text = (ROOT / name).read_text(encoding='utf-8').lower()
            for src in page.scripts:
                self.assertFalse(src.startswith('http'), name + ' ' + src)
                for host in FORBIDDEN_SCRIPT_HOSTS:
                    self.assertNotIn(host, src, name)
            self.assertNotIn('gtag(', text)
            self.assertNotIn('google-analytics', text)

    def test_social_footer_on_every_public_page(self):
        for name in PUBLIC:
            page = parse(name)
            text = (ROOT / name).read_text(encoding='utf-8')
            self.assertIn('class="social-links"', text, name)
            self.assertIn('explorerslegacystudios.com', text, name)
            self.assertIn('Get it on Google Play', text, name)
            self.assertIn('<!-- Get it on Google Play', text, name)
            labeled = [link for link in page.links if link.get('aria-label') and link['href'] in SOCIAL]
            labeled_hrefs = {link['href'] for link in labeled}
            for href in SOCIAL:
                self.assertIn(href, labeled_hrefs, name + ' missing labeled ' + href)
            for link in labeled:
                if link['href'].startswith('http'):
                    self.assertEqual(link.get('target'), '_blank', name)
                    rel = set((link.get('rel') or '').split())
                    self.assertIn('noopener', rel, name)
            self.assertIn('<svg', text, name)
            self.assertNotIn('kit.fontawesome', text)
            self.assertNotIn('Get it on Google Play</a>', text.split('<!-- Get it on Google Play')[0])

    def test_new_pages_keep_skip_link_and_wordmark(self):
        for name in ('games.html', 'quiz.html', 'hunt.html'):
            text = (ROOT / name).read_text(encoding='utf-8')
            self.assertIn('Skip to content', text)
            self.assertIn('id="main-content"', text)
            self.assertIn('#FFFFFF', (ROOT / 'assets/learn.css').read_text(encoding='utf-8'))
            self.assertIn('class="brand-name"', text)
            self.assertIn('© 2026 Explorers Legacy Studios LLC', text)

    def test_skip_link_is_single_and_hidden_until_focus(self):
        css_files = (
            ROOT / 'assets/learn.css',
            ROOT / 'assets/games.css',
            ROOT / 'index.html',
            ROOT / 'about.html',
            ROOT / 'storm-explorer-privacy.html',
            ROOT / 'storm-explorer-disclaimer.html',
        )
        for path in css_files:
            text = path.read_text(encoding='utf-8')
            self.assertIn('.skip-link', text, path.name)
            self.assertIn('clip-path: inset(50%)', text.replace('clip-path:inset(50%)', 'clip-path: inset(50%)'), path.name)
            self.assertIn('.skip-link:focus', text, path.name)
        for name in PUBLIC:
            text = (ROOT / name).read_text(encoding='utf-8')
            self.assertEqual(text.count('class="skip-link"'), 1, name)
            self.assertEqual(text.count('Skip to content'), 1, name)


if __name__ == '__main__':
    unittest.main()
