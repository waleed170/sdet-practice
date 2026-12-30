
import pytest
from playwright.sync_api import Page, expect


def fill_registration_form(page, password="Abcdef12",
                          confirm_password="Abcdef12",
                          email="waleed@example.com"):

    page.goto("http://127.0.0.1:5000")

    page.get_by_label("Name", exact=True).fill("Waleed")
    page.get_by_label("Email", exact=True).fill(email)
    page.get_by_label("Password", exact=True).fill(password)
    page.get_by_label("Confirm Password", exact=True).fill(confirm_password)

    page.get_by_role("button", name="Register").click()


def test_successful_registration(page: Page):
    fill_registration_form(page)

    expect(page.locator("#message")).to_have_text(
        "Registration successful!"
    )


@pytest.mark.parametrize(
    "password, expected_message",
    [
        ("Abc1234", "Password must contain at least 8 characters."),
        ("abcdef12", "Password must contain at least one uppercase letter."),
        ("Abcdefgh", "Password must contain at least one number."),
    ],
)
def test_invalid_passwords(page: Page, password, expected_message):
    fill_registration_form(
    page,
    password=password,
    confirm_password=password
)

    expect(page.locator("#message")).to_have_text(expected_message)


def test_invalid_email(page: Page):
    fill_registration_form(page, email="waleedexample.com")

    expect(page.locator("#message")).to_have_text(
        "Please enter a valid email address."
    )


def test_password_mismatch(page: Page):
    fill_registration_form(
        page,
        password="Abcdef12",
        confirm_password="Different12"
    )

    expect(page.locator("#message")).to_have_text(
        "Passwords do not match."
    )


def test_missing_name(page: Page):
    page.goto("http://127.0.0.1:5000")

    page.get_by_label("Email", exact=True).fill("waleed@example.com")
    page.get_by_label("Password", exact=True).fill("Abcdef12")
    page.get_by_label("Confirm Password", exact=True).fill("Abcdef12")

    page.get_by_role("button", name="Register").click()

    expect(page.locator("#message")).to_have_text(
        "All fields are required."
    )


def test_password_exactly_8_characters(page: Page):
    fill_registration_form(
        page,
        password="Abcdef12",
        confirm_password="Abcdef12"
    )

    expect(page.locator("#message")).to_have_text(
        "Registration successful!"
    )


def test_password_with_7_characters_is_rejected(page: Page):
    fill_registration_form(
        page,
        password="Abc1234",
        confirm_password="Abc1234"
    )

    expect(page.locator("#message")).to_have_text(
        "Password must contain at least 8 characters."
    )