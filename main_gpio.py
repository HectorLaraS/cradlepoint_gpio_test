import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://www.cradlepointecm.com"

headers = {
    "X-CP-API-ID": os.getenv("CP_API_ID"),
    "X-CP-API-KEY": os.getenv("CP_API_KEY"),
    "X-ECM-API-ID": os.getenv("ECM_API_ID"),
    "X-ECM-API-KEY": os.getenv("ECM_API_KEY"),
    "Content-Type": "application/json",
    "Accept": "application/json",
}


def buscar_gpio_en_json(data):
    """
    Busca campos relacionados con GPIO dentro de un JSON.
    """
    resultados = []

    def buscar(obj, ruta=""):
        if isinstance(obj, dict):
            for key, value in obj.items():
                nueva_ruta = f"{ruta}.{key}" if ruta else key

                if any(palabra in key.lower() for palabra in ["gpio", "io", "input", "output"]):
                    resultados.append({
                        "ruta": nueva_ruta,
                        "valor": value
                    })

                buscar(value, nueva_ruta)

        elif isinstance(obj, list):
            for index, item in enumerate(obj):
                buscar(item, f"{ruta}[{index}]")

    buscar(data)
    return resultados


def obtener_routers():
    url = f"{BASE_URL}/api/v2/routers/?limit=100"

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Error al obtener routers")
        print("Código:", response.status_code)
        print("Respuesta:", response.text)
        return []

    data = response.json()
    return data.get("data", [])


def obtener_detalle_router(router_id):
    url = f"{BASE_URL}/api/v2/routers/{router_id}/"

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Error al obtener detalle del router {router_id}")
        print("Código:", response.status_code)
        print("Respuesta:", response.text)
        return None

    return response.json()


def main():
    routers = obtener_routers()

    print(f"Routers encontrados: {len(routers)}")
    print("=" * 80)

    for index, router in enumerate(routers, start=1):
        router_id = router.get("id")
        nombre = router.get("name")
        serial = router.get("serial_number")
        estado = router.get("state")

        print(f"{index}. Router: {nombre}")
        print(f"ID: {router_id}")
        print(f"Serial: {serial}")
        print(f"Estado: {estado}")

        detalle = obtener_detalle_router(router_id)

        if detalle:
            campos_gpio = buscar_gpio_en_json(detalle)

            if campos_gpio:
                print("Campos relacionados con GPIO encontrados:")

                for campo in campos_gpio:
                    print(f"  {campo['ruta']}: {campo['valor']}")
            else:
                print("No se encontraron campos GPIO en este router.")

        print("-" * 80)


if __name__ == "__main__":
    main()