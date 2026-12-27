#!/usr/bin/env python3
"""Junta la lista de placas con lo que ha salido al compilarlas.

Uso: resum.py <placas.json> <carpeta> <versión> <repositorio> <commit>

En la carpeta están los .hex y los resultat-*.txt de compila.sh. Deja allí
placas.json (cada placa con su fichero y lo que ocupa) y notes.md (el texto
de la versión publicada). Por la salida escribe el resumen para GitHub.
"""
import glob
import json
import os
import re
import sys


def novedades(version):
    """Lo que el LEEME dice de esta versión, en su apartado «### <versión>»."""
    leeme = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "README.md")
    texto = open(leeme, encoding="utf-8").read().replace("\r\n", "\n")
    m = re.search(r"^### %s\n(.*?)(?=^##|\Z)" % re.escape(version), texto, re.M | re.S)
    return ["## Què hi ha de nou", "", m.group(1).strip(), "", "## El fitxer de la teva placa", ""] if m else []


def main(ruta, carpeta, version, repo, commit):
    placas = json.load(open(ruta, encoding="utf-8"))
    hecho = {}
    for f in glob.glob(os.path.join(carpeta, "resultat-*.txt")):
        for linea in open(f, encoding="utf-8"):
            partes = linea.split()
            if len(partes) == 5:
                hecho[partes[0]] = partes[1:]
    for p in placas:
        estado, segundos, flash, itcm = hecho.get(p["placa"], (None, None, None, None))
        p["compilada"] = None if estado is None else estado == "ok"
        p["fichero"] = "lalligueta_%s_%s.hex" % (version, p["placa"]) if estado == "ok" else None
        p["flash"] = flash if estado == "ok" and flash.endswith("%") else None
        p["memoria_rapida"] = itcm if estado == "ok" and itcm.endswith("%") else None
    with open(os.path.join(carpeta, "placas.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(placas, f, ensure_ascii=False, indent=1)

    ok = [p for p in placas if p["compilada"]]
    mal = sorted(p["placa"] for p in placas if p["compilada"] is False)
    giro = [p for p in ok if p["estado"] == "giroscopio"]
    llenas = sorted(((float(p["flash"].rstrip("%")), p["placa"]) for p in ok if p["flash"]), reverse=True)
    web = "https://github.com/%s" % repo

    notas = [
        "**Versió de prova: no la facis servir per competir.** El primer cop, comprova-la sense hèlices.",
        "",
        *novedades(version),
        "Betaflight 4.5.5 amb el limitador de KAACK V19 i els canvis de La Lligueta "
        "([%s](%s/commit/%s))." % (commit[:7], web, commit),
        "",
        "- **%d plaques.** Baixa el fitxer `lalligueta_%s_<PLACA>.hex` de la teva. "
        "Com s'instal·la: [instruccions](%s#com-sinstalla)." % (len(ok), version, web),
        "- %d només valen si la placa porta un giroscopi concret: a `placas.json`, "
        "`vale_con` diu quins." % len(giro),
        "- Han fallat: %s." % (", ".join(mal) if mal else "cap"),
        "- El codi font complet és a `lalligueta_%s_codi-font.tar.gz`." % version,
    ]
    with open(os.path.join(carpeta, "notes.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(notas) + "\n")

    print("### %d placas compiladas, %d con error" % (len(ok), len(mal)))
    if mal:
        print("\nCon error: " + ", ".join(mal))
    rapida = {p["placa"]: p["memoria_rapida"] for p in ok}
    if llenas:
        print("\n| Más llenas | Memoria de programa | Memoria rápida (F7) |\n|---|---|---|")
        for usado, nombre in llenas[:8]:
            print("| %s | %.1f %% | %s |" % (nombre, usado, rapida[nombre] or "-"))


if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    main(*sys.argv[1:])
