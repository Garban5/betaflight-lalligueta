#!/bin/bash
# Compila unas cuantas placas y deja sus .hex en la carpeta de salida.
# Uso: compila.sh <betaflight> "<PLACA PLACA ...>" <versión> <salida> [grupo]
#
# Por cada placa escribe en resultat-<grupo>.txt: placa, ok o error, segundos
# y lo que ocupa en la memoria de programa. Sigue aunque falle una; al final
# sale con error si ha fallado alguna.
set -u

# Las mismas casillas que se marcan en la app de Betaflight al compilar: con
# CLOUD_BUILD solo entra lo que está en esta lista. No van GPS, acro trainer,
# flujo óptico ni telémetro. La pantalla lleva las dos cosas, digital (OSD_HD) y
# analógica (OSD_SD), y así cada placa tiene un solo fichero.
# La última no es una casilla: deja guardar el tamaño de la pantalla en la
# configuración. Sin ella, a quien lleva WTFOS (60x22) se le mueven los
# elementos de abajo cada vez que vuelve a poner sus ajustes.
OPCIONES="CLOUD_BUILD USE_DSHOT
    USE_SERIALRX USE_SERIALRX_CRSF USE_SERIALRX_GHST USE_SERIALRX_SBUS USE_SERIALRX_FPORT
    USE_SERIALRX_IBUS USE_SERIALRX_SPEKTRUM USE_SERIALRX_SRXL2
    USE_TELEMETRY USE_TELEMETRY_CRSF USE_TELEMETRY_GHST USE_TELEMETRY_SMARTPORT
    USE_OSD USE_OSD_HD USE_OSD_SD USE_VTX USE_RACE_PRO
    USE_LED_STRIP USE_LED_STRIP_64 USE_PINIO USE_SOFTSERIAL
    OSD_CANVAS_SIZE_DEBUG"
OPCIONES=$(echo $OPCIONES)

BF="$1" PLACAS="$2" VERSIO="$3" GRUP="${5:-1}"
mkdir -p "$4"
SALIDA="$(cd "$4" && pwd)"
RESULTADO="$SALIDA/resultat-$GRUP.txt"
: > "$RESULTADO"
fallos=0
cd "$BF"
for placa in $PLACAS; do
    inicio=$SECONDS
    log="/tmp/compila-$placa.log"
    rm -f obj/*.hex
    config="src/config/configs/$placa/config.h"
    opciones=""
    for o in $OPCIONES; do
        # Las AT32 no tienen puertos serie por software: con esa opción no compilan.
        [ "$o" = USE_SOFTSERIAL ] && grep -qE "FC_TARGET_MCU +AT32" "$config" && continue
        # Si la lista de la placa ya la pide por su cuenta y sin #ifndef (la
        # SPRACINGH7EF, el PinIO), pedirla dos veces tampoco compila.
        grep -qE "^#define[[:space:]]+$o[[:space:]]*$" "$config" &&
            ! grep -qE "^#ifndef[[:space:]]+$o[[:space:]]*$" "$config" && continue
        opciones="$opciones $o"
    done
    opciones="${opciones# }"
    if make -j"$(nproc)" hex CONFIG="$placa" OPTIONS="$opciones" > "$log" 2>&1 && [ "$(ls obj/*.hex 2>/dev/null | wc -l)" = 1 ]; then
        mv obj/*.hex "$SALIDA/lalligueta_${VERSIO}_${placa}.hex"
        # De la tabla de memoria del enlazador: la región del programa
        # (FLASH1, o AXIM_FLASH1 en las F7) y la memoria rápida de las F7.
        region() { grep -E "^ *$1:" "$log" | awk '{print $NF}' | head -1; }
        flash=$(region "(AXIM_)?FLASH1"); flash=${flash:-$(region "FLASH")}
        itcm=$(region "ITCM_RAM")
        echo "$placa ok $((SECONDS - inicio)) ${flash:-?} ${itcm:--}" >> "$RESULTADO"
        # Toda la tabla, para ver de un vistazo lo que queda libre.
        echo "== $placa"
        grep -E "^ *[A-Z0-9_]+: +[0-9]+ [GKB]" "$log" | awk '$NF != "0.00%"'
    else
        fallos=$((fallos + 1))
        echo "$placa error $((SECONDS - inicio)) - -" >> "$RESULTADO"
        echo "::group::$placa"
        grep -E "error|Error|overflow|region" "$log" | head -40
        tail -25 "$log"
        echo "::endgroup::"
    fi
    rm -rf obj/main
done
cat "$RESULTADO"
[ "$fallos" = 0 ]
