"""Static checks for the Web Dev Eskul learning site.

These tests run with the Python standard library only, so CI needs no
third-party packages and cannot drift from the HTML that ships.
"""

from __future__ import annotations

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class _Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.anchors: list[str] = []
        self.assets: list[str] = []
        self.titles: list[str] = []
        self.h1_count = 0
        self.forms: list[dict[str, str]] = []
        self.inputs: list[dict[str, str]] = []
        self._in_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: (value or "") for key, value in attrs}
        if data.get("id"):
            self.ids.add(data["id"])
        if tag == "a" and data.get("href", "").startswith("#"):
            self.anchors.append(data["href"][1:])
        if tag == "link" and data.get("href"):
            self.assets.append(data["href"])
        if tag == "script" and data.get("src"):
            self.assets.append(data["src"])
        if tag == "title":
            self._in_title = True
        if tag == "h1":
            self.h1_count += 1
        if tag == "form":
            self.forms.append(data)
        if tag in {"input", "textarea", "button"}:
            self.inputs.append({"tag": tag, **data})

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title and data.strip():
            self.titles.append(data.strip())


def parse(name: str) -> tuple[str, _Collector]:
    text = (ROOT / name).read_text(encoding="utf-8")
    parser = _Collector()
    parser.feed(text)
    return text, parser


class SiteTest(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        for name in ("index.html", "baru.html", "script.js", "style.css", "README.md", "LICENSE"):
            with self.subTest(name=name):
                self.assertTrue((ROOT / name).is_file(), f"{name} is missing")

    def test_index_redirects_to_profile(self) -> None:
        text, parser = parse("index.html")
        self.assertIn('http-equiv="refresh"', text)
        self.assertIn("url=baru.html", text)
        self.assertEqual(parser.titles, ["Profil Ridho Rezky"])

    def test_profile_metadata_and_heading(self) -> None:
        text, parser = parse("baru.html")
        self.assertIn('<html lang="id">', text)
        self.assertIn('<meta charset="utf-8">', text)
        self.assertIn('name="viewport"', text)
        self.assertIn('name="description"', text)
        self.assertEqual(parser.titles, ["Profil Ridho Rezky — Web Development"])
        self.assertEqual(parser.h1_count, 1, "a page should expose exactly one h1")

    def test_internal_anchors_resolve(self) -> None:
        _text, parser = parse("baru.html")
        missing = sorted(anchor for anchor in parser.anchors if anchor not in parser.ids)
        self.assertEqual(missing, [], f"anchors without targets: {missing}")

    def test_local_assets_exist(self) -> None:
        _text, parser = parse("baru.html")
        local = [a for a in parser.assets if not re.match(r"^(https?:)?//", a)]
        self.assertTrue(local, "expected at least one local asset")
        for asset in local:
            with self.subTest(asset=asset):
                self.assertTrue((ROOT / asset.lstrip("./")).is_file(), f"missing asset: {asset}")

    def test_form_has_required_fields(self) -> None:
        _text, parser = parse("baru.html")
        self.assertEqual(len(parser.forms), 1)
        self.assertEqual(parser.forms[0].get("id"), "contact-form")
        fields = {item.get("name") for item in parser.inputs if item.get("name")}
        self.assertEqual(fields, {"nama", "email", "pesan"})
        required = {item.get("name") for item in parser.inputs if "required" in item}
        self.assertEqual(required, {"nama", "email", "pesan"})

    def test_no_backend_or_storage_calls(self) -> None:
        script = (ROOT / "script.js").read_text(encoding="utf-8")
        for forbidden in ("fetch(", "XMLHttpRequest", "sendBeacon", "localStorage", "sessionStorage"):
            with self.subTest(forbidden=forbidden):
                self.assertNotIn(forbidden, script)
        self.assertIn("preventDefault", script, "the demo form must not navigate away")

    def test_year_is_rendered(self) -> None:
        _text, parser = parse("baru.html")
        self.assertIn("year", parser.ids)
        script = (ROOT / "script.js").read_text(encoding="utf-8")
        self.assertIn("getElementById(\"year\")", script)


if __name__ == "__main__":
    unittest.main()
