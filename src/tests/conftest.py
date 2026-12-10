from datetime import datetime

import pytest
from pytest_html import extras

from src.config import (
	DIR_CAPTURAS,
	TIEMPO_ESPERA,
	URL_API,
	URL_SAUCE,
)
from src.utils.browser import abrir_navegador
from src.utils.logger import logger


@pytest.fixture
def driver():
	navegador, wait = abrir_navegador(tiempo_espera=TIEMPO_ESPERA)
	yield navegador, wait
	logger.info("Cerrando navegador")
	navegador.quit()


@pytest.fixture
def url_base():
	return URL_SAUCE


@pytest.fixture
def url_api():
	return URL_API


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
	outcome = yield
	report = outcome.get_result()

	# Adjuntar captura al reporte si falla prueba UI
	if report.when == "call" and report.failed:
		valor_driver = item.funcargs.get("driver")
		if valor_driver:
			navegador = valor_driver[0]
			DIR_CAPTURAS.mkdir(parents=True, exist_ok=True)

			nombre_seguro = item.name.replace("/", "-").replace(" ", "_")
			fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
			ruta_captura = DIR_CAPTURAS / f"{nombre_seguro}_{fecha_hora}.png"

			navegador.save_screenshot(str(ruta_captura))
			logger.error("Fallo la prueba: %s", item.name)

			adjuntos = getattr(report, "extras", [])
			adjuntos.append(extras.image(str(ruta_captura)))
			report.extras = adjuntos
