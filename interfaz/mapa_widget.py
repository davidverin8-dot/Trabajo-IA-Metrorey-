import flet as ft
import flet_map as ftm

def construir_mapa(
    estaciones: list = None,
    zoom: float = 12.0,
    ruta_ids: list = None,
    alto: int = 500
):
    if estaciones is None:
        from datos_csv import cargar_estaciones
        estaciones = cargar_estaciones()

    COLORES_LINEA = {
        1: "yellow",  # Línea 1
        2: "green",   # Línea 2
        3: "orange"   # Línea 3
    }

    lista_stops = []
    puntos_por_linea = {}

    for est in estaciones:
        try:
            if ruta_ids and est.get('id') not in ruta_ids:
                continue

            lat = float(est['lat'])
            lon = float(est['lon'])
            linea = int(est.get('linea', 1))

            coord = ftm.MapLatitudeLongitude(lat, lon)

            if linea not in puntos_por_linea:
                puntos_por_linea[linea] = []
            puntos_por_linea[linea].append(coord)

            lista_stops.append(
                ftm.Marker(
                    width=30,
                    height=30,
                    content=ft.Icon(
                        ft.Icons.LOCATION_ON,
                        color="red",
                        size=24,
                        tooltip=est.get('nombre', '')
                    ),
                    coordinates=coord,
                )
            )
        except (KeyError, ValueError, TypeError):
            continue

    trazados_lineas = []
    for num_linea, puntos in puntos_por_linea.items():
        trazados_lineas.append(
            ftm.PolylineMarker(  # NOMBRE CORREGIDO
                coordinates=puntos,
                stroke_width=5.0,
                color=COLORES_LINEA.get(num_linea, "blue")
            )
        )

    if estaciones and len(estaciones) > 0:
        centro = ftm.MapLatitudeLongitude(float(estaciones[0]['lat']), float(estaciones[0]['lon']))
    else:
        centro = ftm.MapLatitudeLongitude(25.6693, -100.3099)

    controlMapa = ftm.Map(
        expand=True if alto is None else False,
        height=alto,
        initial_zoom=zoom,
        initial_center=centro,
        layers=[
            ftm.TileLayer(
                url_template="https://tile.openstreetmap.org/{z}/{x}/{y}.png",
                user_agent_package_name="flet-map-app"
            ),
            ftm.PolylineLayer(polylines=trazados_lineas),
            ftm.MarkerLayer(markers=lista_stops)
        ],
    )

    pantalla_completa_mapa = ft.Container(
        content=controlMapa,
        expand=True if alto is None else False,
        height=alto
    )

    return controlMapa, pantalla_completa_mapa