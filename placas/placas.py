#!/usr/bin/env python3
"""Prepara la lista de placas para compilar la versión de La Lligueta.

Junta dos listas oficiales de https://github.com/betaflight/config:
  - la rama 2025.12-config, parada en julio de 2026, que es la que usa la 2025.12;
  - la rama master, la de hoy, solo para las placas que no están en la otra.

No vale usar solo la de hoy: lleva ajustes que la 2025.12 no conoce y que pasa por
alto sin avisar. Uno de ellos (ENABLE_BMI270_ALIGN_AS_ICM) corrige la orientación
del giroscopio: sin él, el dron volcaría al despegar.

Uso: placas.py <lista 2025.12> <lista de hoy> <código de la 2025.12> <carpeta de salida>

Deja en la salida:
  configs/<PLACA>/config.h   lo que necesita `make CONFIG=<PLACA>` (y config.c, si lo trae)
  placas.json                cada placa con su estado:
      "si"          vale siempre
      "giroscopio"  depende del giroscopio que lleve la unidad
      "revisar"     es nueva y usa ajustes que la 2025.12 no conoce; no se compila
      "no"          no vale
"""

import json
import os
import re
import shutil
import sys

# La lista de hoy llama a dos procesadores de otra forma que la 2025.12.
CHIPS = {"STM32F722": "STM32F7X2", "STM32G474": "STM32G47X"}

# Fabricantes de procesador que se compilan. Los RP2350 (PICO) piden otras
# herramientas y no hay controladoras de carreras con ellos.
PLATAFORMAS = ("STM32", "AT32", "APM32")

# La 2025.12 los tiene a medias y no llega a compilarlos. Solo los llevan dos
# placas de desarrollo.
SIN_TERMINAR = {"STM32H563"}

# Ajustes que la 2025.12 puede ignorar sin peligro: nombres de los interruptores,
# reloj externo del giroscopio, velocidad de la tarjeta SD y piezas que no conoce.
INOFENSIVO = re.compile(r"BOX_USER\d_NAME|GYRO_\d_CLKIN_PIN|SDIO_CLOCK_DIV|USE_\w+")

DEFINE = re.compile(r"^[ \t]*#define[ \t]+(\w+)(?:[ \t]+(\S+))?", re.M)
GIRO = re.compile(r"USE_(?:ACC)?GYRO_(?:SPI_)?(\w*\d\w*)")
ORIENTACION = re.compile(r"GYRO_\d_ALIGN\w*|DEFAULT_ALIGN_BOARD_\w+")


def lee(ruta):
    with open(ruta, encoding="utf-8", errors="replace") as f:
        return f.read()


def busca_placas(config):
    """Vale para las dos formas de ordenar la lista: configs/PLACA y configs/FABRICANTE/PLACA."""
    placas = {}
    for carpeta, _, ficheros in os.walk(os.path.join(config, "configs")):
        if "config.h" in ficheros:
            texto = lee(os.path.join(carpeta, "config.h"))
            sin_comentarios = re.sub(r"/\*.*?\*/|//[^\n]*", "", texto, flags=re.S)
            placas[os.path.basename(carpeta)] = texto, dict(DEFINE.findall(sin_comentarios)), carpeta
    return placas


def palabras_del_codigo(firmware):
    palabras = {"FC_TARGET_MCU"}    # este no sale en el código: lo lee el Makefile
    for raiz in ("main", "platform"):
        for carpeta, _, ficheros in os.walk(os.path.join(firmware, "src", raiz)):
            for f in ficheros:
                if f.endswith((".c", ".h")):
                    palabras.update(re.findall(r"\b[A-Za-z_]\w+", lee(os.path.join(carpeta, f))))
    return palabras


def giros(defs):
    return {GIRO.fullmatch(d)[1]: d for d in defs if GIRO.fullmatch(d)}


def main(lista_base, lista_hoy, firmware, salida):
    chips = {c for p in PLATAFORMAS
             for c in os.listdir(os.path.join(firmware, "src", "platform", p, "target"))} - SIN_TERMINAR
    conoce = palabras_del_codigo(firmware)
    base, hoy = busca_placas(lista_base), busca_placas(lista_hoy)
    destino = os.path.join(salida, "configs")
    shutil.rmtree(destino, ignore_errors=True)
    placas = []
    for nombre in sorted(base.keys() | hoy.keys()):
        texto, defs, origen = base.get(nombre) or hoy[nombre]
        defs_hoy = hoy.get(nombre, ("", {}, ""))[1]
        chip = defs.get("FC_TARGET_MCU", "")
        chip = CHIPS.get(chip, chip)
        if chip == "SITL":      # simuladores para PC, no son placas
            continue
        lleva = giros(defs)
        valen = sorted(g for g, d in lleva.items() if d in conoce)
        otros = sorted((lleva.keys() | giros(defs_hoy).keys()) - set(valen))
        # Los ajustes raros de la lista 2025.12 ya los pasa por alto la 2025.12 oficial.
        raros = [] if nombre in base else sorted(
            d for d in defs if d not in conoce and not INOFENSIVO.fullmatch(d))
        if chip not in chips or (lleva and not valen):
            estado = "no"
        elif raros:
            estado = "revisar"
        elif otros:
            estado = "giroscopio"
        else:
            estado = "si"
        # ¿Han corregido la orientación después de que se parase la lista 2025.12?
        gira = nombre in base and nombre in hoy and (
            {d: v for d, v in defs.items() if ORIENTACION.fullmatch(d)}
            != {d: v for d, v in defs_hoy.items() if ORIENTACION.fullmatch(d)}
            or any("ENABLE_%s_ALIGN_AS_ICM" % g in defs_hoy for g in valen))
        placas.append({"placa": nombre, "fabricante": defs.get("MANUFACTURER_ID", ""), "chip": chip,
                       "estado": estado, "vale_con": valen, "no_vale_con": otros,
                       "nueva": nombre not in base, "mirar_orientacion": gira, "ajustes_raros": raros})
        if estado in ("si", "giroscopio"):
            os.makedirs(os.path.join(destino, nombre))
            texto = re.sub(r"(FC_TARGET_MCU[ \t]+)(\w+)", lambda m: m[1] + CHIPS.get(m[2], m[2]), texto)
            with open(os.path.join(destino, nombre, "config.h"), "w", encoding="utf-8", newline="\n") as f:
                f.write(texto)
            extra = os.path.join(origen, "config.c")
            if os.path.exists(extra):
                shutil.copyfile(extra, os.path.join(destino, nombre, "config.c"))
    with open(os.path.join(salida, "placas.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(placas, f, ensure_ascii=False, indent=1)
    for estado in ("si", "giroscopio", "revisar", "no"):
        print(estado, sum(p["estado"] == estado for p in placas))


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
