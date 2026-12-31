"""Run after building the site with python build.py."""

from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
INTRO = SITE / "about"


class Elements(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.images = []
        self.steps = []
        self.labels = []
        self.feed((INTRO / "index.html").read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag in ("a", "link"):
            self.links.append(attr["href"])
        elif tag == "img":
            self.images.append(attr["src"])
        elif tag == "input" and attr.get("type") == "radio":
            self.steps.append(attr["id"])
        elif tag == "label":
            self.labels.append(attr["for"])


class Introduction(unittest.TestCase):
    def test_original_game_is_still_at_root(self):
        with ZipFile(ROOT / "Leo-v7.zip") as archive:
            self.assertEqual((SITE / "index.html").read_bytes(), archive.read("Leo.html"))

    def test_flight_stages(self):
        page = Elements()
        self.assertEqual(page.steps, ["build", "launch", "thrust", "relay"])
        self.assertEqual(page.labels, page.steps)
        self.assertTrue(set(page.images).issubset(page.links))

    def test_navigation_and_assets(self):
        page = Elements()
        for href in ("../", "../遊び方.html", "../../", "?lang=ja", "?lang=en"):
            self.assertIn(href, page.links)
        css = (INTRO / "style.css").read_text(encoding="utf-8")
        backgrounds = re.findall(r'url\("([^"]+)"\)', css)
        for ref in page.links + page.images + backgrounds:
            url = urlsplit(ref)
            if url.scheme or not url.path or url.path == "../../":
                continue
            path = (INTRO / url.path).resolve()
            if url.path.endswith("/"):
                path = path / "index.html"
            with self.subTest(ref=ref):
                self.assertTrue(path.is_relative_to(SITE) and path.is_file())
