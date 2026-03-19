import pytest
from pages.home_page import HomePage


def test_search_validation(driver):
    """Valida que la búsqueda de productos devuelva resultados relevantes."""
    home = HomePage(driver)

    # 1. Ir a la tienda
    driver.get("https://teststore.automationtesting.co.uk/")

    # 2. Buscar un producto
    product_to_find = "Mug"
    home.search_for(product_to_find)

    # 3. Obtener resultados
    results = home.get_product_names()

    # 4. Aserciones (Validaciones)
    assert len(results) > 0, f"Error: No se encontraron productos para '{product_to_find}'"

    # Verificamos que el primer resultado contenga la palabra buscada (case-insensitive)
    assert product_to_find.lower() in results[0].lower(), \
        f"Error: El producto '{results[0]}' no coincide con la búsqueda '{product_to_find}'"

    print(f"Test exitoso: Se encontraron {len(results)} productos para '{product_to_find}'")