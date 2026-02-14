from pages.base_page import BasePage

class LoginPage(BasePage):

    username = "//input[@id='user-name']"
    password = "//input[@id='password']"
    login_btn = "//input[@id='login-button']"

    swag_logo = "//div[@class='app_logo']"
    add_to_cart = "//button[contains(text(),'Add to cart')]"
    cart_badge = "//span[@class='shopping_cart_badge']"

    menu_btn = "//button[@id='react-burger-menu-btn']"
    logout_btn = "//a[@id='logout_sidebar_link']"

    def login(self):
        self.type_text(self.username, "standard_user")
        self.type_text(self.password, "secret_sauce")
        self.click(self.login_btn)

    def verify_logo(self):
        return self.get_text(self.swag_logo)

    def add_item(self):
        self.click(self.add_to_cart)

    def get_cart_count(self):
        return self.get_text(self.cart_badge)

    def logout(self):
        self.click(self.menu_btn)
        self.click(self.logout_btn)
