from pathlib import Path
from playwright.sync_api import sync_playwright


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width in (375, 1200):
        page = browser.new_page(viewport={"width": width, "height": 900}, offline=True)
        page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        for label, count in [("Job offer", 1), ("SMS", 2), ("Email", 0)]:
            page.get_by_text(label, exact=True).click()
            page.click("#review")
            assert page.locator("li").count() == count
        for message in ["Send your password", "Buy gift cards", "Install AnyDesk"]:
            page.fill("#msg", message)
            page.click("#review")
            assert page.locator("li").count() == 1
        page.fill("#msg", "<img src=x>")
        assert not page.locator("li").count()
        page.click("#review")
        assert not page.locator("img").count()
        page.click("#clear")
        assert page.input_value("#msg") == ""
        page.click("#review")
        assert page.inner_text("#heading") == "Enter a message first"
        page.close()
    browser.close()
print("Offline checks passed at 375px and 1200px")
