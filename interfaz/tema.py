"""Colores"""
"""cambai si hace falta"""

class Paleta:
    def __init__(self, **kw):
        self.__dict__.update(kw)


CLARO = Paleta(
    nombre="claro",
    fondo="#E6ECF1", card="#FFFFFF", barra="#D9D9D9", borde="#C9D3DC",
    texto="#1F2937", gris="#6B7280", azul="#1F3A68", boton="#1F3A68",
    campo="#FFFFFF", indicador="#BFC9D4",
)
OSCURO = Paleta(
    nombre="oscuro",
    fondo="#1C1C1E", card="#2C2C2E", barra="#2A2A2A", borde="#3A3A3C",
    texto="#F2F2F2", gris="#9CA3AF", azul="#1F3A68", boton="#1F3A68",
    campo="#3A3A3C", indicador="#444447",
)

P = CLARO #para ir de claro a oscuro, es basicamente el switch

COLORES_LINEA = {1: "#F2C500", 2: "#2E9E44", 3: "#D62828"}


def colorUsado(oscuro):
    global P
    P = OSCURO if oscuro else CLARO
