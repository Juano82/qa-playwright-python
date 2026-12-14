from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.boton_checkout = page.locator('[data-test="checkout"]')
        self.nombre_input = page.locator('[data-test="firstName"]')
        self.apellido_input = page.locator('[data-test="lastName"]')
        self.codigo_postal_input = page.locator('[data-test="postalCode"]')
        self.boton_continuar = page.locator('[data-test="continue"]')
        self.boton_finalizar = page.locator('[data-test="finish"]')
        self.mensaje_confirmacion = page.locator(".complete-header")

    def completar_compra(self, nombre: str, apellido: str, cp: str):
        self.boton_checkout.click()
        self.nombre_input.fill(nombre)
        self.apellido_input.fill(apellido)
        self.codigo_postal_input.fill(cp)
        self.boton_continuar.click()
        self.boton_finalizar.click()
