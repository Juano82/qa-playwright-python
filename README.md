# 🛒 QA Automation E-Commerce (Playwright + Python)

Suite de pruebas automatizadas End-to-End (E2E) desarrollada en **Python** utilizando **Playwright**, **Pytest** y el patrón de diseño **Page Object Model (POM)** sobre la plataforma de práctica [SauceDemo](https://saucedemo.com).

## 🚀 Tecnologías utilizadas
* **Lenguaje:** Python 3
* **Framework de Automatización:** Playwright
* **Test Runner:** Pytest
* **Reportes:** Pytest-HTML
* **Patrón de diseño:** Page Object Model (POM)

## 📂 Estructura del proyecto
```text
qa-proyecto-ecommerce/
├── pages/               # Clases Page Object con selectores y acciones por pantalla
│   ├── login_page.py
│   ├── inventory_page.py
│   └── checkout_page.py
├── tests/               # Casos de prueba automatizados
│   └── test_ecommerce.py
├── pytest.ini           # Configuración de Pytest y reportes HTML
└── requirements.txt     # Dependencias del proyecto
```

## 🧪 Casos de prueba cubiertos
1. **Login exitoso:** Validación de ingreso con credenciales válidas y redirección al catálogo.
2. **Login fallido (Caso negativo):** Verificación de mensaje de error ante contraseña incorrecta.
3. **Flujo de compra completo (E2E):** Login, selección de producto, validación de contador en carrito, carga de datos de envío y confirmación final de orden.

## ⚙️ Instalación y ejecución local

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Juano82/qa-playwright-python.git

   cd qa-playwright-python
   ```

2. **Crear y activar entorno virtual:**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/Mac:
   source venv/bin/activate
   ```

3. **Instalar dependencias y navegadores:**
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

4. **Ejecutar las pruebas:**
   ```bash
   pytest --headed
   ```
   Al finalizar, se generará automáticamente el archivo `reporte.html` con el detalle de la ejecución.
