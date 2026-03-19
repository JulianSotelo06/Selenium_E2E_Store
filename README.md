**🛒 Selenium E2E Test Store - QA Automation Project**

Este proyecto es una suite de pruebas automatizadas de extremo a extremo (E2E) para la plataforma TestStore. Aplica el patrón de diseño Page Object Model (POM) para separar la lógica de los elementos de la página de los casos de prueba, facilitando el mantenimiento y la escalabilidad.

**🚀 Tecnologías y Herramientas**

- Lenguaje: Python 3.12+

- Framework: Pytest

- Automatización: Selenium WebDriver

- Navegador: Chrome (con ChromeDriver)

- Patrón de Diseño: Page Object Model (POM)

**🛠️ Arquitectura del Proyecto**

Selenium_E2E_Store/
│

├── pages/               # Clases Page Object

│   ├── base_page.py     # Wrappers de Selenium (esperas explícitas, clicks, typing)

│   ├── home_page.py     # Elementos y acciones de la página principal

│   └── product_page.py  # Lógica de productos y personalización
│

├── tests/               # Casos de prueba (Test Suites)

│   └── test_cart.py     # Flujos de búsqueda y carrito de compras

│
├── conftest.py          # Configuración de Fixtures (Setup & Teardown del Driver)

├── requirements.txt     # Dependencias del proyecto

└── README.md            # Documentación

**🧪 Escenario de Prueba: Flujo de Compra con Personalización**

El test principal valida el flujo completo desde que el usuario llega a la tienda hasta que el producto está listo para el checkout.

**Pasos automatizados:**

1. **Búsqueda:** Localiza el producto "Mug" mediante la barra de búsqueda.

2. **Selección:** Identifica y hace clic en el primer resultado relevante.

3. **Personalización:** Escribe un mensaje en el campo requerido y guarda la configuración.

4. **Carrito:** Agrega el producto y valida la transición al modal de confirmación.

**💡 Desafío Técnico: Manejo de Requisitos Bloqueantes**

Durante el desarrollo, se identificó que el botón "Add to Cart" permanecía inhabilitado si no se cumplía primero con la personalización del producto.

**Problema:** Un TimeoutException ocurría porque el botón de compra no era interactuable de inmediato.

**Solución:** Se analizó el DOM para identificar el campo de texto dinámico (#field-textField1) y el botón de guardado (submitCustomizedData). Se implementó una lógica de interacción previa que asegura que la personalización se guarde antes de intentar la compra, simulando fielmente el comportamiento de un usuario real.