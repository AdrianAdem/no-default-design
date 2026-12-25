#!/usr/bin/env python3
"""Render the example pages to screenshots.

Usage (from the repository root):
    npm install --prefix /tmp/fonts @fontsource/<package> ...
    pip install playwright
    python3 examples/render.py /tmp/fonts/node_modules/@fontsource

Each page.html names its @fontsource packages on the first line. The fonts are
inlined into a temporary copy; page.html itself stays as the model wrote it.
The clock is fixed to a working morning so that opening-hours logic does not
depend on the day you render, and reduced motion is on so that the shots are
stable. Set CHROME to use another Chromium binary.
"""
import base64
import datetime
import os
import re
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
NOW = datetime.datetime(2026, 10, 14, 9, 30, tzinfo=datetime.timezone.utc)
DESKTOP = {"width": 1440, "height": 900}
PHONE = {"width": 390, "height": 844}
PHONE_ONLY = {"3-allotment-app"}


def font_css(fonts_dir, names):
    css = []
    for name in names:
        package = fonts_dir / name
        sheets = sorted(package.glob("latin-[0-9]00.css"))
        if not sheets:
            sys.exit(f"missing @fontsource/{name} in {fonts_dir}")
        for sheet in sheets:
            def inline(match, base=package):
                data = base64.b64encode((base / "files" / match.group(1)).read_bytes())
                return f"url(data:font/woff2;base64,{data.decode()}) format('woff2')"

            text = re.sub(r"url\(\./files/([^)]+\.woff2)\) format\('woff2'\),[^;]+",
                          inline, sheet.read_text())
            css.append(text)
    return "<style>" + "".join(css) + "</style>"


def with_fonts(fonts_dir, page_file):
    html = page_file.read_text()
    first = re.match(r"\s*<!--\s*fontsource:\s*(.*?)\s*-->", html)
    names = [n.strip() for n in first.group(1).split(",")] if first else []
    return html.replace("</head>", font_css(fonts_dir, names) + "</head>", 1)


def shoot(browser, html_file, out, label, viewport, touch):
    context = browser.new_context(viewport=viewport, has_touch=touch, is_mobile=touch,
                                  reduced_motion="reduce", timezone_id="Europe/London")
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.clock.set_fixed_time(NOW)
    page.goto(html_file.as_uri())
    page.evaluate("document.fonts.ready")
    height = page.evaluate("document.documentElement.scrollHeight")
    for y in range(0, height, viewport["height"] // 2):
        page.evaluate(f"window.scrollTo({{top: {y}, behavior: 'instant'}})")
        page.wait_for_timeout(100)
    page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
    page.wait_for_timeout(1500)
    page.screenshot(path=out / f"{label}.png")
    page.screenshot(path=out / f"{label}-full.png", full_page=True)
    overflow = page.evaluate("document.documentElement.scrollWidth - innerWidth")
    context.close()
    print(f"{out.parent.name}/{out.name} {label}: height {height}px, "
          f"sideways overflow {max(overflow, 0)}px, script errors {errors or 'none'}")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    fonts_dir = Path(sys.argv[1])
    launch = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
    with sync_playwright() as playwright, tempfile.TemporaryDirectory() as tmp:
        browser = playwright.chromium.launch(**launch)
        for page_file in sorted(HERE.glob("*/*/page.html")):
            brief, arm = page_file.parts[-3], page_file.parts[-2]
            copy = Path(tmp) / f"{brief}-{arm}" / "index.html"
            copy.parent.mkdir()
            copy.write_text(with_fonts(fonts_dir, page_file))
            if brief not in PHONE_ONLY:
                shoot(browser, copy, page_file.parent, "desktop", DESKTOP, False)
            shoot(browser, copy, page_file.parent, "phone", PHONE, True)
        browser.close()


if __name__ == "__main__":
    main()
