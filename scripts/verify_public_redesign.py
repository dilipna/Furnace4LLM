import argparse
import atexit
import hashlib
import json
import threading
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import expect, sync_playwright
from preview_site import ExportHandler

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
    expect(page.get_by_role("heading", name="Your model.", exact=False)).to_be_visible()
    navigation = page.get_by_role("navigation", name="Main navigation", exact=True)
    assert navigation.get_by_role("link").count() == 4
    for name, path in [
        ("Try It", "/start"),
        ("What Is It", "/demo"),
        ("Support", "/support"),
        ("Pricing", "/pricing"),
    ]:
        expect(navigation.get_by_role("link", name=name, exact=True)).to_have_attribute(
            "href", path
        )
    expect(page.locator(".preview-frame img")).to_have_js_property("complete", True)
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

    menu = page.get_by_role("button", name="Menu", exact=True)
    expect(menu).to_have_attribute("aria-expanded", "false")
    menu.click()
    expect(page.get_by_role("button", name="Close", exact=True)).to_have_attribute(
        "aria-expanded", "true"
    )
    page.keyboard.press("Escape")
    expect(menu).to_have_attribute("aria-expanded", "false")
    expect(menu).to_be_focused()
    menu.click()
    page.get_by_role("navigation", name="Main navigation", exact=True).get_by_role(
        "link", name="Try It", exact=True
    ).click()
    expect(page).to_have_url(base + "/start")
    expect(page.get_by_role("button", name="Menu", exact=True)).to_have_attribute(
        "aria-expanded", "false"
    )
    page.set_viewport_size({"width": 1440, "height": 1000})
    page.goto(base + "/demo")
    video = page.locator("video")
    video.evaluate("v => v.load()")
    page.wait_for_function(
        "Number.isFinite(document.querySelector('video').duration) && document.querySelector('video').readyState >= 2"
    )
    duration = video.evaluate("v => v.duration")

    video.evaluate("v => {v.muted=true; return v.play();}")
    page.wait_for_function("document.querySelector('video').currentTime > 0.5")
    video.evaluate("v => {v.pause(); v.currentTime=v.duration-2;}")
    page.wait_for_function(
        "!document.querySelector('video').seeking && document.querySelector('video').currentTime > document.querySelector('video').duration-3"
    )
    expect(page.locator("track")).to_have_attribute("src", "/product/release-tour/captions.vtt")
    record = page.request.get(base + "/product/release-tour/record.json").json()
    assert duration >= record["events"][-1]["seconds"]
    assert {"kit", "observe", "export", "stop"}.issubset(
        {event["stage"] for event in record["events"]}
    )
    # Genuine historical footage must keep its own identity when a new installer
    # is released. Check the visible boundary rather than relabeling the recording.
    page.get_by_text("Transcript and recording details", exact=True).click()
    expect(page.get_by_test_id("recording-source")).to_have_text(record["source_commit"][:7])
    expect(page.locator(".film-details")).to_contain_text(
        "It documents that recorded build, not acceptance of a newer download."
    )
    video_bytes = page.request.get(base + record["video"]).body()
    assert hashlib.sha256(video_bytes).hexdigest() == record["sha256"]
    assert len(video_bytes) == record["bytes"]
    mp4_bytes = page.request.get(base + record["mp4"]["video"]).body()
    assert len(mp4_bytes) == record["mp4"]["bytes"]
    assert hashlib.sha256(mp4_bytes).hexdigest() == record["mp4"]["sha256"]
    assert not errors, errors
    (root / "verification.json").write_text(
        json.dumps(
            {
                "routes": routes,
                "internal_links": len(links),
                "page_errors": errors,
                "primary_navigation": "passed",
                "mobile_menu": "passed",
                "video_playback_and_seeking": "passed",
                "video_duration_seconds": duration,
                "recording_source_commit": record["source_commit"],
                "recording_last_event": record["events"][-1]["stage"],
                "video_hash_matches_record": True,
                "mobile_overflow": False,
            },
            indent=2,
        )
    )
    b.close()
print(
    "Browser checks passed: 15 routes, links, images, navigation, mobile menu and actual video playback/seek/hash."
)
