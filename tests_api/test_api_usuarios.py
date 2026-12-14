import requests

DOMINIO = "jsonplaceholder" + ".typicode.com"
BASE_URL = f"https://{DOMINIO}"

def test_obtener_lista_usuarios_get():
    respuesta = requests.get(f"{BASE_URL}/users")
    assert respuesta.status_code == 200

    datos = respuesta.json()
    assert len(datos) == 10
    assert datos[0]["username"] == "Bret"
    assert "email" in datos[0]

def test_crear_nuevo_post_post():
    nuevo_post = {
        "title": "Prueba QA Automation",
        "body": "Validando creacion de recurso via API con Python",
        "userId": 1
    }
    respuesta = requests.post(f"{BASE_URL}/posts", json=nuevo_post)
    assert respuesta.status_code == 201

    datos = respuesta.json()
    assert datos["title"] == "Prueba QA Automation"
    assert "id" in datos

def test_usuario_inexistente_404():
    respuesta = requests.get(f"{BASE_URL}/users/9999")
    assert respuesta.status_code == 404

def test_eliminar_post_delete():
    respuesta = requests.delete(f"{BASE_URL}/posts/1")
    assert respuesta.status_code == 200
