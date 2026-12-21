#!/usr/bin/env python3
"""Reparte las placas en grupos para que GitHub las compile a la vez.

Uso: reparte.py <placas.json> "<PLACA,PLACA,...>" <grupos>

Sin placas, todas las que valen ("si" y "giroscopio"). Escribe una línea
grups=<json> para $GITHUB_OUTPUT.
"""
import json
import sys


def main(ruta, pedidas, grupos):
    placas = json.load(open(ruta, encoding="utf-8"))
    estado = {p["placa"]: p["estado"] for p in placas}
    valen = sorted(n for n, e in estado.items() if e in ("si", "giroscopio"))
    pedidas = [x.strip().upper() for x in pedidas.replace(" ", ",").split(",") if x.strip()]
    malas = [x for x in pedidas if x not in valen]
    for x in malas:
        print("%s: %s" % (x, estado.get(x, "no está en la lista")), file=sys.stderr)
    if malas:
        sys.exit(1)
    lista = pedidas or valen
    n = max(1, min(int(grupos), len(lista)))
    salida = [{"n": i + 1, "placas": " ".join(lista[i::n])} for i in range(n)]
    print("grups=" + json.dumps(salida))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
