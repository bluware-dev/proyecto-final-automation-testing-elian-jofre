from src.config import CLAVE_VALIDA, USUARIO_VALIDO
from src.pages.inventory_page import InventoryPage
from src.pages.login_page import LoginPage
from src.utils.logger import logger


def test_inventario_muestra_productos(driver, url_base):
	navegador, wait = driver
	logger.info("Iniciando prueba de visualizacion de inventario")

	navegador.get(url_base)
	pagina_login = LoginPage(navegador, wait)
	pagina_login.login(USUARIO_VALIDO, CLAVE_VALIDA)

	pagina_inventario = InventoryPage(navegador, wait)

	assert pagina_inventario.obtener_titulo() == "Products"
	assert len(pagina_inventario.obtener_productos()) > 0
