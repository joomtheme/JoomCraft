"""Verify actual public Joomla menu routes and capture article screenshots."""
from pathlib import Path
from urllib.parse import urlsplit

def verify(base, fixture, output: Path):
    from playwright.sync_api import sync_playwright
    output.mkdir(exist_ok=False)
    origin = urlsplit(base)
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for width in (375, 1440):
            context = browser.new_context(viewport={"width": width, "height": 900}, service_workers="block")
            def route(r):
                url = urlsplit(r.request.url)
                if (url.scheme, url.netloc) == (origin.scheme, origin.netloc):
                    r.continue_()
                else:
                    r.abort()
            context.route("**/*", route)
            page = context.new_page()
            for index, title in enumerate(fixture["titles"]):
                row = {"viewport": width, "article": index + 1, "status": "fail"}
                try:
                    response = page.goto(base + "/", wait_until="load", timeout=30000)
                    assert response and response.ok
                    links = page.locator(".jc-nav .mod-menu a")
                    assert links.count() == len(fixture["titles"]) + 1
                    with page.expect_navigation(wait_until="load", timeout=30000):
                        links.nth(index + 1).click()
                    article = page.locator(".com-content-article")
                    assert article.count() == 1 and title in article.inner_text()
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
                    screenshot = f"article-{index+1}-{width}.png"
                    page.screenshot(path=str(output / screenshot), full_page=True)
                    row.update(status="pass", screenshot=screenshot)
                except Exception as exc:
                    row["error_type"] = type(exc).__name__
                results.append(row)
            context.close()
        browser.close()
    return results
