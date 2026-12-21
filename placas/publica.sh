#!/bin/bash
# Publica una versión: la crea con los ficheros pequeños y sube los .hex por
# tandas, reintentando si GitHub pide esperar.
# Uso: publica.sh <versión> <carpeta>
set -eu
V="$1" D="$2"
gh release create "$V" --target "$GITHUB_SHA" --prerelease \
    --title "$V (prova, no per competir)" --notes-file "$D/notes.md" \
    "$D/placas.json" "$D/lalligueta_${V}_codi-font.tar.gz"
rm -f /tmp/tanda-*
ls "$D"/*.hex | split -l 40 - /tmp/tanda-
for tanda in /tmp/tanda-*; do
    for intento in 1 2 3 4 5 6; do
        if xargs -a "$tanda" gh release upload "$V" --clobber; then
            break
        fi
        [ "$intento" = 6 ] && exit 1
        echo "GitHub pide esperar; reintento en $((intento * 60)) s"
        sleep $((intento * 60))
    done
done
echo "Publicados $(ls "$D"/*.hex | wc -l) ficheros .hex"
