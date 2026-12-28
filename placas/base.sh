#!/bin/bash
# Baja el Betaflight oficial en el punto exacto del que parte la KAACK 2025.12
# y le pone, en orden, los parches de la carpeta parches.
# Uso: base.sh <commit de betaflight> <carpeta>
#
# Va por commit porque ese punto no tiene etiqueta: es posterior a la 2025.12.5.
set -eu
aqui="$(cd "$(dirname "$0")/.." && pwd)"
git init --quiet "$2"
git -C "$2" fetch --quiet --depth 1 https://github.com/betaflight/betaflight "$1"
git -C "$2" checkout --quiet FETCH_HEAD
for p in "$aqui"/parches/*.patch; do
    git -C "$2" apply --whitespace=nowarn "$p"
    echo "puesto $(basename "$p")"
done
