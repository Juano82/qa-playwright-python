from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_message = page.locator('[data-test="error"]')

    def navegar(self):
        self.page.goto("https://saucedemo.com")

    def iniciar_sesion(self, usuario: str, clave: str):
        self.username_input.fill(usuario)
        self.password_input.fill(clave)
        self.login_button.click()
