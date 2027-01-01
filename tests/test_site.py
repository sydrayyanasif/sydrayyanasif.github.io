import re
import subprocess
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'a' and 'href' in attrs:
            self.links.append(attrs['href'])


class PortfolioTests(unittest.TestCase):
    def test_public_cv(self):
        self.assertTrue((ROOT / 'Syed-Rayyan-Ali-CV.pdf').read_bytes().startswith(b'%PDF-'))
        self.assertTrue((ROOT / 'tools/build_cv.py').is_file())

    def test_local_assets_and_anchors(self):
        source = (ROOT / 'index.html').read_text(encoding='utf-8')
        page = Page()
        page.feed(source)
        for href in page.links:
            if href.startswith('#') and len(href) > 1:
                self.assertIn(href[1:], page.ids)
            elif href.startswith('/') and not href.endswith('/'):
                path = href.lstrip('/').split('?')[0]
                # Project sites are deployed independently under their own paths.
                if '/' not in path:
                    self.assertTrue((ROOT / path).is_file(), href)
        for name in re.findall(r'data-video="([^"]+)"', source):
            self.assertTrue((ROOT / 'media' / (name + '.mp4')).is_file(), name)
        self.assertIn('aria-labelledby="video-title"', source)

    def test_script_syntax(self):
        source = (ROOT / 'index.html').read_text(encoding='utf-8')
        script = re.search(r'<script>(.*?)</script>', source, re.S).group(1)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'site.js'
            path.write_text(script, encoding='utf-8')
            subprocess.run(['node', '--check', str(path)], check=True)


if __name__ == '__main__':
    unittest.main()
