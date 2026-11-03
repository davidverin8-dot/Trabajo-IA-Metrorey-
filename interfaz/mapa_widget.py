import flet as ft
import flet_map as ftm
from flet_map import MapLatitudeLongitude
from pip._internal import configuration

import tema
from datos import cargar_estaciones

"aqui hay que meter una accion que no lleva desde el mapa en la seccion de navegacion a la pantalla del mapa"
def _punto(lat, lon):
    return ftm.MapLatitudeLongitude(lat, lon)


def construir_mapa(ruta_ids=None, alto=None):
    """Devuelve (control, mapa). El control se mete en la pantalla; el mapa sirve para el zoom."""
    estaciones = cargar_estaciones()
    por_id = {e["id"]: e for e in estaciones}

    lineas = []
    for num in sorted({e["linea"] for e in estaciones}):
        coords = [_punto(e["lat"], e["lon"]) for e in estaciones if e["linea"] == num]
        lineas.append(ftm.PolylineMarker(coordinates=coords,
                                         color=tema.COLORES_LINEA[num], stroke_width=4))

    capas = [
        ftm.TileLayer(url_template="https://tile.openstreetmap.org/{z}/{x}/{y}.png",
                      user_agent_package_name="metrorrey.practica"),
        ftm.PolylineLayer(polylines=lineas),
    ]
    if ruta_ids:
        ruta = [por_id[i] for i in ruta_ids]
        capas.append(ftm.PolylineLayer(polylines=[ftm.PolylineMarker(
            coordinates=[_punto(e["lat"], e["lon"]) for e in ruta],
            color=tema.P.azul, stroke_width=8)]))
    capas.append(ftm.MarkerLayer(markers=[
        ftm.Marker(
            content=ft.Container(width=12, height=12, bgcolor="white",
                                 border=ft.Border.all(3, tema.COLORES_LINEA[e["linea"]]),
                                 border_radius=6),
            coordinates=_punto(e["lat"], e["lon"]), width=12, height=12)
        for e in estaciones
    ]))

    lat_c = sum(e["lat"] for e in estaciones) / len(estaciones)
    lon_c = sum(e["lon"] for e in estaciones) / len(estaciones)
    mapa = ftm.Map(layers=capas, initial_center=_punto(lat_c, lon_c), initial_zoom=12)

    contenedor = ft.Container(content=mapa, border_radius=12,
                              clip_behavior=ft.ClipBehavior.HARD_EDGE,
                              expand=alto is None, height=alto)
    return contenedor, mapa
