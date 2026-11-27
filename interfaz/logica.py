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
        tiempo = buscar_ruta(estado.origen, estado.destino, estado.accesible, estado.evitar_transbordos, estado.hora_salida)
    #lo tenemos guardado en una variable y ahora miramos que no nos haya devuelto un error, y si tenemos error devolvemos un mensaje
    except Exception as ex:
        return f"Error al calcular la ruta {ex}"
    if not tiempo["camino"]:
        return "No hay camino entre esas estaciones"
    #si no hay errores y el algoritmo funciona devuelves el tiempo
    estado.ruta = tiempo
    #antes guardamos el valor del tiempo dentro del objeto y ahora lo devolvemos None porque el calculo ha funcionado
    return None


def direcciones(estacion_id):
    todas = cargar_estaciones()
    est = next(e for e in todas if e["id"] == estacion_id)
    de_la_linea = [e for e in todas if e["linea"] == est["linea"]]
    extremos = [de_la_linea[0], de_la_linea[-1]]
    return [t for t in extremos if t["id"] != estacion_id]


def tiempoProxTren(estacion_id, terminal_id):
    todosTiempos = cargar_tiempos()
    #datos csv impresos
    print(f"Buscando tiempo entre {estacion_id} y {terminal_id} en {len(todosTiempos)} registros.")
    for tiempo in todosTiempos:
       #conversion a minusucula para que el programa lo lea bien
        if str(tiempo.get("origen", "")).strip().lower() == str(estacion_id).strip().lower() and str(tiempo.get("destino", "")).strip().lower() == str(terminal_id).strip().lower():
            return float(tiempo.get("tiempo_viaje", 5))
    return 4  #devuelve el 4 porque es lo que siempre pone en el csv