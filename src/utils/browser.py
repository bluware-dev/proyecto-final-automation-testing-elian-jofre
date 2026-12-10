from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait


def abrir_navegador(tiempo_espera=10):
	options = Options()
	options.add_argument("--start-maximized")
	options.add_argument("--class=selenium")

	driver = webdriver.Chrome(options=options)
	wait = WebDriverWait(driver, tiempo_espera)
	return driver, wait
