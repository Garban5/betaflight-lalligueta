#!/bin/bash
# Compila unas cuantas placas y deja sus .hex en la carpeta de salida.
# Uso: compila.sh <betaflight> "<PLACA PLACA ...>" <versión> <salida> [grupo]
#
# Por cada placa escribe en resultat-<grupo>.txt: placa, ok o error, segundos
# y lo que ocupa en la memoria de programa. Sigue aunque falle una; al final
# sale con error si ha fallado alguna.
set -u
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
    if make -j"$(nproc)" hex CONFIG="$placa" > "$log" 2>&1 && [ "$(ls obj/*.hex 2>/dev/null | wc -l)" = 1 ]; then
        mv obj/*.hex "$SALIDA/lalligueta_${VERSIO}_${placa}.hex"
        # De la tabla de memoria del enlazador: la región del programa
        # (FLASH1, o AXIM_FLASH1 en las F7) y la memoria rápida de las F7.
        region() { grep -E "^ *$1:" "$log" | awk '{print $NF}' | head -1; }
        flash=$(region "(AXIM_)?FLASH1"); flash=${flash:-$(region "FLASH")}
        itcm=$(region "ITCM_RAM")
        echo "$placa ok $((SECONDS - inicio)) ${flash:-?} ${itcm:--}" >> "$RESULTADO"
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
