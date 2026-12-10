import requests

from src.config import TIEMPO_PETICION
from src.utils.logger import logger


def test_obtener_post(url_api):
	logger.info("Ejecutando GET de API para el post 1")
	response = requests.get(f"{url_api}/posts/1", timeout=TIEMPO_PETICION)

	assert response.status_code == 200
	data = response.json()
	assert isinstance(data, dict)
	assert data["id"] == 1
	assert "title" in data
	assert "body" in data


def test_crear_post(url_api):
	payload = {
		"title": "Proyecto final",
		"body": "Prueba POST con Requests",
		"userId": 1,
	}
	logger.info("Ejecutando POST de API para crear un post")
	response = requests.post(
		f"{url_api}/posts",
		json=payload,
		timeout=TIEMPO_PETICION,
	)

	assert response.status_code == 201
	data = response.json()
	assert data["title"] == payload["title"]
	assert data["body"] == payload["body"]
	assert data["userId"] == payload["userId"]
	# JSONPlaceholder simula POST
	assert data["id"] == 101


def test_eliminar_post(url_api):
	logger.info("Ejecutando DELETE de API para el post 1")
	response = requests.delete(f"{url_api}/posts/1", timeout=TIEMPO_PETICION)

	# JSONPlaceholder simula DELETE
	assert response.status_code == 200


def test_obtener_post_inexistente(url_api):
	logger.info("Ejecutando GET de API para un post inexistente")
	response = requests.get(f"{url_api}/posts/999999", timeout=TIEMPO_PETICION)

	assert response.status_code == 404
	assert response.json() == {}
