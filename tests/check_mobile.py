"""Run against a built site. Requires Python Playwright and Chromium."""
import os
import sys
from playwright.sync_api import sync_playwright

ROUTES = {"": ".plist", "thon": ".hit", "lichsu": ".hit", "bando": "svg path",
          "bando/01": "svg path", "chatluong": "tbody td", "api": ".endpoint",
          "01": ".tabs", "01/ubnd": ".olist", "01-00004": ".jump",
          "79": ".tabs", "68-24781": ".jump", "downloads": ".package"}
WIDTHS = [320, 360, 390, 430, 768, 960, 1024, 1280]


def run():
    with sync_playwright() as driver:
        browser = driver.chromium.launch(executable_path=os.getenv("CHROME_BIN"))
        page = browser.new_page(service_workers="block")
        page.set_default_timeout(15000)
        for route, ready in ROUTES.items():
            page.goto(sys.argv[1].rstrip("/") + "/#" + route)
            page.wait_for_selector(ready, state="attached")
            if route == "api":
                page.click("#openapi_json .try-btn")
                page.wait_for_function("document.querySelector('#openapi_json .try-output').textContent.includes('openapi')")
            if route == "chatluong":
                assert page.locator("tbody tr").count() == 34
            page.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
            for width in WIDTHS:
                page.set_viewport_size({"width":width, "height":844})
                errors = page.evaluate("""() => [...document.querySelectorAll('html,body,main,nav,section,div,pre,table,ul,article,details')]
                  .filter(e => e.clientWidth && e.scrollWidth > e.clientWidth + 1 && e.tagName !== 'THEAD')
                  .map(e => [e.tagName,e.className,e.scrollWidth,e.clientWidth])""")
                assert not errors, (route, width, errors[:5])
                if route == "chatluong" and width < 600:
                    assert page.locator(".metric-label").first.is_visible()
                if os.getenv("SCREENSHOTS") and width == 390:
                    page.screenshot(path="/tmp/mobile-" + route.replace("/", "_") + ".png")
            print("OK", route or "home")
        browser.close()


if __name__ == "__main__":
    run()
