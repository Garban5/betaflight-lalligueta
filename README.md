# Betaflight per a La Lligueta

La versió de Betaflight de [La Lligueta](https://lalligueta.com), la lliga catalana de curses de drons, per a la temporada 2027. És la KAACK 2025.12 amb el que hi afegeix la lliga.

> [!WARNING]
> **Versió de prova.** Encara l'estem corregint. No la facis servir per competir fins que l'organització ho anunciï. El primer cop, comprova-la sense hèlices.

## Què hi afegeix

- **El menú de La Lligueta a les ulleres.** Amb el gest de sempre tries la cursa de 15.000, 17.000 o 20.000 RPM, i deixa posats el límit i tots els valors del reglament. Per volar fora de la lliga, a «NO LLIGUETA» hi poses les RPM i el KV que vulguis, o treus el límit.
- **El boost.** 3 usos per bateria, amb un interruptor que es diu BOOST a la pestanya Modes. Es desbloqueja 10 segons després que el gas passi del 50 %. De sèrie puja el límit 3.000 RPM durant 3 segons; mentre durin les proves, al menú se'n poden triar la força i els segons.
- **LEGAL o NO LEGAL** a la pantalla abans d'armar i al menú, si has triat una cursa de la lliga.
- **El que veu el jutge.** A la pantalla surten la cursa i els boosts que queden.
- **El logo de La Lligueta.**

## Com s'instal·la

1. Desa la configuració del dron: a la pestanya CLI, fes `diff all` i guarda el text.
2. A [Versions](../../releases), baixa el fitxer de la teva placa: `lalligueta_<versió>_<PLACA>.hex`. El nom de la placa és el que surt a la línia `board_name` quan fas `diff all` a la pestanya CLI. Si no la trobes, pregunta a l'organització.
3. A l'app de Betaflight, a la pestanya del firmware, activa «Borrado completo del chip», prem «Cargar Firmware [Local]», tria el fitxer i després prem «Instalar Firmware».
4. Torna a posar la configuració, tal com s'explica a l'apartat següent.
5. Sense hèlices, mou el dron amb la mà i comprova que el dibuix de l'app es mou igual. Si no es mou igual, el dron farà la volta en enlairar-se.

Algunes plaques només valen si porten un giroscopi concret. A `placas.json` de cada versió, `vale_con` diu quins.

## Com es torna a posar la configuració

**Si vens d'una KAACK 2025.12 o de la `prova-3`:** enganxa el teu `diff all` a la pestanya CLI, tal com és. Els ajustos de vol són els mateixos. Després, tria la cursa al menú de La Lligueta.

Si volaves amb la KAACK 2025.12 i després has provat la `prova-1` o la `prova-2`, enganxa el `diff all` que tenies a la KAACK, no el d'ara: així no cal traduir res.

**Si vens d'una 4.5, `prova-1` i `prova-2` incloses:** no l'enganxis sencer. Hi ha ajustos que han canviat de nom, i la placa els rebutja, i n'hi ha que han canviat de significat, i la placa els accepta sense avisar:

| A la 4.5 | A la 2025.12 |
|---|---|
| `d_min_roll`, `d_min_pitch` | `d_roll`, `d_pitch` |
| `d_roll`, `d_pitch` | `d_max_roll`, `d_max_pitch` |
| `d_min` a 0, o igual que `d`: la D era fixa | Posa el mateix número a `d_roll` i a `d_max_roll`, i el mateix amb el pitch. No deixis la `d` a 0 |
| `d_max_advance` es multiplicava per `d_max_gain`, i amb la ganància a 0 no feia res | Van per separat. Per tenir el d'abans: avanç × ganància / 100. De fàbrica eren 20 i 37, o sigui, 7 |
| `dshot_idle_value` | `motor_idle`, amb el mateix número |
| `failsafe_off_delay`, en dècimes de segon | `failsafe_landing_time`, en segons. Només compta si el failsafe és aterrar |
| `thr_mid`, si no és 50 | Posa també `thr_hover` amb el mateix número. Si no, amb la palanca al mateix lloc hi ha més gas |
| `iterm_windup` | Vol dir una altra cosa: deixa'l com surt |
| `gyro_lpf2_type` a `PT2` o `PT3`. També `gyro_lpf1_type`, si `gyro_lpf1_dyn_min_hz` és 0 | La 4.5 filtrava més del que deia. Per tenir el mateix, divideix `gyro_lpf2_static_hz` (o el de l'1) per 1,55 amb `PT2` o per 1,96 amb `PT3` |
| `feedforward_smooth_factor` | Amb la ràdio a 250 Hz, el mateix número. Si va més ràpida, un de més baix: 35 passa a ser 21 a 500 Hz i 12 a 1.000 Hz |

El `diff all` només ensenya el que no és de fàbrica, i alguns valors de fàbrica també han canviat. Si aquests no hi surten, a la 4.5 volaves amb els de l'esquerra:

| A la 4.5 | A la 2025.12 |
|---|---|
| `feedforward_averaging = OFF` | `2_POINT` |
| `feedforward_smooth_factor = 25` | `65` |
| `launch_control_mode = NORMAL` | `PITCHONLY` |
| No hi era | `feedforward_yaw_hold_gain = 15`. Amb 0, com abans |

**Si vens d'una versió més antiga que la 4.5,** aquestes taules no ho cobreixen tot. No enganxis el `diff all`: fes-lo servir de xuleta i torna a posar a mà els ports, els modes, els rates i els PID.

## Versions

### prova-4

- **Abans d'armar es torna a veure l'avís que diu per què no arma.** La pantalla de dades el tapava. Ara li deixa la fila lliure, i es retira del tot quan poses l'interruptor d'armar o el de tortuga.
- **«NO LLIGUETA» al menú,** per volar fora de la lliga. Hi tornes a triar les RPM i el KV, o treus el límit, com a la KAACK. Aleshores no surten les L ni el LEGAL, i no hi ha boost. En triar una cursa, tot torna a quedar com diu el reglament.
- **El boost és més fort i més curt:** 3.000 RPM durant 3 segons, en lloc de 2.000 durant 5. Mentre durin les proves, al menú se'n poden triar la força i els segons: 3, 4 o 5.
- **LEGAL o NO LEGAL surt també al costat del títol del menú.**
- **Vuit plaques amb processador H7 podien volar malament amb la `prova-3`:** el giroscopi hi podia quedar llegint dades velles. Són la DAKEFPVH743_SLIM, la LUXH743NDAA, la NEUTRONRCH743AIO, la NEUTRONRCH7BT, la SPRACINGH7EXTREME, la SPRACINGH7NANO, la SPRACINGH7ZERO i la STELLARH7V2. **Si en tens una, no volis amb la `prova-3`.** El problema és de Betaflight, i la tira de 64 llums el feia sortir.
- **Set correccions més de Betaflight que la base de la KAACK encara no porta:**
  - En esborrar la blackbox des de l'app o amb un interruptor, la placa ja no es queda sense respondre fins que acaba. Podia trigar més de tres minuts. Des del menú de les ulleres encara cal esperar.
  - El canvi de canal des de la ràdio ja no deixa de funcionar quan arriben moltes ordres seguides.
  - Les ulleres DJI V1 i V2 sense modificar, amb l'Air Unit original o la Vista, tornen a ensenyar les dades de Betaflight.
  - A les plaques AT32, desar la configuració amb l'USB connectat ja no les pot deixar penjades.
  - Un error puntual en el senyal d'un motor ja no atura la placa.
  - Les plaques H7 ja no es poden quedar penjades en reiniciar-se per un error de memòria.
  - La placa ja no es pot quedar penjada si pregunta al xip de la blackbox quan està ocupat.
- **A la pantalla surt `2025.12.6-LL-2027-P4`,** per saber quina versió portes.

Si la graves a sobre de la `prova-3` sense esborrar la placa, conserva la configuració. Mira només el boost al menú: hi queda la força que tenies, de sèrie +2000. Fes igualment un `diff all` abans.

De moment només s'ha provat al PC: encara no ha volat.

### prova-3

- **Base nova: la KAACK 2025.12 V22.** Hi hem afegit només el que és de la lliga: el menú, el boost, el LEGAL o NO LEGAL, el que veu el jutge i el logo. Els PID, els filtres i la ràdio són els de la KAACK, sense tocar.
- **Cal tornar a posar la configuració.** La d'una 4.5 no es conserva, encara que no esborris la placa, i no es pot enganxar sencera: [mira com es fa](https://github.com/Garban5/betaflight-lalligueta#com-es-torna-a-posar-la-configuració).
- **Porta** LED strip (fins a 64 LED), PinIO, VTX i Race Pro. **No porta** GPS, acro trainer, flux òptic ni telèmetre.
- **El mateix fitxer val per a vídeo digital i analògic.** Surt preparat per a digital. Amb vídeo analògic, tria el format a la pestanya OSD.
- **Canvi de canal des de la ràdio amb vídeo analògic:** a la 4.5.5, alguns VTX amb SmartAudio no en feien cas. Aquesta base ja els envia el que els faltava, menys a les plaques amb processador AT32. Falta confirmar-ho amb un VTX de debò.
- **Mode tortuga:** amb l'acceleròmetre activat i calibrat, els motors deixen d'empènyer quan el dron ja ha girat uns 90°. I quan deixes anar l'interruptor, **el dron queda armat i a punt per volar**. Si vols haver de desarmar, com fins ara: `set crashflip_auto_rearm = OFF`.
- **A la pantalla surt `2025.12.6-LL-2027-P3`,** per saber quina versió portes.

De moment només s'ha provat al PC: encara no ha volat.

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
| Betaflight 2025.12.6 | [betaflight/betaflight](https://github.com/betaflight/betaflight), [el punt d'on surt la KAACK](https://github.com/betaflight/betaflight/commit/195c7633d053561e0daeff30c7f7262f91aaa6ec) |
| KAACK 2025.12 V22, sense cap canvi | `parches/1-kaack-v22.patch`, de la [branca KAACK-2025.12](https://github.com/limonspb/betaflight/tree/KAACK-2025.12) |
| Canvis de La Lligueta | `parches/2-lligueta.patch` |
| Perquè el nom de la versió no surti de la seva memòria: [canvi 15657](https://github.com/betaflight/betaflight/pull/15657) de Betaflight | `parches/3-betaflight-15657.patch` |
| Correccions posteriors de Betaflight: esborrar la blackbox ([15865](https://github.com/betaflight/betaflight/pull/15865)), desar a les AT32 ([15934](https://github.com/betaflight/betaflight/pull/15934)), ordres de la ràdio ([15803](https://github.com/betaflight/betaflight/pull/15803)), DJI V1 i V2 ([15487](https://github.com/betaflight/betaflight/pull/15487)), senyal dels motors (la segona part del [15682](https://github.com/betaflight/betaflight/pull/15682)), xip de la blackbox ([15478](https://github.com/betaflight/betaflight/pull/15478)), giroscopi a les H7 ([15641](https://github.com/betaflight/betaflight/pull/15641), adaptat) i reinici de les H7 ([16069](https://github.com/betaflight/betaflight/pull/16069)) | De `parches/4-betaflight-15865.patch` a `parches/9-betaflight-16069.patch` |
| Plaques | [betaflight/config](https://github.com/betaflight/config): la branca `2025.12-config` i les plaques noves de `master` que la 2025.12 sap compilar. Les tria `placas/placas.py` |
| Què porta i què no, com les caselles de l'app en compilar | La llista `OPCIONES` de `placas/compila.sh` |

## Com es compila

Ho fa GitHub. A **Actions → Compila → Run workflow**:

- Amb el camp de plaques en blanc, les compila totes, unes 620. Si no, només les de la llista, separades per comes.
- Si poses un nom de versió, per exemple `prova-2`, la publica a Versions amb un fitxer per placa i el codi font complet.

## Llicència

GPL-3.0, com Betaflight i KAACK. Cada versió publicada porta el seu codi font complet.

## In English

KAACK 2025.12 V22 (Betaflight 2025.12.6) plus the changes for La Lligueta, a Catalan FPV racing league: a race menu with three RPM limits, a timed boost and a legality check on the OSD. GitHub Actions builds every board in `betaflight/config` (branch `2025.12-config`) plus the newer boards 2025.12 can build. GPL-3.0.
