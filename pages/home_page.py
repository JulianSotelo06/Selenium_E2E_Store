from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys  # <--- ESTA ES LA QUE FALTA
from pages.base_page import BasePage

class HomePage(BasePage):
    # Localizadores
    SEARCH_INPUT = (By.NAME, "s")
    # Este selector busca los títulos de los productos en la lista de resultados
    SEARCH_RESULTS = (By.CSS_SELECTOR, ".product-description h2 a")

    def search_for(self, text):
        """Escribe el producto y presiona la tecla ENTER."""
        # Usamos find_element de la BasePage para asegurar que el buscador sea visible
        search_field = self.find_element(self.SEARCH_INPUT)
        search_field.clear()
        search_field.send_keys(text)
        search_field.send_keys(Keys.ENTER) # Simula el teclado físico

    def get_product_names(self):
        """Retorna una lista con los nombres de todos los productos visibles."""
        # find_elements (en plural) devuelve una LISTA de todos los que coincidan
        elements = self.driver.find_elements(*self.SEARCH_RESULTS)
        return [el.text for el in elements]