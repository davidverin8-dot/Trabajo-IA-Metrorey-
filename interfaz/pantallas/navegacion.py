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

    opciones_d1 = [ft.dropdown.Option(str(i)) for i in range(3)]    # 0, 1, 2
    opciones_num = [ft.dropdown.Option(str(i)) for i in range(10)]  # 0 a 9
    opciones_d3 = [ft.dropdown.Option(str(i)) for i in range(6)]

    d1 = ft.Dropdown(options=opciones_d1, value="0", width=95, bgcolor=tema.P.campo)
    d2 = ft.Dropdown(options=opciones_num, value="8", width=95, bgcolor=tema.P.campo)
    d3 = ft.Dropdown(options=opciones_d3, value="0", width=95, bgcolor=tema.P.campo)
    d4 = ft.Dropdown(options=opciones_num, value="0", width=95, bgcolor=tema.P.campo)

    def calcularHora():
        n1 = int(d1.value)
        n2 = int(d2.value)
        n3 = int(d3.value)
        n4 = int(d4.value)
        return n1 * 1000 + n2 * 100 + n3 * 10 + n4


    fila_hora = ft.Row([d1, d2,ft.Text(":", size=18, weight=ft.FontWeight.BOLD), d3, d4], spacing=6)

    texto_error = ft.Text("", color="#B3261E")
    error = ft.Container(content=texto_error, bgcolor="#FDECEA", border_radius=8,
                         padding=12, visible=False)

    def hora(hhmm):
        return f"{hhmm // 100:02d}:{hhmm % 100:02d}"

    def buscar(ev):

        if d1.value == "2" and int(d2.value or 0) > 3:
            texto_error.value = "La hora no puede ser mayor a las 23:59"
            error.visible = True
            page.update()
            return

        error.visible = False

        estado.origen, estado.destino = origen.value, destino.value
        estado.hora_salida = calcularHora()
        mensaje = calcular(estado)
        if mensaje:
            texto_error.value = mensaje
            error.visible = True
            page.update()
        else:
            ir_a(1)  # recarga esta pantalla con la ruta dibujada

    formulario = tarjeta(ft.Column([
        ft.Text("Origen"), origen, ft.Text("Destino"), destino,ft.Text("Hora de salida"), fila_hora,
        boton("Calcular ruta", buscar), error], spacing=8), borde=True)

    mapa_ctl, _ = construir_mapa(
        ruta_ids=estado.ruta["camino"] if estado.ruta else None, alto=280)

    bloques = [mapa_ctl, formulario]

    if estado.ruta:
        r = estado.ruta
        n = r["n_transbordos"]
        texto_trans = "Sin transbordos" if n == 0 else (
            "1 transbordo" if n == 1 else f"{n} transbordos")
        llegada = hora(r.get("hora_llegada"))

        bloques.append(tarjeta(ft.Column([
            subtitulo(f"{por_id[estado.origen]['nombre']} → {por_id[estado.destino]['nombre']}"),
            ft.Text(f"{r['coste_total']:.1f} min", size=30, weight=ft.FontWeight.BOLD),
            ft.Text(f"Hora de llegada: {llegada}", weight=ft.FontWeight.W_600),
            ft.Text(texto_trans),
            ft.Divider(),
            *[ft.Row([punto_linea(por_id[i]["linea"]), ft.Text(por_id[i]["nombre"])])
              for i in r["camino"]],
        ], spacing=6)))

    return pantalla(*bloques)
