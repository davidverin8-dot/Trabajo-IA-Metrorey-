from datos import cargar_estaciones
from motor import buscar_ruta
from datos_csv import cargar_tiempos


def calcular(estado):
    #lo que pasa si el usuario no introduce origen y/o destino
    estado.ruta = None
    if not estado.origen or not estado.destino:
        return "Elige origen y destino"
    if estado.origen == estado.destino:
        return "Origen y destino son la misma estación"
    #si esta eso bien introducido vamos a llamr la funcion donde implementamos el algoritmo A*
    try:
        tiempo = buscar_ruta(estado.origen, estado.destino, dict(estado.preferencias))
    #lo tenemos guardado en una variable y ahora miramos que no nos haya devuelto un error, y si tenemos error devolvemos un mensaje
    except Exception as ex:
        return f"Error al calcular la ruta {ex}"
    if not tiempo["camino"]:
        return "No hay camino entre esas estaciones"
    #si no hay errores y el algoritmo funciona devuelves el tiempo
    estado.ruta = tiempo
    #antes guardamos el valor del tiempo dentro del objeto y ahora lo devolvemos
    return estado.ruta


def direcciones(estacion_id):
    todas = cargar_estaciones()
    est = next(e for e in todas if e["id"] == estacion_id)
    de_la_linea = [e for e in todas if e["linea"] == est["linea"]]
    extremos = [de_la_linea[0], de_la_linea[-1]]
    return [t for t in extremos if t["id"] != estacion_id]


def tiempoProxTren(origen_id, destino_id, terminal_id):
    todosTiempos = cargar_tiempos()
    esteViaje = None
    for tiempo in todosTiempos:
        if tiempo["origen"] == origen_id and tiempo["destino"] == destino_id:
            esteViaje = todosTiempos["tiempo_viaje"]
            break;

    espera = tiempoProxTren(origen_id, terminal_id)
    return esteViaje + espera
