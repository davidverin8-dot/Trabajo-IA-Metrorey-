from pathlib import Path

import flet as ft
import tema

ASSETS = Path(__file__).parent / "assets" #necesario para acceder a las imagenes que tenemos guardadas


def logo(imagen_logo:str, arriba:int, izquierda:int, ancho:int=54, altura:int=54):
    imagen = ft.Image(src=imagen_logo, width=ancho, height=altura,)
    return ft.Positioned(arriba=arriba, izquierda=izquierda, contenido=imagen_logo)

def cabecera(titulo= "Metrorrey"):
    return ft.Row(controls=[ft.Text(titulo, size=30, weight=ft.FontWeight.BOLD)],
                  alignment=ft.MainAxisAlignment.CENTER)

def tarjeta(contenido, on_click=None, borde=False, expand=False):
    return ft.Container(
        content=contenido,
        bgcolor=tema.P.card,
        border_radius=12,
        padding=14,
        on_click=on_click,
        expand=expand,
        border=ft.Border.all(2, tema.P.azul) if borde else None,
        shadow=ft.BoxShadow(blur_radius=6, color="#26000000", offset=ft.Offset(0, 2)))


def punto_linea(linea, tam=10):
    return ft.Container(width=tam, height=tam, border_radius=tam / 2,
                        bgcolor=tema.COLORES_LINEA[linea])


def titulo(texto, size=16):
    return ft.Text(texto, size=size, weight=ft.FontWeight.BOLD)


def subtitulo(texto, size=12):
    return ft.Text(texto, size=size, color=tema.P.gris)


def boton(texto, on_click):
    return ft.Row([ft.Button(texto, bgcolor=tema.P.boton, color="white",
                             height=46, on_click=on_click, expand=True)])


def pantalla(*controles):
    #aqui agrupamos la cabecera por una parte y el resto de componentes de la applicaion
    scroll = ft.Column(controls=list(controles), spacing=12, scroll=ft.ScrollMode.AUTO)
    cuerpo = ft.Container(content=scroll,padding=16,expand=True)
    return ft.Column(controls=[cabecera(), cuerpo],expand=True,spacing=0)
