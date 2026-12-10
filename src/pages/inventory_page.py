from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
	CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
	ITEMS_INVENTARIO = (By.CLASS_NAME, "inventory_item")
	ENLACE_CARRITO = (By.CLASS_NAME, "shopping_cart_link")
	TITULO = (By.CSS_SELECTOR, "[data-test='title']")

	def __init__(self, driver, wait):
		self.driver = driver
		self.wait = wait

	def obtener_titulo(self):
		return self.wait.until(EC.visibility_of_element_located(self.TITULO)).text

	def obtener_productos(self):
		return self.wait.until(
			EC.presence_of_all_elements_located(self.ITEMS_INVENTARIO)
		)

	def agregar_primer_producto(self):
		primer_producto = self.obtener_productos()[0]
		nombre = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text
		primer_producto.find_element(By.TAG_NAME, "button").click()
		return nombre

	def obtener_contador_carrito(self):
		return self.wait.until(
			EC.visibility_of_element_located(self.CONTADOR_CARRITO)
		).text

	def abrir_carrito(self):
		self.wait.until(EC.element_to_be_clickable(self.ENLACE_CARRITO)).click()
