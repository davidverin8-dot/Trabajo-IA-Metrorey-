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
    "mensaje": "Apertura a las 04:45 y cierre a las 23:00",
    "imagen": "metro.jpg",  #imagen que va a aparecer en la pantalla de avisos en la tarjeta esa con el listado
}
MENSAJES = [
    "Retrasos en Linea 1 por trenes detenidos",
    "Parado el servicio de Linea 3 en la estacion Felix U. Gomez",
    "Activa el incentivo de 225 pesos en tu tarjeta MeMuevo",
]
