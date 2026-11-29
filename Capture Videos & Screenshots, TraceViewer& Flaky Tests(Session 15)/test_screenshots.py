from pathlib import Path
from playwright.sync_api import expect, Page
import time
import datetime

path = Path(__file__).parent / "screenshots"


def test_screenshots(page: Page):
    page.goto("https://demowebshop.tricentis.com/")
    # timestamp = str(int(time.time()))
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")

    """ Screenshot test"""
    # page screenshot (partially)
    page.screenshot(path=path / f"homepage_{timestamp}.png")

    # full page screenshot
    page.screenshot(path=path / f"fullpage_{timestamp}.png", full_page=True)

    # specific element of the page screenshot
    logo = page.locator(".product-grid.home-page-product-grid")
    logo.screenshot(path=path / f"product_grid_{timestamp}.png")