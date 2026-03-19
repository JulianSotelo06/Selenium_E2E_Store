from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    # Usamos el ID exacto que encontraste o el Name
    CUSTOM_TEXT_FIELD = (By.ID, "field-textField1")
    SAVE_CUSTOMIZATION_BTN = (By.NAME, "submitCustomizedData")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, ".add-to-cart")

    def fill_customization(self, message):
        """Escribe el mensaje y guarda la personalización."""
        # Esperamos a que el campo sea visible y escribimos
        self.type_text(self.CUSTOM_TEXT_FIELD, message)
        # Hacemos clic en el botón de 'Save Customization'
        self.click_element(self.SAVE_CUSTOMIZATION_BTN)

    def add_selected_product_to_cart(self):
        """Hace clic en el botón de agregar al carrito (ahora habilitado)."""
        self.click_element(self.ADD_TO_CART_BTN)