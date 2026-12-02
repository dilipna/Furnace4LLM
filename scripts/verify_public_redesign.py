import argparse
import atexit
import json
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

parser = argparse.ArgumentParser(description="Verify the recorded-only website on loopback.")
parser.add_argument(
    "--url", default="http://127.0.0.1:3127", help="Read-only website origin to verify"
)
parser.add_argument("--serve", action="store_true", help="Serve apps/web/out during verification")
args = parser.parse_args()
base = args.url.rstrip("/")
if args.serve and base != "http://127.0.0.1:3127":
    parser.error("--serve uses the default loopback URL")
if args.serve:

    class ExportHandler(SimpleHTTPRequestHandler):
        def send_head(self):
            target = Path(self.translate_path(self.path))
            if not target.suffix and target.with_suffix(".html").is_file():
                self.path = self.path.split("?")[0].rstrip("/") + ".html"
            return super().send_head()

    server = ThreadingHTTPServer(
        ("127.0.0.1", 3127), partial(ExportHandler, directory="apps/web/out")
    )
    threading.Thread(target=server.serve_forever, daemon=True).start()
    atexit.register(server.server_close)
    atexit.register(server.shutdown)

root = Path("dist/neon-site")
root.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    response = page.goto(base)
    assert response is not None and response.status == 200
    expect(page.get_by_role("heading", name="You build the model.", exact=False)).to_be_visible()
    page.get_by_role("button", name="Evaluate", exact=True).click()
    expect(page.get_by_role("heading", name="See what actually works")).to_be_visible()
    page.get_by_role("button", name="Recover", exact=True).click()
    expect(page.get_by_role("heading", name="A restart with evidence")).to_be_visible()
    page.get_by_role("button", name="Serve", exact=True).click()
    page.screenshot(path=str(root / "home-desktop.png"))
    page.screenshot(path=str(root / "home-full.png"), full_page=True)
    routes = [
        "/",
        "/start",
        "/demo",
        "/docs",
        "/security",
        "/pricing",
        "/releases",
        "/faq",
        "/support",
        "/about",
        "/privacy",
        "/terms",
        "/earlier-work",
        "/examples/documents",
        "/researchers",
    ]
    links = set()
    for route in routes:
        response = page.goto(base + route)
        assert response is not None and response.status == 200, route
        expect(page.locator("h1")).to_be_visible()
        if route == "/pricing":
            expect(
                page.get_by_role(
                    "heading", name="Start free. Delegate operations later.", exact=True
                )
            ).to_be_visible()
        for a in page.locator("a[href]").all():
            href = a.get_attribute("href") or ""
            if href.startswith("/") and not href.startswith("//"):
                links.add(href.split("#")[0])
        for image in page.locator("img").all():
            image.scroll_into_view_if_needed()
            expect(image).to_have_js_property("complete", True)
            assert image.evaluate("i=>i.naturalWidth>0")
    for link in links:
        assert page.request.get(base + link).ok, link
    page.set_viewport_size({"width": 390, "height": 844})
    page.goto(base)
    page.screenshot(path=str(root / "home-mobile.png"), full_page=True)
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), (
        "mobile overflow"
    )
    expect(page.get_by_role("link", name="Installer build status")).to_be_visible()
    assert not page.get_by_role("link", name="Download Furnace", exact=True).count()
    page.emulate_media(reduced_motion="reduce")
    assert page.locator(".orbit-one").evaluate("e=>getComputedStyle(e).animationName") == "none"
    assert not errors, errors
    (root / "verification.json").write_text(
        json.dumps(
            {
                "routes": routes,
                "internal_links": len(links),
                "page_errors": errors,
                "workflow_buttons": "passed",
                "mobile_overflow": False,
                "reduced_motion": "passed",
                "installer_not_published": True,
            },
            indent=2,
        )
    )
    b.close()
print(
    "Browser checks passed: 15 routes, links, images, interactions, mobile layout and reduced motion."
)
