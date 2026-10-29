import networkx as nx
import matplotlib.pyplot as plt

class Estacion:
    
    def __init__(self, nombre, linea, lat, long):
        self.nombre = nombre
        self.linea = linea
        self.lat = lat
        self.long = long
        self.vecinos = {}
        
    
    def addVecino(self, estacion, tiempo):
        
        trans = 1 if self.linea != estacion.linea else 0
            
        frecA = 5 if estacion.linea != 3 else 10
        
        self.vecinos[estacion.nombre] = {"tiempo" : tiempo, "trans" : trans, "frecA": frecA, "frecB" : 10 }
        
estaciones = {}

def addEst(nombre, linea, lat, long):
    estaciones[nombre] = Estacion(nombre, linea, lat, long)
        
    
def vecinos(id1, id2, t):
    est1 = estaciones[id1]
    est2 = estaciones[id2]
    
    est1.addVecino(est2, t)
    est2.addVecino(est1, t)

Grafo = nx.Graph()
                
def mostrarG(Grafo, titulo="Mapa del Metro"):
    
 for estacion in estaciones.values():
     Grafo.add_node(estacion.nombre)
     for vecino in estacion.vecinos:
        Grafo.add_edge(estacion.nombre, vecino)
        
 pos = {}
 for nombre, estacion in estaciones.items():
    pos[nombre] = (estacion.long, estacion.lat)
 
 colores = []
 
 for estacion in Grafo.nodes:
    linea = estaciones[estacion].linea
    if linea == 1:
        colores.append("yellow")
    elif linea == 2:
        colores.append("green")
    else:
        colores.append("red")
    
 plt.figure(figsize=(18, 11)) 
        
 nx.draw(Grafo, pos, with_labels=True, node_color=colores, edge_color='blue', node_size=400, font_size=8)
        
 plt.title(titulo)
 plt.show()
        
    
if __name__ == "__main__":
    
#L1
    addEst("Talleres", 1, 25.759355, -100.368393)
    addEst("San Bernabe", 1, 25.748719, -100.361675)
    addEst("Unidad Modelo", 1, 25.742040, -100.355094)
    addEst("Aztlan", 1, 25.732297, -100.347268)
    addEst("Penitenciaria", 1, 25.723533, -100.342516)
    addEst("Alfonso Reyes", 1, 25.715498, -100.342514)
    addEst("Mitras", 1, 25.706174, -100.342464)
    addEst("Simon Bolivar", 1, 25.698897, -100.343187)
    addEst("Hospital", 1, 25.692020, -100.344120)
    addEst("Edison", 1, 25.687125, -100.333678)
    addEst("Central", 1, 25.687160, -100.325496)
    addEst("Cuauhtemoc_L1", 1, 25.686281, -100.316900)
    addEst("Del Golfo", 1, 25.685200, -100.306509)
    addEst("Felix U. Gomez_L1", 1, 25.684216, -100.296864)
    addEst("Parque Fundidora", 1, 25.674455, -100.290038)
    addEst("Y Griega", 1, 25.683656, -100.279445)
    addEst("Eloy Cavazos", 1, 25.680205, -100.264249)
    addEst("Lerdo de Tejada", 1, 25.679915, -100.252222)
    addEst("Exposicion", 1, 25.679582, -100.245440)

    vecinos("Talleres", "San Bernabe", 4)
    vecinos("San Bernabe", "Unidad Modelo", 4)
    vecinos("Unidad Modelo", "Aztlan", 4)
    vecinos("Aztlan", "Penitenciaria", 4)
    vecinos("Penitenciaria", "Alfonso Reyes", 4)
    vecinos("Alfonso Reyes", "Mitras", 4)
    vecinos("Mitras", "Simon Bolivar", 4)
    vecinos("Simon Bolivar", "Hospital", 4)
    vecinos("Hospital", "Edison", 4)
    vecinos("Edison", "Central", 4)
    vecinos("Central", "Cuauhtemoc_L1", 4)
    vecinos("Cuauhtemoc_L1", "Del Golfo", 4)
    vecinos("Del Golfo", "Felix U. Gomez_L1", 4)
    vecinos("Felix U. Gomez_L1", "Parque Fundidora", 4)
    vecinos("Parque Fundidora", "Y Griega", 4)
    vecinos("Y Griega", "Eloy Cavazos", 4)
    vecinos("Eloy Cavazos", "Lerdo de Tejada", 4)
    vecinos("Lerdo de Tejada", "Exposicion", 4)

    #L2
    addEst("Sendero", 2, 25.768645, -100.292879)
    addEst("Santiago Tapia", 2, 25.759539, -100.295639)
    addEst("San Nicolas", 2, 25.753194, -100.297977)
    addEst("Anahuac", 2, 25.740008, -100.302608)
    addEst("Universidad", 2, 25.725119, -100.308084)
    addEst("Ninos Heroes", 2, 25.716642, -100.311093)
    addEst("Regina", 2, 25.707946, -100.314066)
    addEst("General Anaya", 2, 25.696498, -100.316882)
    addEst("Cuauhtemoc_L2", 2, 25.686281, -100.316900)
    addEst("Alameda", 2, 25.677052, -100.318315)
    addEst("Fundadores", 2, 25.672275, -100.318797)
    addEst("Padre Mier", 2, 25.668639, -100.315459)
    addEst("General I. Zaragoza_L2", 2, 25.667652, -100.309730)

    vecinos("Sendero", "Santiago Tapia", 4)
    vecinos("Santiago Tapia", "San Nicolas", 4)
    vecinos("San Nicolas", "Anahuac", 4)
    vecinos("Anahuac", "Universidad", 4)
    vecinos("Universidad", "Ninos Heroes", 4)
    vecinos("Ninos Heroes", "Regina", 4)
    vecinos("Regina", "General Anaya", 4)
    vecinos("General Anaya", "Cuauhtemoc_L2", 4)
    vecinos("Cuauhtemoc_L2", "Alameda", 4)
    vecinos("Alameda", "Fundadores", 4)
    vecinos("Fundadores", "Padre Mier", 4)
    vecinos("Padre Mier", "General I. Zaragoza_L2", 4)

    #L3
    addEst("General I. Zaragoza_L3", 3, 25.667652, -100.309730)
    addEst("Santa Lucia", 3, 25.670591, -100.298764)
    addEst("Colonia Obrera", 3, 25.677896, -100.297725)
    addEst("Felix U. Gomez_L3", 3, 25.684216, -100.296864)
    addEst("Metalurgicos", 3, 25.689994, -100.296118)
    addEst("Colonia Moderna", 3, 25.700281, -100.292861)
    addEst("Ruiz Cortines", 3, 25.703217, -100.288793)
    addEst("Los Angeles", 3, 25.707192, -100.283171)
    addEst("Hospital Metropolitano", 3, 25.713962, -100.273345)

    vecinos("General I. Zaragoza_L3", "Santa Lucia", 4)
    vecinos("Santa Lucia", "Colonia Obrera", 4)
    vecinos("Colonia Obrera", "Felix U. Gomez_L3", 4)
    vecinos("Felix U. Gomez_L3", "Metalurgicos", 4)
    vecinos("Metalurgicos", "Colonia Moderna", 4)
    vecinos("Colonia Moderna", "Ruiz Cortines", 4)
    vecinos("Ruiz Cortines", "Los Angeles", 4)
    vecinos("Los Angeles", "Hospital Metropolitano", 4)

    #Trans
    vecinos("Cuauhtemoc_L1", "Cuauhtemoc_L2", 3)
    vecinos("Felix U. Gomez_L1", "Felix U. Gomez_L3", 2)
    vecinos("General I. Zaragoza_L2", "General I. Zaragoza_L3", 0)
    
    mostrarG(Grafo, titulo="Mapa del Metro")
        

