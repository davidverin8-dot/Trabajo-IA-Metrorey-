from datos import cargar_estaciones
from motor import buscar_ruta


def calcular(estado):
    """Calcula la ruta con lo que haya en el estado."""
    estado.ruta = None
    if not estado.origen or not estado.destino:
        return "Elige origen y destino"
    if estado.origen == estado.destino:
        return "Origen y destino son la misma estación"
    try:
        r = buscar_ruta(estado.origen, estado.destino, dict(estado.preferencias))
    except Exception as ex:
        return f"Error al calcular la ruta: {ex}"
    if not r["camino"]:
        return "No hay camino entre esas estaciones"
    estado.ruta = r
    return None


def direcciones(estacion_id):
    todas = cargar_estaciones()
    est = next(e for e in todas if e["id"] == estacion_id)
    de_la_linea = [e for e in todas if e["linea"] == est["linea"]]
    extremos = [de_la_linea[0], de_la_linea[-1]]
    return [t for t in extremos if t["id"] != estacion_id]


def proximo_tren_min(estacion_id, terminal_id):
    """INVENTADO: minutos hasta el próximo tren. Sustituir por horarios o frecuencias reales."""
    return (sum(map(ord, estacion_id + terminal_id)) % 9) + 2
