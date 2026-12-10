# Proyecto Final: Automation Testing

Framework de automatización de pruebas UI y API, desarrollado con Python, Pytest, Selenium WebDriver y Requests.

Utiliza **SauceDemo** para las pruebas de interfaz y **JSONPlaceholder** para las pruebas de API. Implementa Page Object Model (POM), parametrización de datos y generación de reportes HTML.

## Tecnologías

- Python
- Pytest
- Selenium WebDriver
- Requests
- pytest-html
- uv

## Estructura

```text
proyecto-final-automation-testing-elian-jofre/
├── data/           # Datos externos de prueba
├── src/
│   ├── pages/      # Page Objects
│   ├── tests/      # Pruebas UI y API
│   ├── utils/      # Navegador y logging
│   └── config.py   # Configuración
├── reportes/       # Reporte HTML y logs
├── capturas/       # Screenshots de fallos UI
├── README.md
├── pyproject.toml
├── pytest.ini
└── uv.lock
```

## Instalación

Se requiere Python 3 y las dependencias declaradas en `pyproject.toml`.

**Con pip:**

```bash
python -m venv .venv
source .venv/bin/activate

pip install .
```

**Con uv:**

```bash
uv sync
```

## Ejecución

Ejecutar todas las pruebas:

```bash
python -m pytest
```

Ejecutar pruebas API:

```bash
python -m pytest src/tests/test_api.py
```

Ejecutar pruebas UI:

```bash
python -m pytest src/tests/test_login.py src/tests/test_inventory.py src/tests/test_cart.py src/tests/test_buy.py
```

Con uv, anteponer `uv run` a los comandos de Pytest.

## Resultados

La ejecución genera:

- **Reporte HTML:** `reportes/reporte.html`
- **Log:** `reportes/test.log`
- **Capturas de fallos UI:** `capturas/`

El reporte muestra los resultados, la duración y los registros de cada prueba. Ante un fallo UI, se guarda una captura y se adjunta al reporte.

## Integración Continua (CI/CD)

El proyecto usa **GitHub Actions** para ejecutar automáticamente las pruebas ante cada `push` a la rama `main`.

El workflow realiza los siguientes pasos:

- Obtiene el código del repositorio.
- Configura Python.
- Instala las dependencias.
- Ejecuta las pruebas automatizadas.
- Almacena el reporte HTML y los logs como artifacts de la ejecución.

Los resultados pueden consultarse desde la pestaña **Actions** del repositorio en GitHub.
