import pytest
from playwright.sync_api import expect, Playwright, Page

search_items = ["laptop", "card", "computer", "monitor", "smartphone"]


@pytest.mark.parametrize("item", search_items)
def test_search_items(item, page: Page):
    page.goto("https://demowebshop.tricentis.com/")
    page.locator("#small-searchterms").fill(item)  # need to pass item name
    page.locator(".button-1.search-box-button").click()

    first_result = page.locator("h2 a").nth(0)
    expect(first_result).to_contain_text(item, ignore_case=True)
