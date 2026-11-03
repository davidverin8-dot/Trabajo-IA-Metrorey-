from datos_csv import cargar_estaciones

# Estaciones favoritas que salen en Inicio (ids).
FAVORITOS_INICIALES = []

# Hay que cambiar esto por datos reales
ESTADO_LINEAS = {
    1: "Funcionando con normalidad",
    2: "Retrasos de hasta 5 minutos",
    3: "Funcionando con normalidad",
}
NOTICIA = {
    "titulo": "Cambios de horario por las fiestas de fin de año",
    "imagen": "noticia.jpg",   # opcional: ponla en la carpeta assets
}
MENSAJES = [
    "Servicio reducido en la Línea 2 durante la tarde.",
    "Ascensor de una estación fuera de servicio.",
    "Obras de mantenimiento en la Línea 3 el fin de semana.",
]
