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

            id_val = fila.get("id") or fila.get("id_estacion") or nombre


            #cambia linea para que python lo pueda entender, lo aclara
            linea_raw = str(fila.get("linea") or "1").upper().replace("L", "").replace("LINEA", "").strip()
            linea_num = int(linea_raw) if linea_raw.isdigit() else 1

            #cambia latitud y longitud para que python lo pueda entender, lo aclara
            lat_raw = str(fila.get("lat") or fila.get("latitud") or "0").replace(",", ".").strip()
            lon_raw = str(fila.get("lon") or fila.get("longitud") or "0").replace(",", ".").strip()

            estaciones.append({
                "id": str(id_val).strip().lower().replace(" ", "_"),
                "nombre": nombre,
                "lat": float(lat_raw) if lat_raw else 0.0,
                "lon": float(lon_raw) if lon_raw else 0.0,
                "linea": linea_num
            })

        return estaciones

def cargar_tiempos():
    #leemos el csv
    with open("datos/tiempos.csv", encoding="utf-8-sig") as archivo:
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
            origen = str(fila.get("origen") or fila.get("origen_id") or "").strip().lower().replace(" ", "_")
            destino = str(fila.get("destino") or fila.get("destino_id") or "").strip().lower().replace(" ", "_")
            #ya que hemos sacado el origen y el destino pillamos el timepo del tramo
            tiempo_raw = str(fila.get("tiempotramo") or "0").replace(",", ".").strip()

            if not origen or not destino:
                continue

            tiempos.append({
                "origen": origen,
                "destino": destino,
                "tiempo_tramo": float(tiempo_raw) if tiempo_raw != "null" else 0.0
            })

        return tiempos
