from src.config import CLAVE_VALIDA, USUARIO_VALIDO
from src.pages.cart_page import CartPage
from src.pages.inventory_page import InventoryPage
from src.pages.login_page import LoginPage
from src.utils.logger import logger


def entrar_al_inventario(navegador, wait, url_base):
	navegador.get(url_base)
	LoginPage(navegador, wait).login(USUARIO_VALIDO, CLAVE_VALIDA)


def test_agregar_producto_al_carrito(driver, url_base):
	navegador, wait = driver
	logger.info("Iniciando prueba de agregado al carrito")
	entrar_al_inventario(navegador, wait, url_base)

	pagina_inventario = InventoryPage(navegador, wait)
	nombre_producto = pagina_inventario.agregar_primer_producto()

	assert pagina_inventario.obtener_contador_carrito() == "1"

	pagina_inventario.abrir_carrito()
	pagina_carrito = CartPage(navegador, wait)
	assert nombre_producto in pagina_carrito.obtener_nombres_productos()


def test_quitar_producto_del_carrito(driver, url_base):
	navegador, wait = driver
	logger.info("Iniciando prueba de eliminacion del carrito")
	entrar_al_inventario(navegador, wait, url_base)

	pagina_inventario = InventoryPage(navegador, wait)
	pagina_inventario.agregar_primer_producto()
	pagina_inventario.abrir_carrito()

	pagina_carrito = CartPage(navegador, wait)
	pagina_carrito.quitar_primer_producto()

	# Esperar desaparicion del producto
	wait.until(lambda _: pagina_carrito.carrito_esta_vacio())
