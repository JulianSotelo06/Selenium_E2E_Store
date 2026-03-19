import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    # Esto descarga e instala el driver correcto automáticamente
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()

    # Iniciar el navegador
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()

    yield driver  # Aquí es donde se ejecutan los tests

    driver.quit()  # Se cierra al terminar