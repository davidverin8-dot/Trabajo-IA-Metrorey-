import csv


def cargar_estaciones():
    #leemos el csv
    with open("datos/estaciones.csv", encoding="utf-8-sig") as archivo:
        lineas = archivo.readlines()
        if not lineas:
            return []

        # lo que usa el csv para separar
        separador = ";"
        lector = csv.DictReader(lineas, delimiter=separador)

        estaciones = []
        for fila in lector:
            nombre = fila.get("nombre")
            id_val = fila.get("id")
            #cambia linea para que python lo pueda entender, lo aclara
            linea_num = int(fila.get("linea"))
            #cambia latitud y longitud para que python lo pueda entender, lo aclara
            lat_raw = str(fila.get("lat"))
            lon_raw = str(fila.get("lon"))
            acc = str(fila.get("ascensor")) == "SI"

            estaciones.append({
                "id": str(id_val),
                "nombre": nombre,
                "lat": float(lat_raw),
                "lon": float(lon_raw),
                "linea": linea_num,
                "acc": acc
            })

        return estaciones

def cargar_tiempos():
    #leemos el csv
    with open("datos/tiempo.csv", encoding="latin-1") as archivo:
        lineas = archivo.readlines()
        if not lineas:
            return []
        #lo que el csv usa para separar
        separador = ";"
        lector = csv.DictReader(lineas, delimiter=separador)
        #convertimos todo en minuscula para que no se raye el python al leer y elimina espacion

        tiempos = []
        for fila in lector:
            linea = str(fila.get("linea"))
            origen = str(fila.get("origen"))
            destino = str(fila.get("destino"))
            #ya que hemos sacado el origen y el destino pillamos el timepo del tramo
            tiempo = str(fila.get("tiempotramo"))

            tiempos.append({
                "linea": linea,
                "origen": origen,
                "destino": destino,
                "tiempo_tramo": float(tiempo)
            })

        return tiempos
