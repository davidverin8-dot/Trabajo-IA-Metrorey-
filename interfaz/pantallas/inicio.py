import flet as ft
import tema
from componentes import pantalla, tarjeta, punto_linea, titulo, subtitulo
from datos_csv import cargar_estaciones
from logica import direcciones, tiempoProxTren


def crear(page, estado, ir_a):
    estaciones = cargar_estaciones()
    por_id = {e["id"]: e for e in estaciones}

    def clic_estacion(id_estacion):
        est = por_id[id_estacion]
        elementos =[ft.Row([punto_linea(est["linea"]),ft.Text(est["nombre"], weight=ft.FontWeight.BOLD)])]
        for tiempo in direcciones(id_estacion):
            elementos.extend([ft.Text(f"Direccion: {tiempo['nombre']}", weight=ft.FontWeight.BOLD, size=13, style=ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE)), ft.Text(f"Proximo tren: {tiempoProxTren(id_estacion, tiempo['id'])} minutos", size=13)])
        page.show_dialog(ft.AlertDialog(content=ft.Column(elementos, spacing=6), actions=[ft.TextButton("cerrar", on_click=lambda ev: page.pop_dialog())], bgcolor=tema.P.card))

    buscador = ft.Dropdown(hint_text="buscar_estacion", border_radius=8, filled=True, bgcolor=tema.P.campo, options =[ft.dropdown.Option(key=e["id"], text=e["nombre"]) for e in estaciones], on_select=lambda ev: clic_estacion(ev.control.value))

    def favorito(id_estacion):
        est = por_id[id_estacion]
        return tarjeta(ft.Row([punto_linea(est["linea"]), ft.Column([ft.Text(est["nombre"], size=13), subtitulo(f"linea{est['linea']}", 11)], spacing=0, expand=True)]),on_click=lambda _, id = id_estacion: clic_estacion(id), expand=True)
    composicion = []
    fav = [f for f in estado.favoritos if f in por_id]
    if not fav:
        fav = [e["id"] for e in estaciones[:4]]
    for i  in range(0, len(fav), 2):
        par = list(favorito(f) for f in fav[i:i + 2])
        if len(par) == 1:
            par.append(ft.Container(expand=True))
        composicion.append(ft.Row(par, spacing=12))

    return pantalla(buscador, titulo("Favoritos"), *composicion)