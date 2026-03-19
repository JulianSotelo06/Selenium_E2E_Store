import pytest
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By


# El decorador @pytest.mark.parametrize permite probar varios datos en un solo test
@pytest.mark.parametrize("email, password", [
    ("usuario_falso@test.com", "ClaveIncorrecta123"),
    ("otro_error@gmail.com", "ClaveErronea")
])
def test_login_fallido(driver, email, password):
    """Prueba que el sistema muestra un error con credenciales inválidas."""

    # 1. Abrir la página de la tienda
    driver.get("https://teststore.automationtesting.co.uk/")

    # 2. Inicializar la página de Login
    login_page = LoginPage(driver)

    # 3. Navegar al formulario de login e intentar entrar
    login_page.navigate_to_login()
    login_page.login(email, password)

    # 4. Localizador del mensaje de error (Aparece una alerta roja)
    # Lo buscamos directamente aquí para validar el texto
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".alert-danger")

    # 5. ASERCIÓN: Verificamos que el mensaje de error sea visible y contenga el texto esperado
    mensaje_texto = login_page.get_text(ERROR_MESSAGE)

    assert "Authentication failed" in mensaje_texto
    print(f"Test exitoso: Se bloqueó el acceso a {email} con el mensaje: {mensaje_texto}")