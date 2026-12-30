from playwright.sync_api import Page, expect

def test_homepage_title(page: Page):
    page.goto("https://example.com")

    expect(page).to_have_title("Example Domain")
    expect(page).to_have_url("https://example.com/")