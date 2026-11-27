import flet as ft

import tema
from estado import Estado
from pantallas import inicio, navegacion, mapa, avisos, perfil

# Orden de las pestañas//barra de navegacion
PANTALLAS = [inicio, navegacion, mapa, avisos, perfil]


def main(page: ft.Page):
    estado = Estado()

    page.title = "Metrorrey"
    page.window.width = 390
    page.window.height = 844
    page.bgcolor = tema.P.fondo
    page.theme_mode = ft.ThemeMode.LIGHT
    contenido = ft.Container(expand=True)

    def ir_a(ahora):
        indice = ahora.control.selected_index if hasattr(ahora, "control") else int(ahora)
        estado.pestana = indice
        page.navigation_bar.selected_index = indice
        contenido.content = PANTALLAS[indice].crear(page, estado, ir_a)
        page.update()

    def pintar_barra():
        page.navigation_bar = ft.NavigationBar(
            destinations=[
                ft.NavigationBarDestination(icon=ft.Icons.HOME_OUTLINED,
                                            selected_icon=ft.Icons.HOME, label="Inicio"),
                ft.NavigationBarDestination(icon=ft.Icons.NAVIGATION_OUTLINED,
                                            selected_icon=ft.Icons.NAVIGATION, label="Navegación"),
                ft.NavigationBarDestination(icon=ft.Icons.MAP_OUTLINED,
                                            selected_icon=ft.Icons.MAP, label="Mapa"),
                ft.NavigationBarDestination(icon=ft.Icons.WARNING_AMBER,
                                            selected_icon=ft.Icons.WARNING, label="Avisos"),
                ft.NavigationBarDestination(icon=ft.Icons.PERSON_OUTLINE,
                                            selected_icon=ft.Icons.PERSON, label="Perfil"),
            ],
            selected_index=estado.pestana,
            bgcolor=tema.P.barra,
            indicator_color=tema.P.indicador,
            label_behavior=ft.NavigationBarLabelBehavior.ALWAYS_HIDE,
            on_change = ir_a #la unica forma de cambiar de pantallas ON TAP como en el figma
        )

    def aplicar_tema(oscuro):
        estado.oscuro = oscuro
        tema.colorUsado(oscuro)
        page.theme_mode = ft.ThemeMode.DARK if oscuro else ft.ThemeMode.LIGHT
        page.bgcolor = tema.P.fondo
        pintar_barra()
        page.update() #tenemos que actualizar las pantallas al usar el SWITCH del modo oscuro

    estado.aplicar_tema = aplicar_tema

    pintar_barra()
    page.add(ft.SafeArea(content=contenido, expand=True))
    ir_a(0)


ft.run(main, assets_dir="assets")
