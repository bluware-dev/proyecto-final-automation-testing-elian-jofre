from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from src.utils.logger import logger


class CheckoutPage:
	BOTON_CONTINUAR = (By.ID, "continue")
	ENCABEZADO_FINAL = (By.CLASS_NAME, "complete-header")
	CAMPO_APELLIDO = (By.ID, "last-name")
	BOTON_FINALIZAR = (By.ID, "finish")
	CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
	CAMPO_NOMBRE = (By.ID, "first-name")

	def __init__(self, driver, wait):
		self.driver = driver
		self.wait = wait

	def completar_datos(self, nombre, apellido, codigo_postal):
		self.wait.until(EC.visibility_of_element_located(self.CAMPO_NOMBRE)).send_keys(
			nombre
		)
		self.driver.find_element(*self.CAMPO_APELLIDO).send_keys(apellido)
		self.driver.find_element(*self.CAMPO_CODIGO_POSTAL).send_keys(codigo_postal)
		self.wait.until(EC.element_to_be_clickable(self.BOTON_CONTINUAR)).click()

	def finalizar_compra(self):
		logger.info("Finalizando compra")
		self.wait.until(EC.element_to_be_clickable(self.BOTON_FINALIZAR)).click()

	def obtener_mensaje_final(self):
		return self.wait.until(
			EC.visibility_of_element_located(self.ENCABEZADO_FINAL)
		).text
