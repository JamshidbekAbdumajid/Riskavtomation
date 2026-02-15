from pages.home_page import HomePage


def test_open_site_and_go_to_login(page):
    home = HomePage(page)
    home.go_to_login()

    assert "login" in page.url.lower()
