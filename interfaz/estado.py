from datos import FAVORITOS_INICIALES
from datetime import datetime

hora = datetime.now();
hora = hora.hour * 100 + hora.minute

class Estado:
    """Lo que comparten todas las pantallas."""
    """pienso que para lo del usuario tenemos que meter algo para que ellos mismo puedan introducir su correo"""
    def __init__(self):
        self.nombre = "Nombre Apellido"
        self.email = "correo@ejemplo.com"
        self.origen = None             # id de estación
        self.destino = None            # id de estación
        self.ruta = None               # lo que devuelve buscar_ruta
        self.favoritos = list(FAVORITOS_INICIALES)
        self.oscuro = False
        self.pestana = 0
        # preferencias se envían a buscar_ruta. Habría que hablar con david y sierra para ver como lo nombran
        self.evitar_transbordos = False 
        self.accesible = False
        self.hora_salida = hora
        self.aplicar_tema = None       # lo rellena app.py
