from pathlib import Path
from playwright.sync_api import expect, Playwright

path = Path(__file__).parent / "videos"


def test_video_recording(playwright: Playwright):
    browser = playwright.firefox.launch(headless=False)
    context = browser.new_context(
        record_video_dir=path, record_video_size={"width": 1024, "height": 768}
    )
    page = context.new_page()
    page.goto("https://demoblaze.com/index.html")
    page.locator("#login2").click()
    page.locator("#loginusername").fill("pavanol")
    page.locator("#loginpassword").fill("test@123")
    page.locator("button:has-text('Log in')").click()
    expect(page.locator("#logout2")).to_be_visible(timeout=10000)
    expect(page.locator("#nameofuser")).to_contain_text(
        "Welcome pavanol", timeout=10000
    )

    context.close()
    browser.close()