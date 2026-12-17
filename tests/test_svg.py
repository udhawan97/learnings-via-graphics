"""Regression checks for the static illustrations used by the field guides."""
from pathlib import Path
import tempfile
import unittest

from scripts.check_svg import check_page, check_svg


FIGURE = """<svg xmlns="http://www.w3.org/2000/svg" aria-labelledby="caption">
<title id="caption">Direction</title><desc>Read left to right.</desc>
<defs><marker id="tip"/></defs>
<style>path {marker-end: url(#tip)}</style><path d="M0 0H10"/>
</svg>"""


class StaticIllustrations(unittest.TestCase):
    def test_local_markers_and_labels(self):
        self.assertEqual(check_svg(FIGURE), {"tip", "caption"})

    def test_broken_references_and_inaccessible_figures(self):
        for before, after in [("#tip", "#missing"), ('id="tip"', 'id="caption"'),
                              ("Direction", " "), ('aria-labelledby="caption"', 'aria-labelledby="other"')]:
            with self.subTest(after=after), self.assertRaises(ValueError):
                check_svg(FIGURE.replace(before, after))

    def test_unsupported_content(self):
        for extra in ["<script/>", "<foreignObject/>", '<g onload=""/>',
                      '<style>@import "theme.css";</style>', '<path fill="url(other.svg)"/>']:
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                check_svg(FIGURE.replace("</svg>", extra + "</svg>"))
        with self.assertRaises(ValueError):
            check_svg("<!DOCTYPE svg>" + FIGURE)

    def test_inline_copies_have_distinct_ids_and_match_their_exports(self):
        with tempfile.TemporaryDirectory() as folder:
            page = Path(folder) / "index.html"
            assets = page.parent / "assets"
            assets.mkdir()
            other = FIGURE.replace("tip", "end").replace("caption", "label")
            (assets / "a.svg").write_bytes(FIGURE.encode())
            (assets / "b.svg").write_bytes(other.encode() + b"\n")
            self.assertEqual(check_page(page, FIGURE + other), 2)
            with self.assertRaisesRegex(ValueError, "repeated inline"):
                check_page(page, FIGURE + FIGURE)
            with self.assertRaisesRegex(ValueError, "identical export"):
                check_page(page, FIGURE.replace("Direction", "Changed"))
