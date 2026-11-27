import csv


def cargar_estaciones():
    #leemos el csv
    with open("datos/estaciones.csv", encoding="utf-8-sig") as archivo:
        lineas = archivo.readlines()
        if not lineas:
            return []

        # lo que usa el csv para separar
        separador = ";" if ";" in lineas[0] else ","
        lector = csv.DictReader(lineas, delimiter=separador)

        # convierte tood en minusculas para que no se raye el python al leer y elimina espacios
        if lector.fieldnames:
            lector.fieldnames = [col.strip().lower() for col in lector.fieldnames]

        estaciones = []
        for fila in lector:
            nombre = fila.get("nombre", "").strip()
            if not nombre:
                continue

            id_val = fila.get("id")


            #cambia linea para que python lo pueda entender, lo aclara
            linea_raw = str(fila.get("linea")).upper().replace("L", "").replace("LINEA", "").strip()
            linea_num = int(linea_raw) if linea_raw.isdigit() else 1

            #cambia latitud y longitud para que python lo pueda entender, lo aclara
            lat_raw = str(fila.get("lat")).replace(",", ".").strip()
            lon_raw = str(fila.get("lon")).replace(",", ".").strip()

            acc = str(fila.get("ascensor")) == "SI"

            estaciones.append({
                "id": str(id_val).strip().lower().replace(" ", "_"),
                "nombre": nombre,
                "lat": float(lat_raw) if lat_raw else 0.0,
                "lon": float(lon_raw) if lon_raw else 0.0,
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
        separador = ";" if ";" in lineas[0] else ","
        lector = csv.DictReader(lineas, delimiter=separador)
        #convertimos todo en minuscula para que no se raye el python al leer y elimina espacion
        if lector.fieldnames:
            lector.fieldnames = [col.strip().lower() for col in lector.fieldnames]

        tiempos = []
        for fila in lector:
            linea = str(fila.get("linea")).strip().lower().replace(" ", "_")
            origen = str(fila.get("origen")).strip().lower().replace(" ", "_")
            destino = str(fila.get("destino")).strip().lower().replace(" ", "_")
            #ya que hemos sacado el origen y el destino pillamos el timepo del tramo
            tiempo = str(fila.get("tiempotramo")).replace(",", ".").strip()

            if not origen or not destino:
                continue

            tiempos.append({
                "linea": linea,
                "origen": origen,
                "destino": destino,
                "tiempo_tramo": float(tiempo)
            })

        return tiempos
