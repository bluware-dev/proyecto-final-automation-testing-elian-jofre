from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from src.utils.logger import logger


class LoginPage:
	BOTON_LOGIN = (By.ID, "login-button")
	CAMPO_CLAVE = (By.ID, "password")
	MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")
	CAMPO_USUARIO = (By.ID, "user-name")

	def __init__(self, driver, wait):
		self.driver = driver
		self.wait = wait

	def login(self, usuario, clave):
		logger.info("Ingresando credenciales de login")
		self.wait.until(EC.visibility_of_element_located(self.CAMPO_USUARIO)).send_keys(
			usuario
		)
		self.driver.find_element(*self.CAMPO_CLAVE).send_keys(clave)
		self.wait.until(EC.element_to_be_clickable(self.BOTON_LOGIN)).click()

	def obtener_mensaje_error(self):
		return self.wait.until(
			EC.visibility_of_element_located(self.MENSAJE_ERROR)
		).text
