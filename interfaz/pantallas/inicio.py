import flet as ft
import tema
from componentes import pantalla, tarjeta, punto_linea, titulo, subtitulo
from datos_csv import cargar_estaciones
from logica import direcciones, tiempoProxTren
from datos import TRANSMETRO_LINEA


def crear(page, estado, ir_a):
    estaciones = cargar_estaciones()
    #Creamos un diccionario y para cada estación guardamos los datos con su propio id   
    por_id = {}
    for e in estaciones:
        por_id[e["id"]] = e

    def mostrar_estacion(id_estacion):
        est = por_id[id_estacion]
        filas = [ft.Row([punto_linea(est["linea"]),
                         ft.Text(est["nombre"], weight=ft.FontWeight.BOLD)])]
        for t in direcciones(id_estacion):
            filas.append(ft.Text(
                f"Dirección: {t['nombre']}", weight=ft.FontWeight.BOLD, size=13,
                style=ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE)))
            filas.append(ft.Text(
                f"Próximo tren: {tiempoProxTren(id_estacion, t['id'])} minutos", size=13))
        page.show_dialog(ft.AlertDialog(
            content=ft.Column(filas, tight=True, spacing=6),
            actions=[ft.TextButton("Cerrar", on_click=lambda ev: page.pop_dialog())],
            bgcolor=tema.P.card))

    buscador = ft.Dropdown(
        hint_text="Buscar estación", border_radius=8, filled=True,
        bgcolor=tema.P.campo,
        options=[ft.dropdown.Option(key=e["id"], text=e["nombre"]) for e in estaciones],
        on_select=lambda ev: mostrar_estacion(ev.control.value))

    #Simplificado la función 
    # guardamos en e la estación 
    # abrir recuerda el valor de id_estacion y al hacer click abre la información de la estación
    def carta(id_estacion):
        e = por_id[id_estacion]
        def abrir (ev):
            mostrar_estacion(id_estacion)
        return tarjeta(
            ft.Row([punto_linea(e["linea"]),
                    ft.Column([ft.Text(e["nombre"], size=13, weight=ft.FontWeight.W_600),
                               subtitulo(f"Línea {e['linea']}", 11)], spacing=0, expand=True)]),
            on_click=abrir, expand=True)
    filas = []
    favs = [f for f in estado.favoritos if f in por_id]
    if not favs:
        lineas_vistas = []
        for e in estaciones:
            if e["linea"] not in lineas_vistas:
                favs.append(e["id"])
                lineas_vistas.append(e["linea"])
    for i in range(0, len(favs), 2):
        par = [carta(f) for f in favs[i:i + 2]]
        if len(par) == 1:
            par.append(ft.Container(expand=True))
        filas.append(ft.Row(par, spacing=12))

    tarjetas_transmetro = []
    for linea, paradas in TRANSMETRO_LINEA.items():
        contenido = [ft.Row([punto_linea(linea), ft.Text(f"Línea {linea}", weight=ft.FontWeight.BOLD)])]
        for estacion, ruta in paradas:
            contenido.append(ft.Text(f"• {estacion}: {ruta}", size=12))
        tarjetas_transmetro.append(tarjeta(ft.Column(contenido, spacing=4)))

    return pantalla(buscador, titulo("Favoritos"), *filas, titulo("TransMetro"), *tarjetas_transmetro)
