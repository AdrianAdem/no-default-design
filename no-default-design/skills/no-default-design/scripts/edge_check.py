#!/usr/bin/env python3
"""Check the iPhone edge rule (rules/site-structure.md section 4) on every page.

iOS Safari paints the area behind the clock and below the end of the page in a
flat colour taken from `body` or from an element touching that edge. Chromium
does not paint those areas, so this script cannot show the strip. It checks the
conditions of the rule that keep the strip in the right colour, at 390x844 with
touch, in every state a visitor reaches: loaded, scrolled, at the end, menu open.

Usage:
    edge_check.py <directory>             serve the root of a built site and crawl it
    edge_check.py <url> [<url> ...]       crawl from the given pages
    edge_check.py --no-crawl <url> ...    check only these pages

Exit code: 0 all pages pass, 1 at least one page fails, 2 the check did not run.
Needs `pip install playwright`; uses its Chromium, else the installed Chrome.
Set CHROME to the path of another Chromium binary.
"""
import argparse
import functools
import http.server
import os
import struct
import sys
import threading
import zlib
from pathlib import Path
from urllib.parse import urldefrag, urlsplit

WIDTH, HEIGHT = 390, 844
SETTLE_MS = 600  # longer than the delayed `body` colour change of the rule
TOLERANCE = 8  # per colour channel
SAMPLE_X = (8, WIDTH // 2, WIDTH - 9)
MAX_PAGES = 60

PAGE_STATE_JS = """() => {
  const rgba = c => (c.match(/[\\d.]+/g) || []).map(Number);
  const paint = el => {
    const s = getComputedStyle(el), c = rgba(s.backgroundColor);
    return {color: c.length === 4 && c[3] === 0 ? null : c.slice(0, 3),
            image: s.backgroundImage !== 'none'};
  };
  return {html: paint(document.documentElement), body: paint(document.body)};
}"""

# Elements with their own ground that reach the lower edge without being scrolled away.
LOW_GROUND_JS = """() => [...document.querySelectorAll('body *')].filter(el => {
  const s = getComputedStyle(el);
  if (s.position !== 'sticky' && s.position !== 'fixed') return false;
  if (s.visibility === 'hidden' || s.opacity === '0' || s.display === 'none') return false;
  const c = (s.backgroundColor.match(/[\\d.]+/g) || []).map(Number);
  if (s.backgroundImage === 'none' && c.length === 4 && c[3] === 0) return false;
  const r = el.getBoundingClientRect();
  return r.width >= innerWidth * 0.9 && r.height > 0 && r.top < innerHeight && r.bottom >= innerHeight - 1;
}).map(el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '')
  + (typeof el.className === 'string' && el.className ? '.' + el.className.trim().split(/\\s+/).join('.') : ''))"""


def png_pixels(data):
    """Decode an 8-bit, non-interlaced PNG screenshot into rows of RGB tuples."""
    pos, idat, width, channels = 8, b"", 0, 3
    while pos < len(data):
        length, kind = struct.unpack(">I4s", data[pos:pos + 8])
        chunk = data[pos + 8:pos + 8 + length]
        if kind == b"IHDR":
            width, _, _, color_type = struct.unpack(">IIBB", chunk[:10])
            channels = 4 if color_type == 6 else 3
        elif kind == b"IDAT":
            idat += chunk
        pos += length + 12
    raw, stride = zlib.decompress(idat), width * channels
    rows, previous = [], bytearray(stride)
    for start in range(0, len(raw), stride + 1):
        kind, line = raw[start], bytearray(raw[start + 1:start + stride + 1])
        for i in range(stride):
            left = line[i - channels] if i >= channels else 0
            up = previous[i]
            corner = previous[i - channels] if i >= channels else 0
            if kind == 1:
                line[i] = (line[i] + left) & 255
            elif kind == 2:
                line[i] = (line[i] + up) & 255
            elif kind == 3:
                line[i] = (line[i] + (left + up) // 2) & 255
            elif kind == 4:
                guess = left + up - corner
                nearest = min((left, up, corner), key=lambda v: abs(guess - v))
                line[i] = (line[i] + nearest) & 255
        previous = line
        rows.append([tuple(line[x:x + 3]) for x in range(0, stride, channels)])
    return rows


def edge(page, y):
    """Colours seen on one pixel row of the screen, at three places."""
    row = png_pixels(page.screenshot(clip={"x": 0, "y": y, "width": WIDTH, "height": 1}))[0]
    return [row[x] for x in SAMPLE_X]


def same(a, b):
    return all(abs(x - y) <= TOLERANCE for x, y in zip(a, b))


def hexa(color):
    return "#%02X%02X%02X" % tuple(int(v) for v in color) if color else "none"


def scroll_to(page, y):
    page.evaluate("y => window.scrollTo({top: y, behavior: 'instant'})", y)
    page.wait_for_timeout(SETTLE_MS)


def check_page(page, url):
    """Return the list of broken conditions for one page."""
    failures = []
    page.goto(url, wait_until="load")
    page.wait_for_timeout(SETTLE_MS)
    state = page.evaluate(PAGE_STATE_JS)

    if state["html"]["color"] or state["html"]["image"]:
        failures.append(
            f"`html` keeps a background ({hexa(state['html']['color'])}) after load, "
            "so the `body` colours never reach the edges")

    top = edge(page, 1)
    if not all(same(c, top[0]) for c in top):
        failures.append("top edge has no single colour: " + ", ".join(map(hexa, top)))
    top = top[1]
    body = state["body"]["color"] or [255, 255, 255]
    if not same(body, top):
        failures.append(f"on load `body` is {hexa(body)} but the top edge shows {hexa(top)}")

    height = page.evaluate("document.documentElement.scrollHeight")
    end = max(height - HEIGHT, 0)
    low, changed = set(), []
    for y in sorted({*range(0, end, HEIGHT // 3), min(200, end), end}):
        scroll_to(page, y)
        seen = edge(page, 1)
        if not changed and not all(same(c, top) for c in seen):
            changed = [y, next(c for c in seen if not same(c, top))]
        low.update(page.evaluate(LOW_GROUND_JS))
    if changed:
        failures.append(
            f"top edge changes from {hexa(top)} to {hexa(changed[1])} at scroll {changed[0]}px")
    if low:
        failures.append(
            "fixed or sticky element with a ground reaches the lower edge: " + ", ".join(sorted(low)))

    if end > 24:
        scroll_to(page, end)
        bottom = edge(page, HEIGHT - 2)[1]
        body = page.evaluate(PAGE_STATE_JS)["body"]["color"] or [255, 255, 255]
        if not same(body, bottom):
            failures.append(
                f"at the end of the page `body` is {hexa(body)} but the lower edge shows {hexa(bottom)}")

    scroll_to(page, 0)
    button = page.locator("header button[aria-expanded=false]:visible").first
    if button.count():
        button.click()
        page.wait_for_timeout(SETTLE_MS)
        body = page.evaluate(PAGE_STATE_JS)["body"]["color"] or [255, 255, 255]
        upper, lower = edge(page, 1)[1], edge(page, HEIGHT - 2)[1]
        if not (same(body, top) and same(upper, top) and same(lower, top)):
            failures.append(
                f"menu open: expected {hexa(top)} everywhere, got `body` {hexa(body)}, "
                f"top edge {hexa(upper)}, lower edge {hexa(lower)}")
    return failures


class Handler(http.server.SimpleHTTPRequestHandler):
    """Static files with the clean URLs of Netlify and Cloudflare Pages."""

    def send_head(self):
        path = self.translate_path(self.path)
        if not os.path.exists(path) and os.path.exists(path.rstrip("/") + ".html"):
            self.path = urlsplit(self.path).path.rstrip("/") + ".html"
        return super().send_head()

    def log_message(self, *args):
        pass


class Server(http.server.ThreadingHTTPServer):
    def handle_error(self, request, client_address):
        # The browser drops requests when a check closes the page; that is not an error.
        if not isinstance(sys.exc_info()[1], ConnectionError):
            super().handle_error(request, client_address)


def serve(directory):
    handler = functools.partial(Handler, directory=str(directory))
    server = Server(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_address[1]}/"


def links(page, origin):
    found = page.eval_on_selector_all("a[href]", "els => els.map(a => a.href)")
    pages = (urldefrag(u)[0].split("?")[0] for u in found)
    # /pricing, /pricing.html and /guides/index.html are one page each
    pages = (u.removesuffix("index.html").removesuffix(".html") for u in pages)
    return [u for u in pages
            if u.startswith(origin)
            and Path(urlsplit(u).path).suffix == ""
            and "/cdn-cgi/" not in u]


def launch(playwright):
    path = os.environ.get("CHROME")
    if path:
        return playwright.chromium.launch(executable_path=path)
    try:
        return playwright.chromium.launch()
    except Exception:
        return playwright.chromium.launch(channel="chrome")


def run(targets, crawl=True):
    """Check the pages; return {url: failures}."""
    from playwright.sync_api import sync_playwright

    urls = [serve(t) if Path(t).is_dir() else t for t in targets]
    results = {}
    with sync_playwright() as playwright:
        browser = launch(playwright)
        context = browser.new_context(
            viewport={"width": WIDTH, "height": HEIGHT}, is_mobile=True,
            has_touch=True, device_scale_factor=1, service_workers="block",
            proxy=proxy_for(urls))
        page = context.new_page()
        queue = list(urls)
        while queue and len(results) < MAX_PAGES:
            url = queue.pop(0)
            if url in results:
                continue
            response = page.goto(url)
            if response and response.status >= 400:
                if url in urls:
                    raise RuntimeError(f"{url} answers with HTTP {response.status}")
                print(f"note: not checked, HTTP {response.status}: {url}")
                continue
            results[url] = check_page(page, url)
            if crawl:
                origin = "{0.scheme}://{0.netloc}/".format(urlsplit(url))
                page.goto(url)
                queue += [u for u in links(page, origin) if u not in results and u not in queue]
        browser.close()
    if queue:
        print(f"note: stopped after {MAX_PAGES} pages, {len(queue)} not checked")
    return results


def proxy_for(urls):
    """Use HTTPS_PROXY for live pages; local servers need none."""
    proxy = os.environ.get("HTTPS_PROXY")
    remote = any(urlsplit(u).hostname not in ("127.0.0.1", "localhost") and
                 urlsplit(u).scheme != "file" for u in urls)
    return {"server": proxy} if proxy and remote else None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("targets", nargs="+", help="directory of a built site, or URLs")
    parser.add_argument("--no-crawl", action="store_true", help="check only the given pages")
    args = parser.parse_args(argv)
    try:
        results = run(args.targets, crawl=not args.no_crawl)
    except Exception as error:  # an unrun check is never a pass
        print(f"NOT CHECKABLE: {type(error).__name__}: {str(error).splitlines()[0]}")
        return 2
    for url, failures in results.items():
        print(f"{'FAIL' if failures else 'PASS'} {url}")
        for failure in failures:
            print(f"     - {failure}")
    failed = sum(bool(f) for f in results.values())
    print(f"\nedge check: {len(results) - failed} of {len(results)} pages pass. "
          "Chromium only: Safari on an iPhone is not confirmed by this.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
