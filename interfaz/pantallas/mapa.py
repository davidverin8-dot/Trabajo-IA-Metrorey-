import flet as ft
import tema
from componentes import cabecera, subtitulo
from mapa_widget import construir_mapa


def crear(page, estado, ir_a):
    ruta_ids = estado.ruta["camino"] if estado.ruta else None
    mapa_ctl, mapa = construir_mapa(ruta_ids=ruta_ids)

    async def acercar(ev):
        await mapa.zoom_in()

    async def alejar(ev):
        await mapa.zoom_out()

    return ft.Column([
        cabecera(),
        ft.Container(content=subtitulo("Mapa de Metrorrey", 13), padding=ft.Padding.only(top=10),
                     alignment=ft.Alignment.CENTER),
        ft.Container(content=mapa_ctl, expand=True, padding=12),
        ft.Container(height=8),
    ], expand=True, spacing=0)
