import requests

APP_ID = "E913E4AC-27D2-4EC1-970C-4A19A5A103E5"
REST_KEY = "06E5961A-AE11-4024-9767-439A53DD90A8"
BASE = f"https://api.backendless.com/{APP_ID}/{REST_KEY}"
TABLE = "LugaresTuristicos"

def create_lugar(payload):
    url = f"{BASE}/data/{TABLE}"
    r = requests.post(url, json=payload)
    r.raise_for_status()
    return r.json()  # contiene objectId

def list_lugares():
    url = f"{BASE}/data/{TABLE}?pageSize=50"
    return requests.get(url).json()

def find_by_pueblo_id(pueblo_id):
    # where=pueblo_id=101 (URL-encoded por requests)
    url = f"{BASE}/data/{TABLE}"
    params = {"where": f"pueblo_id={pueblo_id}"}
    r = requests.get(url, params=params)
    r.raise_for_status()
    items = r.json()
    return items[0] if items else None

def update_by_objectId(objectId, patch):
    url = f"{BASE}/data/{TABLE}/{objectId}"
    r = requests.put(url, json=patch)
    r.raise_for_status()
    return r.json()

def delete_by_objectId(objectId):
    url = f"{BASE}/data/{TABLE}/{objectId}"
    r = requests.delete(url)
    r.raise_for_status()
    return r.status_code == 200

if __name__ == "__main__":
    # 1) CREATE
    nuevo = create_lugar({
        "pueblo_id": 101,
        "id": 3,
        "nombre": "Cascadas de X",
        "categoria": "Naturaleza",
        "descripcion": "Rutas y miradores",
        "coordenadas": "19.4326,-99.1332"
    })
    print("Creado:", nuevo)
    objectId = nuevo["objectId"]

    # 2) READ (listado)
    print("Listado:", list_lugares())

    # 3) READ (por pueblo_id → obtener objectId)
    existente = find_by_pueblo_id(101)
    print("Por pueblo_id:", existente)

    # 4) UPDATE (por objectId)
    actualizado = update_by_objectId(objectId, {"categoria": "Aventura"})
    print("Actualizado:", actualizado)

    # 5) DELETE (por objectId)
    ok = delete_by_objectId(objectId)
    print("Eliminado:", ok)
