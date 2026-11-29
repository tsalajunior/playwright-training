from pathlib import Path
from playwright.sync_api import expect, Playwright
import datetime

path = Path(__file__).parent / "traces"


def test_video_recording(playwright: Playwright):
    browser = playwright.firefox.launch(headless=False)
    context = browser.new_context()
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")

    # starting the trace
    context.tracing.start(screenshots=True, snapshots=True)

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

    # stopping the trace
    context.tracing.stop(path=path / f"traces_{timestamp}.zip")

    context.close()
    browser.close()
