import flet as ft
import tema
from componentes import pantalla, tarjeta, punto_linea, titulo, subtitulo, boton
from datos import cargar_estaciones
from logica import calcular
from mapa_widget import construir_mapa


def crear(page, estado, ir_a):
    estaciones = cargar_estaciones()
    por_id = {e["id"]: e for e in estaciones}
    opciones = [ft.dropdown.Option(key=e["id"], text=e["nombre"]) for e in estaciones]

    origen = ft.Dropdown(hint_text="Selecciona una estación", options=opciones,
                         value=estado.origen, border_radius=8, filled=True,
                         bgcolor=tema.P.campo)
    destino = ft.Dropdown(hint_text="Selecciona una estación", options=opciones,
                          value=estado.destino, border_radius=8, filled=True,
                          bgcolor=tema.P.campo)

    texto_error = ft.Text("", color="#B3261E")
    error = ft.Container(content=texto_error, bgcolor="#FDECEA", border_radius=8,
                         padding=12, visible=False)

    def buscar(ev):
        estado.origen, estado.destino = origen.value, destino.value
        mensaje = calcular(estado)
        if mensaje:
            texto_error.value = mensaje
            error.visible = True
            page.update()
        else:
            ir_a(1)  # recarga esta pantalla con la ruta dibujada

    formulario = tarjeta(ft.Column([
        ft.Text("Origen"), origen, ft.Text("Destino"), destino,
        boton("Calcular ruta", buscar), error], spacing=8), borde=True)

    mapa_ctl, _ = construir_mapa(
        ruta_ids=estado.ruta["camino"] if estado.ruta else None, alto=280)

    bloques = [mapa_ctl, formulario]

    if estado.ruta:
        r = estado.ruta
        n = r["n_transbordos"]
        texto_trans = "Sin transbordos" if n == 0 else (
            "1 transbordo" if n == 1 else f"{n} transbordos")
        bloques.append(tarjeta(ft.Column([
            subtitulo(f"{por_id[estado.origen]['nombre']} → {por_id[estado.destino]['nombre']}"),
            ft.Text(f"{r['coste_total']:.1f} min", size=30, weight=ft.FontWeight.BOLD),
            ft.Text(texto_trans),
            ft.Divider(),
            *[ft.Row([punto_linea(por_id[i]["linea"]), ft.Text(por_id[i]["nombre"])])
              for i in r["camino"]],
        ], spacing=6)))

    return pantalla(*bloques)
