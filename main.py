import os
import json
import requests
from dotenv import load_dotenv

# Cargar variables desde el archivo .env
load_dotenv()

BASE_URL = "https://www.cradlepointecm.com"
url = f"{BASE_URL}/api/v2/routers/?limit=100"

headers = {
    "X-CP-API-ID": os.getenv("CP_API_ID"),
    "X-CP-API-KEY": os.getenv("CP_API_KEY"),
    "X-ECM-API-ID": os.getenv("ECM_API_ID"),
    "X-ECM-API-KEY": os.getenv("ECM_API_KEY"),
    "Content-Type": "application/json",
    "Accept": "application/json",
}


def listar_cradlepoints():
    try:
        response = requests.get(url, headers=headers)

        # Validar si la petición fue exitosa
        if response.status_code != 200:
            print("Error al consultar la API")
            print("Código de estado:", response.status_code)
            print("Respuesta:", response.text)
            return

        data = response.json()

        # Imprimir JSON completo, opcional
        # print(json.dumps(data, indent=4, ensure_ascii=False))

        routers = data.get("data", [])

        if not routers:
            print("No se encontraron Cradlepoints.")
            return

        print(f"Total de Cradlepoints recibidos: {len(routers)}")
        print("-" * 60)

        for index, router in enumerate(routers, start=1):
            print(f"{index}.")
            print(f"ID: {router.get('id')}")
            print(f"Nombre: {router.get('name')}")
            print(f"MAC: {router.get('mac')}")
            print(f"Serial: {router.get('serial_number')}")
            print(f"Estado: {router.get('state')}")
            print(f"Producto: {router.get('product')}")
            print("-" * 60)

    except requests.exceptions.RequestException as e:
        print("Error de conexión:")
        print(e)

    except json.JSONDecodeError:
        print("La respuesta no es un JSON válido.")
        print(response.text)


if __name__ == "__main__":
    listar_cradlepoints()