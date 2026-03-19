import pytest
from pages.home_page import HomePage
from pages.product_page import ProductPage
from selenium.webdriver.common.by import By


def test_add_to_cart_flow(driver):
    home = HomePage(driver)
    product = ProductPage(driver)

    # 1. Navegación y Búsqueda
    driver.get("https://teststore.automationtesting.co.uk/")
    home.search_for("Mug")

    # 2. Selección del producto
    FIRST_PRODUCT_LINK = (By.XPATH, "(//h2[@class='h3 product-title']/a)[1]")
    home.click_element(FIRST_PRODUCT_LINK)

    # 3. Personalizar para activar el botón
    product.fill_customization("QA Automation Test - Julian")

    # 4. Agregar al carrito
    product.add_selected_product_to_cart()

