"""Comprueba NUESTRO busca_ruta"""
from datos import cargar_estaciones
from motor import buscar_ruta


def comprobar(r):
    assert isinstance(r, dict), "buscar_ruta debe devolver un diccionario"
    for clave in ("camino", "coste_total", "n_transbordos", "detalle_tramos"):
        assert clave in r, f"falta la clave '{clave}'"
    assert isinstance(r["camino"], list), "'camino' debe ser una lista"
    assert isinstance(r["coste_total"], (int, float)), "'coste_total' debe ser un número"
    assert isinstance(r["n_transbordos"], int), "'n_transbordos' debe ser un entero"


ids = [e["id"] for e in cargar_estaciones()]
origen, destino = ids[0], ids[-1]

("aqui hay que meter funcion calcular heuristica")
r = calcular_heuristica(origen, destino, {"evitar_transbordos": False, "accesible": False})
comprobar(r)
assert r["camino"][0] == origen and r["camino"][-1] == destino, \
    "el camino debe empezar en el origen y acabar en el destino"
assert all(i in ids for i in r["camino"]), "el camino contiene ids que no existen"
print("OK: el formato es correcto ->", r["camino"], r["coste_total"], "min")
