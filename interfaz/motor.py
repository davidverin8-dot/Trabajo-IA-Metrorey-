# ESTO HAY QUE CAMBIARLO POR NUESTRO ALGORITMO
from datos_csv import cargar_estaciones
from datos_csv import cargar_tiempos
import heapq
import math

def cargar_red_desde_csv():
    estaciones.clear()
    for est in cargar_estaciones():
        addEst(est["id"], est["linea"], est["lat"], est["lon"], est["acc"])
    for tramo in cargar_tiempos():
        if tramo["origen"] in estaciones and tramo["destino"] in estaciones:
            estaciones[tramo["origen"]].addVecino(estaciones[tramo["destino"]], tramo["tiempo_tramo"])

class Estacion:
    
    def __init__(self, nombre, linea, lat, long, acc):
        self.nombre = nombre
        self.linea = linea
        self.lat = lat
        self.long = long
        self.acc = acc
        self.vecinos = {}
        
    
    def addVecino(self, estacion, tiempo):
        
        trans = 1 if self.linea != estacion.linea else 0
            
        frecA = 5 if estacion.linea != 3 else 12
        
        self.vecinos[estacion.nombre] = {"tiempo" : tiempo, "trans" : trans, "frecA": frecA, "frecB" : 12 }
        
estaciones = {}

def addEst(nombre, linea, lat, long, acc):
    estaciones[nombre] = Estacion(nombre, linea, lat, long, acc)

def calcular_heuristica(estacion, destino):
     
     estacion_actual = estaciones[estacion]
     estacion_destino = estaciones[destino]
     VMedia = 30  #KM/H (18,64 millas por hora)https://metromonterrey.com/
     R = 6371  # Radio de la Tierra 

    #Aplico la fórmula de Haversine para calcular distancia recta entre 2 estaciones(estan en cordenadas)
     dist_x = math.radians(estacion_actual.long - estacion_destino.long)
     dist_y = math.radians(estacion_actual.lat - estacion_destino.lat)

     distancia_recto = 2*R*math.asin(math.sqrt(math.sin(dist_y/2)**2+math.cos(math.radians(estacion_actual.lat))*math.cos(math.radians(estacion_destino.lat))*math.sin(dist_x/2)**2))

     tiempo_estimado = distancia_recto / (VMedia / 60)  # km/min

     return tiempo_estimado


def minutos(hhmm):
    return (hhmm // 100) * 60 + hhmm % 100

def hhmm(minutos):
    minutos = int(minutos) % 1440
    return (minutos // 60) * 100 + minutos % 60

def horaPunta(minutos):
    m = minutos % 1440
    return 360 <= m <= 570 or 1020 <= m <= 1260

def espera(llegada, frec):
    if(llegada % frec == 0):
        return 0
    else:
        return frec - (llegada % frec)


#funcion g(n),aqui sierra haremos los cambios extra de tiempo
#Ya hecho, la hora se recibe en minutos.
def tiempo(estacion, destino, hora_actual):

    datos_vecino = estaciones[estacion].vecinos[destino]
    tiempo = datos_vecino["tiempo"]

    if datos_vecino["trans"] == 1:
        llegada_anden = hora_actual + tiempo
        if horaPunta(llegada_anden):
            frecuencia = datos_vecino["frecA"]
        else:
            frecuencia = datos_vecino["frecB"]
        tiempo += espera(llegada_anden, frecuencia)

    return tiempo


PENAL_TRANS = 1067
PENAL_ACC = 1067
 
# coste que usa A* = tiempo real + penalizaciones
def coste(estacion, destino, hora_actual, acc, evitar_trans):

    coste = tiempo(estacion, destino, hora_actual)

    if evitar_trans and estaciones[estacion].vecinos[destino]["trans"] == 1:
        coste += PENAL_TRANS

    if acc and estaciones[estacion].vecinos[destino]["trans"] == 1 and not estaciones[destino].acc:
        coste += PENAL_ACC

    return coste

def transbordos(ruta):
    total = 0
    for i in range(len(ruta) - 1):
        a = ruta[i]
        b = ruta[i + 1]
        total += estaciones[a].vecinos[b]["trans"]
    return total


def a_estrella(inicio, destino, hora_salida, acc, evitar_trans):

    if inicio not in estaciones or destino not in estaciones:
        return None, float("inf"), None

    minP = minutos(hora_salida)

    frecA = 5 if estaciones[inicio].linea != 3 else 12

    if(minP < 300 and minP > 30):
     salida = 300
    elif(horaPunta(minP)):
     salida = minP + espera(minP, frecA)
    else:
     salida = minP + espera(minP, 12)

    esperaIV = salida - minP

    pendientes = []
    heapq.heappush(pendientes, (calcular_heuristica(inicio, destino), inicio))

    tiempo_g = {inicio: 0}
    hora_g = {inicio: salida}
    tiempo_f = {inicio: calcular_heuristica(inicio, destino)}
    anterior = {inicio: None}
    estaciones_visitadas = set()
    ruta = []

    while pendientes:
        tiempo_actual, estacion_actual = heapq.heappop(pendientes)

        if estacion_actual == destino:
            llegada = hora_g[destino]
            ruta.append(estacion_actual)
            while anterior[estacion_actual] is not None:
                estacion_actual = anterior[estacion_actual]
                ruta.append(estacion_actual)

            ruta.reverse() 
            return ruta, (llegada - salida) + esperaIV, hhmm(llegada), salida
        else:
            if estacion_actual not in estaciones_visitadas:
                estaciones_visitadas.add(estacion_actual)

                for vecino in estaciones[estacion_actual].vecinos.items():
                    if vecino[0] not in estaciones_visitadas:
                        hora_actual = hora_g[estacion_actual]
                        tiempo_real = tiempo(estacion_actual, vecino[0], hora_actual)
                        tiempo_vecino = coste(estacion_actual, vecino[0], hora_actual, acc, evitar_trans)
                        nuevo_tiempo_g= tiempo_g[estacion_actual] + tiempo_vecino

                        if vecino[0] not in tiempo_g or nuevo_tiempo_g < tiempo_g[vecino[0]]:
                            tiempo_g[vecino[0]] = nuevo_tiempo_g
                            hora_g[vecino[0]] = hora_actual + tiempo_real
                            anterior[vecino[0]] = estacion_actual
                            tiempo_f[vecino[0]] = nuevo_tiempo_g + calcular_heuristica(vecino[0], destino)
                            heapq.heappush(pendientes, (tiempo_f[vecino[0]], vecino[0])) #f(n) = g(n) + h(n)

    return None, -1, None, None
          
def buscar_ruta(origen, destino, acc, evitar_trans, hora_salida):
    
    cargar_red_desde_csv()

    camino, coste_total, llegada, salida = a_estrella(origen, destino, hora_salida, acc, evitar_trans)

    return {
        "camino": camino,
        "coste_total": hhmm(coste_total),
        "hora_llegada": llegada,
        "n_transbordos": transbordos(camino),
        "salida": hhmm(salida)
    }
