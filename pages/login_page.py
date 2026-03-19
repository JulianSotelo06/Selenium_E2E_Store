from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # --- LOCALIZADORES (La "dirección" de los elementos) ---
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    SIGN_IN_BUTTON = (By.ID, "submit-login")
    LOGIN_LINK = (By.CSS_SELECTOR, ".user-info a") # El botón "Iniciar sesión" del Home

    def __init__(self, driver):
        # Llamamos al constructor de BasePage para inicializar el driver y el wait
        super().__init__(driver)

    def navigate_to_login(self):
        """Hace clic en el enlace de la cabecera para ir al formulario."""
        self.click_element(self.LOGIN_LINK)

    def login(self, email, password):
        """Realiza el flujo completo de inicio de sesión."""
        # Usamos los métodos de la BasePage que ya tienen esperas incluidas
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click_element(self.SIGN_IN_BUTTON)