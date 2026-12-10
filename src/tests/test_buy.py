from src.config import CLAVE_VALIDA, USUARIO_VALIDO
from src.pages.cart_page import CartPage
from src.pages.checkout_page import CheckoutPage
from src.pages.inventory_page import InventoryPage
from src.pages.login_page import LoginPage
from src.utils.logger import logger


def test_compra_completa(driver, url_base):
	navegador, wait = driver
	logger.info("Iniciando prueba de compra completa")

	navegador.get(url_base)
	LoginPage(navegador, wait).login(USUARIO_VALIDO, CLAVE_VALIDA)

	pagina_inventario = InventoryPage(navegador, wait)
	pagina_inventario.agregar_primer_producto()
	pagina_inventario.abrir_carrito()

	pagina_carrito = CartPage(navegador, wait)
	pagina_carrito.iniciar_checkout()

	pagina_checkout = CheckoutPage(navegador, wait)
	pagina_checkout.completar_datos("Ana", "Tester", "1000")
	pagina_checkout.finalizar_compra()

	assert pagina_checkout.obtener_mensaje_final() == "Thank you for your order!"
