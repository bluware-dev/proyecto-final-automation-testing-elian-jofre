from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
	NOMBRES_ITEMS = (By.CLASS_NAME, "inventory_item_name")
	BOTON_CHECKOUT = (By.ID, "checkout")
	ITEMS_CARRITO = (By.CLASS_NAME, "cart_item")
	BOTON_QUITAR = (By.CSS_SELECTOR, "button[data-test^='remove']")

	def __init__(self, driver, wait):
		self.driver = driver
		self.wait = wait

	def obtener_nombres_productos(self):
		nombres = self.wait.until(
			EC.presence_of_all_elements_located(self.NOMBRES_ITEMS)
		)
		return [nombre.text for nombre in nombres]

	def quitar_primer_producto(self):
		self.wait.until(EC.element_to_be_clickable(self.BOTON_QUITAR)).click()

	def carrito_esta_vacio(self):
		elementos = self.driver.find_elements(*self.ITEMS_CARRITO)
		return len(elementos) == 0

	def iniciar_checkout(self):
		self.wait.until(EC.element_to_be_clickable(self.BOTON_CHECKOUT)).click()
