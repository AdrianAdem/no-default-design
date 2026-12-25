"""Tests for edge_check.py: the rule's reference code passes, each mistake fails.

Run: python3 -m unittest discover -s no-default-design/skills/no-default-design/scripts
"""
import tempfile
import unittest
from pathlib import Path

import edge_check

# Reference implementation from rules/site-structure.md section 4, shortened.
CSS = """
body { margin: 0; font: 16px/1.5 sans-serif; background: var(--top) }
body.past { background: var(--footer); transition: background-color 0s .35s }
body.closing { transition: background-color 0s .36s }
body.open { background: var(--top); overflow: hidden; transition: none }
main { background: #fff; min-height: 2000px }
footer { background: var(--footer); color: #fff; padding: 48px 20px }
.open :is(main, footer) { visibility: hidden; opacity: 0 }
.head { position: sticky; top: 0; z-index: 5; height: 64px }
.past .head { background-color: var(--top) }
.menu { display: none; position: absolute; inset: 100% 0 auto; max-height: calc(100svh - 132px) }
.menu:not([hidden]) { display: flex }
body::before { content: ""; position: fixed; inset: 0 0 auto; height: 4px; z-index: 6;
               background: var(--top); pointer-events: none }
"""
JS = """
const b = document.body, m = document.querySelector('.menu'), t = document.querySelector('button');
addEventListener('scroll', () => b.classList.toggle('past', scrollY > 24));
t.onclick = () => { const open = b.classList.toggle('open'); m.hidden = !open;
                    t.setAttribute('aria-expanded', open); };
requestAnimationFrame(() => requestAnimationFrame(() => document.documentElement.style.background = ''));
"""


def site(css="", js=JS, extra=""):
    return f"""<!doctype html><html lang="en" style="--top:#4F1006; --footer:#101820; background:#4F1006">
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<style>{CSS}{css}</style><body>
<header class="head"><button aria-expanded="false">Menu</button>
<nav class="menu" hidden><a href="/">Home</a></nav></header>
<main>{extra}</main><footer>Footer</footer><script>{js}</script>"""


def check(html):
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, "index.html").write_text(html, encoding="utf-8")
        (failures,) = edge_check.run([folder]).values()
    return " | ".join(failures)


class EdgeCheckTest(unittest.TestCase):
    def test_reference_passes(self):
        self.assertEqual(check(site()), "")

    def test_html_background_kept(self):
        js = JS.replace("requestAnimationFrame(() =>", "void (() =>")
        self.assertIn("`html` keeps a background", check(site(js=js)))

    def test_body_colour_differs_from_top(self):
        self.assertIn("on load `body`", check(site(css="body { background: #101820 }")))

    def test_no_strip_so_top_colour_changes(self):
        css = "body::before { display: none } .head { position: static } .past .head { background: none }"
        self.assertIn("top edge changes", check(site(css=css)))

    def test_body_not_footer_colour_at_the_end(self):
        self.assertIn("at the end of the page", check(site(css="body.past { background: #fff }")))

    def test_menu_covers_lower_edge(self):
        css = ".menu:not([hidden]) { position: fixed; inset: 64px 0 0; max-height: none; background: #eee }"
        self.assertIn("menu open", check(site(css=css)))

    def test_sticky_ground_reaches_lower_edge(self):
        bar = '<div class="bar">Total</div>'
        css = ".bar { position: sticky; bottom: 0; background: #ffd84d; height: 60px }"
        page = site(css=css, extra="<p style='height:1500px'>x</p>" + bar)
        self.assertIn("reaches the lower edge: div.bar", check(page))

    def test_unrun_check_is_not_a_pass(self):
        self.assertEqual(edge_check.main(["http://127.0.0.1:1/"]), 2)


if __name__ == "__main__":
    unittest.main()
