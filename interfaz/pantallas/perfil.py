import flet as ft
import tema
from componentes import pantalla, tarjeta, titulo, subtitulo


def crear(page, estado, ir_a):

    def cambia_accesible(ev):
        estado.accesible = ev.control.value

    def cambia_trans(ev):
            estado.evitar_transbordos = ev.control.value

    def cambia_oscuro(ev):
        estado.aplicar_tema(ev.control.value)

    avatar = ft.CircleAvatar(content=ft.Icon(ft.Icons.PERSON, size=28),
                             radius=28, bgcolor=tema.P.borde)
    cabecera_perfil = ft.Row([
        avatar,
        ft.Column([ft.Text(estado.nombre, weight=ft.FontWeight.BOLD),
                   subtitulo(estado.email)], spacing=0, expand=True),
    ])

    trans = tarjeta(ft.Row([
        ft.Icon(ft.Icons.ACCESSIBLE),
        ft.Column([ft.Text("Evitar transbordos", weight=ft.FontWeight.W_600, size=13),
                   subtitulo("Evita transbordos", 11)], spacing=0, expand=True),
        ft.Switch(value=estado.evitar_transbordos, on_change=cambia_trans),
    ]))

    accesibilidad = tarjeta(ft.Row([
            ft.Icon(ft.Icons.ACCESSIBLE),
            ft.Column([ft.Text("Movilidad reducida", weight=ft.FontWeight.W_600, size=13),
                       subtitulo("Prioriza rutas accesibles", 11)], spacing=0, expand=True),
            ft.Switch(value=estado.accesible, on_change=cambia_accesible),
        ]))

    
    preferencias = tarjeta(ft.Row([
        ft.Icon(ft.Icons.DARK_MODE),
        ft.Text("Modo oscuro", weight=ft.FontWeight.W_600, size=13, expand=True),
        ft.Switch(value=estado.oscuro, on_change=cambia_oscuro),
    ]))

    return pantalla(tarjeta(cabecera_perfil), titulo("Accesibilidad"), accesibilidad,
                    titulo("Preferencias"), preferencias, titulo("Evitar transbordos"), trans)
