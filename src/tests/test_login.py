import json

import pytest

from src.config import DIR_DATOS
from src.pages.login_page import LoginPage
from src.utils.logger import logger

with open(DIR_DATOS / "login.json", "r", encoding="utf-8") as archivo:
	CASOS_LOGIN = json.load(archivo)


@pytest.mark.parametrize(
	"caso",
	CASOS_LOGIN,
	ids=[caso["caso"] for caso in CASOS_LOGIN],
)
def test_login(driver, url_base, caso):
	navegador, wait = driver
	logger.info("Iniciando prueba login: %s", caso["caso"])

	navegador.get(url_base)
	pagina_login = LoginPage(navegador, wait)
	pagina_login.login(caso["usuario"], caso["clave"])

	if caso["exito_esperado"]:
		assert "/inventory.html" in navegador.current_url
	else:
		assert pagina_login.obtener_mensaje_error() == caso["mensaje_esperado"]
