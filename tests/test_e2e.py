"""End-to-end tests in a real browser (Chromium via Playwright): what a visitor actually sees.

    pip install -r requirements-dev.txt && playwright install chromium && pytest
"""
import http.server
import threading
from functools import partial
from pathlib import Path

import pytest
from playwright.sync_api import Page, sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TABS = ["overview", "intake", "stage-gates", "steering-forum", "dependencies", "stakeholders",
        "operating-rhythm", "leadership-update", "agents", "under-the-hood"]
SCENARIOS = ["calm", "crisis", "release", "planning"]


@pytest.fixture(scope="session")
def base_url():
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/index.html"
    server.shutdown()


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


@pytest.fixture
def page(browser):
    pg = browser.new_page(viewport={"width": 1280, "height": 900})
    pg.errors = []
    pg.on("pageerror", lambda e: pg.errors.append(str(e)))
    pg.on("console", lambda m: pg.errors.append(m.text) if m.type == "error" else None)
    yield pg
    pg.close()


def view_text(page: Page) -> str:
    return page.locator("#view").inner_text()


@pytest.mark.parametrize("scenario", SCENARIOS)
@pytest.mark.parametrize("tab", TABS)
def test_every_tab_renders_in_every_scenario_without_errors(page, base_url, scenario, tab):
    page.goto(f"{base_url}#{scenario}/{tab}")
    page.wait_for_function("document.querySelector('#view') && document.querySelector('#view').innerText.length > 50")
    assert len(view_text(page)) > 50
    assert not page.errors, page.errors


def test_deep_link_opens_the_named_tab(page, base_url):
    page.goto(f"{base_url}#crisis/stakeholders")
    active = page.locator("#tabs .on, #tabs [aria-selected='true'], #tabs .active").first
    assert "stakeholder" in active.inner_text().lower()


def test_clicking_a_tab_updates_the_url(page, base_url):
    page.goto(base_url)
    page.locator("#tabs").get_by_text("Steering forum", exact=False).first.click()
    page.wait_for_function("location.hash.includes('steering-forum')")
    assert page.url.endswith("#steering-forum")


def test_scenarios_change_the_scorecard(page, base_url):
    page.goto(f"{base_url}#calm/overview")
    calm = view_text(page)
    page.goto(f"{base_url}#crisis/overview")
    page.wait_for_timeout(200)
    assert view_text(page) != calm


def test_simulate_advances_the_week(page, base_url):
    page.goto(f"{base_url}#crisis/overview")
    before = view_text(page)
    page.locator("#simBtn").click()
    page.wait_for_timeout(300)
    assert view_text(page) != before and not page.errors


def test_usable_on_a_phone(browser, base_url):
    pg = browser.new_page(viewport={"width": 390, "height": 844})
    pg.goto(f"{base_url}#overview")
    overflow = pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
    pg.close()
    assert overflow <= 1, f"page is {overflow}px wider than a phone screen"
