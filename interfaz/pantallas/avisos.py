import flet as ft
import tema
from componentes import pantalla, tarjeta, punto_linea, subtitulo, ASSETS
from datos import ESTADO_LINEAS, NOTICIA, MENSAJES

# Construir tarjetas de estado para cada línea iterativo
def crear(page, estado, ir_a):
    lineas = []
    for n, texto in ESTADO_LINEAS.items():
        lineas.append(tarjeta(ft.Row([
            punto_linea(n, 12),
            ft.Column([
                ft.Text(f"Línea {n}", weight=ft.FontWeight.BOLD, size=13),
                subtitulo(texto, 12),
            ], spacing=0, expand=True),
        ])))

    if (ASSETS / NOTICIA["imagen"]).exists():
        imagen = ft.Image(src=NOTICIA["imagen"], height=130, border_radius=8)
    else:
        imagen = ft.Container(
            content=ft.Icon(ft.Icons.TRAIN, size=48, color=tema.P.gris),
            height=130,
            bgcolor=tema.P.borde,
            border_radius=8,
            alignment=ft.Alignment.CENTER,
        )

    tarjetas_msg = []
    for m in MENSAJES:
        tarjetas_msg.append(tarjeta(ft.Text(m, size=13)))
    detalle = ft.Column(tarjetas_msg, spacing=8, visible=False)
    texto_ver = ft.Text("Ver más >", size=13, weight=ft.FontWeight.W_600)

    def alternar(ev):
        detalle.visible = not detalle.visible
        if detalle.visible: 
            texto_ver.value = "Ver menos"
        else: 
            texto_ver.value ="Ver más >"
        page.update()

    noticia = tarjeta(ft.Column([
        imagen,
        ft.Text(NOTICIA["titulo"], size=13), ft.Text(NOTICIA["mensaje"], size=12),
        ft.Container(content=texto_ver, on_click=alternar, alignment=ft.Alignment.CENTER_RIGHT),
    ], spacing=8))

    return pantalla(
        ft.Text("Avisos y Alertas", size=18, weight=ft.FontWeight.BOLD,
                text_align=ft.TextAlign.CENTER),
        ft.Text("Actualizado hace 2 minutos", size=12, color=tema.P.gris,
                text_align=ft.TextAlign.CENTER),
        *lineas, noticia, detalle)
