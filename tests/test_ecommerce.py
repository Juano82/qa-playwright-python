import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

def test_login_exitoso(page: Page):
    login = LoginPage(page)
    inventario = InventoryPage(page)

    login.navegar()
    login.iniciar_sesion("standard_user", "secret_sauce")

    expect(page).to_have_url(re.compile(".*inventory.html"))
    expect(inventario.titulo).to_have_text("Products")

def test_login_contrasena_incorrecta(page: Page):
    login = LoginPage(page)

    login.navegar()
    login.iniciar_sesion("standard_user", "clave_erronea")

    expect(login.error_message).to_be_visible()
    expect(login.error_message).to_contain_text("Username and password do not match")

def test_compra_completa_end_to_end(page: Page):
    login = LoginPage(page)
    inventario = InventoryPage(page)
    checkout = CheckoutPage(page)

    # 1. Login
    login.navegar()
    login.iniciar_sesion("standard_user", "secret_sauce")

    # 2. Agregar producto e ir al carrito
    inventario.agregar_mochila()
    expect(inventario.globo_carrito).to_have_text("1")
    inventario.ir_al_carrito()

    # 3. Completar datos de envío y finalizar orden
    checkout.completar_compra("Juan", "Pérez", "1856")

    # 4. Validar compra exitosa
    expect(checkout.mensaje_confirmacion).to_have_text("Thank you for your order!")
