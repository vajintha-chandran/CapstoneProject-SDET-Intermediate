from pages.login_page import LoginPage

def test_case(driver):

    page = LoginPage(driver)

    page.login()

    assert page.verify_logo() == "Swag Labs"

    page.add_item()

    assert page.get_cart_count() == "1"

    page.logout()
