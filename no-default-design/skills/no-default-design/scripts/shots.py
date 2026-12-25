"""Full-page screenshots at true 1440px and 390px with a local Chrome or Chromium,
plus one crop per top-level section, so the juror sees spacing and alignment
at real size instead of in a shrunk full page.

Standard library only. Chrome's own --screenshot flag cannot go below a 500px
window, so a 390px shot would show a 500px layout cut off at the right. This
module drives Chrome over the DevTools protocol instead and sets the viewport
by emulation, which has no such floor.

Usage: shots.py <file or URL> <output folder> <file prefix>
Set CHROME to the browser binary if it is not found.
"""
import base64
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path



def find_chrome():
    """CHROME from the environment, else a known install location, else PATH."""
    candidates = [os.environ.get("CHROME"),
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  *(shutil.which(n) for n in ("google-chrome", "chromium", "chromium-browser", "chrome"))]
    for path in candidates:
        if path and Path(path).exists():
            return path
    raise RuntimeError("no Chrome or Chromium found, set CHROME to its path")


VIEWPORTS = {"1440": (1440, 900, False), "390": (390, 844, True)}
MIN_CROP_HEIGHT = 40  # thinner boxes are dividers or empty wrappers, not sections

# Top-level page parts in document order: headers, footers, sections and any
# element tagged with data-layout-family (the build rules require the tag, not
# the <section> element), each only if no other such part contains it. Hidden
# or off-screen parts (closed menus, dialogs) are skipped, because their crop
# would show whatever lies underneath. Coordinates are document coordinates.
PART = "header, footer, section, [data-layout-family]"
SECTION_RECTS_JS = (
    f"[...document.querySelectorAll('{PART}')]"
    f".filter(e => !e.parentElement.closest('{PART}'))"
    ".filter(e => { const c = getComputedStyle(e), r = e.getBoundingClientRect();"
    " return c.visibility !== 'hidden' && c.opacity !== '0'"
    " && r.right > 0 && r.left < innerWidth; })"
    ".map(e => { const r = e.getBoundingClientRect();"
    " return [r.top + scrollY, r.height]; })"
)


class DevTools:
    """Minimal WebSocket client, just enough for request/response CDP calls."""

    def __init__(self, ws_url):
        host_port, path = ws_url[len("ws://"):].split("/", 1)
        host, port = host_port.split(":")
        self.sock = socket.create_connection((host, int(port)), timeout=60)
        key = base64.b64encode(os.urandom(16)).decode()
        self.sock.sendall(
            f"GET /{path} HTTP/1.1\r\nHost: {host_port}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n".encode()
        )
        head = b""
        while b"\r\n\r\n" not in head:
            chunk = self.sock.recv(1)
            if not chunk:
                raise RuntimeError("DevTools closed the connection during handshake")
            head += chunk
        if b" 101 " not in head.split(b"\r\n")[0]:
            raise RuntimeError(f"DevTools handshake failed: {head[:80]!r}")
        self.next_id = 0

    def _read(self, n):
        buf = b""
        while len(buf) < n:
            chunk = self.sock.recv(n - len(buf))
            if not chunk:
                raise RuntimeError("DevTools connection closed")
            buf += chunk
        return buf

    def _send_frame(self, text):
        data = text.encode()
        n = len(data)
        if n < 126:
            header = bytes([0x81, 0x80 | n])
        elif n < 65536:
            header = bytes([0x81, 0x80 | 126]) + n.to_bytes(2, "big")
        else:
            header = bytes([0x81, 0x80 | 127]) + n.to_bytes(8, "big")
        mask = os.urandom(4)
        self.sock.sendall(header + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def _recv_message(self):
        parts = []
        while True:
            b1, b2 = self._read(2)
            n = b2 & 0x7F
            if n == 126:
                n = int.from_bytes(self._read(2), "big")
            elif n == 127:
                n = int.from_bytes(self._read(8), "big")
            payload = self._read(n)
            opcode = b1 & 0x0F
            if opcode == 0x8:
                raise RuntimeError("DevTools closed the connection")
            if opcode in (0x9, 0xA):  # ping/pong carry no CDP message
                continue
            parts.append(payload)
            if b1 & 0x80:  # FIN: last fragment of this message
                return b"".join(parts).decode()

    def call(self, method, **params):
        self.next_id += 1
        self._send_frame(json.dumps({"id": self.next_id, "method": method, "params": params}))
        while True:
            msg = json.loads(self._recv_message())
            if msg.get("id") == self.next_id:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                result = msg.get("result", {})
                if "exceptionDetails" in result:
                    raise RuntimeError(f"{method}: {result['exceptionDetails']}")
                return result


def _start_chrome(profile):
    root_flags = ["--no-sandbox"] if hasattr(os, "geteuid") and os.geteuid() == 0 else []
    proc = subprocess.Popen(
        [find_chrome(), *root_flags, "--headless=new", "--disable-gpu", "--hide-scrollbars",
         "--remote-debugging-port=0", f"--user-data-dir={profile}", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    port_file = Path(profile) / "DevToolsActivePort"
    try:
        for _ in range(100):
            if port_file.exists() and port_file.read_text().strip():
                port = port_file.read_text().split()[0]
                pages = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
                page = next((p for p in pages if p["type"] == "page"), None)
                if page:
                    return proc, page["webSocketDebuggerUrl"]
            time.sleep(0.1)
        raise RuntimeError("Chrome did not open a DevTools page within 10 s")
    except BaseException:
        # Never leave a headless Chrome behind, also not on Ctrl-C.
        proc.kill()
        proc.wait()
        raise


def capture(html_path, out_dir, prefix):
    """Write <prefix>-<vp>.png and <prefix>-<vp>-s<NN>.png crops; return their paths.

    html_path is a file path or an http(s) URL, such as a dev server, because
    a built site with absolute asset paths does not load from file://.
    """
    target = str(html_path)
    url = target if target.startswith(("http://", "https://")) else Path(target).resolve().as_uri()
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    profile = tempfile.mkdtemp(prefix="eval-chrome-")
    try:
        proc, ws = _start_chrome(profile)
    except BaseException:
        shutil.rmtree(profile, ignore_errors=True)
        raise
    written = []
    try:
        dt = DevTools(ws)
        dt.call("Page.enable")
        for name, (width, height, mobile) in VIEWPORTS.items():
            dt.call("Emulation.setDeviceMetricsOverride", width=width, height=height,
                    deviceScaleFactor=1, mobile=mobile)
            dt.call("Page.navigate", url=url)
            # Wait for load, webfonts and every image. Lazy images below the
            # fold never load without scrolling, so they are switched to eager;
            # otherwise a correctly lazy-loading build shows empty slots. The
            # page is not scrolled: content hidden behind a scroll reveal stays
            # hidden, which the skill forbids, so the shot should show it.
            dt.call("Runtime.evaluate", awaitPromise=True, expression=(
                "new Promise(r => { const go = () => {"
                " document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');"
                " Promise.all([document.fonts.ready, ...[...document.images].map("
                "i => i.complete ? 0 : i.decode().catch(() => 0))])"
                ".then(() => setTimeout(r, 800)); };"
                " document.readyState === 'complete' ? go() : addEventListener('load', go); })"))
            size = dt.call("Runtime.evaluate", returnByValue=True, expression=(
                "[document.documentElement.clientWidth, document.documentElement.scrollWidth,"
                " document.documentElement.scrollHeight]"))["result"]["value"]
            layout_w, scroll_w, full_h = size
            # A page without initial-scale=1 that overflows gets zoomed out by
            # mobile emulation; report it rather than abort, the juror should see it.
            if layout_w != width:
                print(f"warning: {name}px layout viewport is {layout_w}px (overflow or missing initial-scale)")
            if full_h > 16384:
                print(f"warning: page is {full_h}px tall; Chrome may tile or blank parts above 16384px")
            shot = dt.call("Page.captureScreenshot", format="png", captureBeyondViewport=True,
                           clip={"x": 0, "y": 0, "width": width, "height": full_h, "scale": 1})
            path = out_dir / f"{prefix}-{name}.png"
            path.write_bytes(base64.b64decode(shot["data"]))
            written.append(path)
            note = f", horizontal overflow {scroll_w}px" if scroll_w > width else ""
            print(f"{path} ({width}x{full_h}{note})")
            rects = dt.call("Runtime.evaluate", returnByValue=True,
                            expression=SECTION_RECTS_JS)["result"]["value"]
            crops = [(top, h) for top, h in rects if h >= MIN_CROP_HEIGHT]
            # Crops of an earlier build in the same folder would reach the
            # juror as sections that no longer exist.
            for old in out_dir.glob(f"{prefix}-{name}-s*.png"):
                old.unlink()
            if not crops:
                print(f"warning: no header, section or footer found at {name}px; no crops")
            for i, (top, h) in enumerate(crops, 1):
                if h > 16384:
                    print(f"warning: section {i} at {name}px is {h:.0f}px tall; crop cut at 16384px")
                    h = 16384
                shot = dt.call("Page.captureScreenshot", format="png", captureBeyondViewport=True,
                               clip={"x": 0, "y": top, "width": width, "height": h, "scale": 1})
                crop = out_dir / f"{prefix}-{name}-s{i:02d}.png"
                crop.write_bytes(base64.b64decode(shot["data"]))
                written.append(crop)
            print(f"{len(crops)} section crops at {name}px")
    finally:
        proc.kill()
        proc.wait()
        shutil.rmtree(profile, ignore_errors=True)
    return written


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    capture(*sys.argv[1:4])
