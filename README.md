# Betaflight per a La Lligueta

La versió de Betaflight de [La Lligueta](https://lalligueta.com), la lliga catalana de curses de drons, per a la temporada 2027.

> [!WARNING]
> **Versió de prova.** Ja ha volat, però encara l'estem corregint. No la facis servir per competir fins que l'organització ho anunciï. El primer cop, comprova-la sense hèlices.

## Què hi afegeix

- **El menú de La Lligueta a les ulleres.** Amb el gest de sempre tries la cursa de 15.000, 17.000 o 20.000 RPM, i deixa posats el límit i tots els valors del reglament.
- **El boost.** 3 usos de 5 segons per bateria, amb un interruptor que es diu BOOST a la pestanya Modes. Es desbloqueja 10 segons després que el gas passi del 50 %. Puja el límit 2.000 RPM; mentre durin les proves, al menú se'n pot triar la força.
- **LEGAL o NO LEGAL** a la pantalla en connectar la bateria i abans d'armar.
- **El que veu el jutge.** A la pantalla surten la cursa i els boosts que queden.
- **El logo de La Lligueta.**

## Com s'instal·la

1. A [Versions](../../releases), baixa el fitxer de la teva placa: `lalligueta_<versió>_<PLACA>.hex`. El nom de la placa és el que surt a la línia `board_name` quan fas `diff all` a la pestanya CLI. Si no la trobes, pregunta a l'organització.
2. A l'app de Betaflight, a la pestanya del firmware, prem «Cargar Firmware [Local]», tria el fitxer i després prem «Instalar Firmware».
3. Sense hèlices, mou el dron amb la mà i comprova que el dibuix de l'app es mou igual. Si no es mou igual, el dron farà la volta en enlairar-se.

Algunes plaques només valen si porten un giroscopi concret. A `placas.json` de cada versió, `vale_con` diu quins.

## Versions

### prova-2

- **Arreglat el canvi de canal des de la ràdio amb HDZero.** A `prova-1`, quan la ràdio enviava el canal, la pantalla i la telemetria es podien quedar aturades i els canvis següents ja no arribaven. Per això mateix, en armar, el cartell de sortida trigava fins a dos segons a marxar. Està comprovat al PC; falta confirmar-ho amb un dron.
- **El boost és el doble de fort:** puja 2.000 RPM en lloc de 1.000. Mentre durin les proves, al menú es pot triar NO, +1000, +1500, +2000, +2500 o +3000.
- **A la pantalla surt `4.5.5.LL_2027_P2`,** per saber quina versió portes.
- **En una placa acabada d'esborrar ja no s'encenen soles** funcions que un dron de curses no fa servir: pantalla OLED, sonar, servos i transponedor.

Si la graves a sobre de `prova-1` sense esborrar la placa, conserva la configuració. Fes igualment un `diff all` abans.

### prova-1

- La primera que es va publicar.

## De què està feta

| Part | D'on surt |
|---|---|
| Betaflight 4.5.5 | [betaflight/betaflight](https://github.com/betaflight/betaflight), etiqueta `4.5.5` |
| Limitador de RPM de KAACK V19, portat a la 4.5.5 | `parches/1-kaack-v19.patch` |
| Canvis de La Lligueta | `parches/2-lligueta.patch` |
| Perquè el vídeo digital no obri la consola: [canvi 14091](https://github.com/betaflight/betaflight/pull/14091) de Betaflight, portat a la 4.5.5 | `parches/3-betaflight-14091.patch` |
| Plaques | [betaflight/config](https://github.com/betaflight/config): la branca `4.5-config` i les plaques noves de `master` que la 4.5.5 sap compilar. Les tria `placas/placas.py` |

## Com es compila

Ho fa GitHub. A **Actions → Compila → Run workflow**:

- Amb el camp de plaques en blanc, les compila totes, unes 620. Si no, només les de la llista, separades per comes.
- Si poses un nom de versió, per exemple `prova-2`, la publica a Versions amb un fitxer per placa i el codi font complet.

## Llicència

GPL-3.0, com Betaflight i KAACK. Cada versió publicada porta el seu codi font complet.

## In English

Betaflight 4.5.5 with the KAACK V19 RPM limiter and the changes for La Lligueta, a Catalan FPV racing league: a race menu with three RPM limits, a timed boost and a legality check on the OSD. GitHub Actions builds every board in `betaflight/config` (branch `4.5-config`) plus the newer boards 4.5.5 can build. GPL-3.0.
