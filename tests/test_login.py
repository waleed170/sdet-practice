from app import login


def test_login_with_valid_credentials():
    result = login("admin", "admin123")

    assert result == "Login successful"


def test_login_with_invalid_password():
    result = login("admin", "wrong123")

    assert result == "Invalid username or password"


def test_login_with_invalid_username():
    result = login("wronguser", "admin123")

    assert result == "Invalid username or password"


def test_login_with_empty_username():
    result = login("", "admin123")

    assert result == "Invalid username or password"


def test_login_with_empty_password():
    result = login("admin", "")

    assert result == "Invalid username or password"