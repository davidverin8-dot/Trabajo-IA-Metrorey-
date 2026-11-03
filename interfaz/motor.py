# ESTO HAY QUE CAMBIARLO POR NUESTRO ALGORITMO
from datos_csv import cargar_estaciones


def buscar_ruta(origen, destino, preferencias=None):
    ids = [e["id"] for e in cargar_estaciones()]
    i, j = ids.index(origen), ids.index(destino)
    camino = ids[i:j + 1] if i <= j else ids[j:i + 1][::-1]
    return {
        "camino": camino,
        "coste_total": 18.5,
        "n_transbordos": 1,
        "detalle_tramos": [],
    }
