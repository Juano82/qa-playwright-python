from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.titulo = page.locator(".title")
        self.boton_agregar_mochila = page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')
        self.globo_carrito = page.locator(".shopping_cart_badge")
        self.icono_carrito = page.locator(".shopping_cart_link")

    def agregar_mochila(self):
        self.boton_agregar_mochila.click()

    def ir_al_carrito(self):
        self.icono_carrito.click()
