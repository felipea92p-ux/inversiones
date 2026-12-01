# NET — Verificación adversarial del Paso 2 (knock-outs)

**Fecha:** 2026-12-01 · **Verificador:** agente `verificador` (mandato: refutar) · **Objeto:** `Tesis/NET/2026-12-01_NET_Paso2_Knockouts.md`
**Fuentes:** solo filings EDGAR (CIK 1477333) en `_trabajo_2026-12-01/edgar_txt/`. Las referencias de línea («l.») apuntan a esos .txt. No se usó prensa ni la web.
Etiquetas: **HECHO** = cifra leída en el filing · **INFERENCIA** = cálculo mío sobre HECHOs · **SUPUESTO** = juicio no verificable.

## Veredicto global (primero)

| KO | Lo que dice el documento | Veredicto | Corrección |
|---|---|---|---|
| KO-2 SBC>50% FCF | DISPARA «sin ambigüedad» | **CONFIRMADO que dispara · CORREGIDO el razonamiento** | Las condiciones (a) y (b) son robustas. En la (c), los dos argumentos de 2026 del documento son **REFUTADOS** (comparan 9M contra un año completo y meten partidas puntuales). La (c) se sostiene por otra vía: el SBC no baja ni en dólares ni como % de ingresos, y el cociente sobre el FCF operativo, sin intereses de la caja, está plano en torno al 280%. «Sin ambigüedad» es falso: la (c) depende de cómo se lea. |
| KO-3 ROIC<WACC | DISPARA en GAAP, excepción discutible | **CONFIRMADO** | La excepción de «fase de inversión» no es verificable en GAAP: el margen incremental 2022→2025 es ≈0% y los owner earnings (FCF−SBC) empeoran cada año. Además, el KO-3 **no es independiente** del KO-2 (sale del mismo SBC): hay un solo hecho disparador, no dos. |
| KO-4 Restatement | NO | **CONFIRMADO** | — |
| KO-5 Concentración | NO | **CONFIRMADO** | — |
| KO-6 Solvencia | NO | **CONFIRMADO · CORREGIDO un dato** | Los convertibles suman 4.500 M de principal (4.441,9 M es valor contable). La línea de crédito sí tiene covenant de apalancamiento máximo (sin disposiciones y en cumplimiento). |

**Implicación:** el archivo de NET en el Paso 2 se mantiene. El texto del KO-2 tiene que reescribirse antes de sellarlo, porque hoy se apoya en dos cifras de 2026 que no resisten la verificación.

---

## 1. SBC y FCF (KO-2, condición a)

**DATO EXAMINADO:** SBC del estado de flujos y FCF (CFO − compras de PP&E − software de uso interno capitalizado). Cocientes 229 / 203 / 173 / 199%.

**FUENTES:**
- SBC: 10-K FY25, estado de flujos, l.3204-3205 (273.989 / 338.461 / 451.454 miles) y nota SBC l.4016, 2026-02-26 · 10-K FY24 l.3188-3189 (2023-2024 idénticos), 2025-02-20 · 10-Q 3T26 l.1559 (441.742 frente a 327.829) y tabla l.2107, 2026-11-05 · 8-K 2026-11-05 Ex. 99.1 l.646.
- FCF: 10-K FY25 MD&A l.2588-2600 (119.464 / 166.915 / 260.562), 2026-02-26 · 10-K FY24 l.2551-2556 (166.915 / 119.464, independiente), 2025-02-20 · 8-K 2026-02-10 Ex. 99.1 l.812 (260.562) · 10-Q 3T26 flujos l.1580-1584 y 8-K 2026-11-05 l.843-847 (9M26: 491.259 − 237.001 − 31.720 = 222.538).

**VEREDICTO: CONFIRMADO.** Recalculado: **229,3% / 202,8% / 173,3% / 198,5% (9M26)**. Cada cifra está en 2 filings independientes.

**¿Existe una definición razonable de «FCF ajustado» que baje el cociente del 50% en algún año? NO.** La probé contra todas las variantes defendibles (INFERENCIA sobre HECHOs):

| Definición de FCF | 2023 | 2024 | 2025 | 9M26 |
|---|---|---|---|---|
| FCF de la empresa (documento) | 229,3% | 202,8% | 173,3% | 198,5% |
| CFO − PP&E (definición de los precedentes DDOG/WDAY/TTD) | 195,7% | 173,2% | 157,0% | 173,7% |
| CFO − capex de mantenimiento (proxy: D&A) | 231,0% | 133,9% | 109,2% | 146,9% |
| FCF + capex de crecimiento (capex − D&A) + ΔS&M como «inversión» (máximo generoso) | 108,4% | 84,7% | 76,7% | — |
| Solo CFO, sin capex (cota absurda, no es FCF) | 107,7% | 89,0% | **74,9%** | 89,9% |
| SBC / (FCF + SBC) (denominador no estándar) | 69,6% | 67,0% | 63,4% | — |
| 9M26 sin reestructuración (SBC − 36,1; FCF + 123,0 de caja de despidos) | — | — | — | 117,4% |
| FCF sin los intereses cobrados de la caja (intereses − acreción) | 286,2% | 278,4% | 283,5% | 388,9% |

El mínimo absoluto es 63,4%, y solo con un denominador que vuelve a sumar el propio SBC. Para bajar del 50% en 2025 haría falta un FCF ajustado mayor de 903 M (41,6% de los ingresos). Eso supera al CFO más todo el capex de crecimiento. **La condición (a) es robusta frente a cualquier definición.**

**IMPLICACIÓN:** el umbral no es un caso límite. El documento usa la definición de FCF de la propia empresa (incluye el software capitalizado), mientras los precedentes DDOG/WDAY/TTD usaron CFO − PP&E. Es una inconsistencia menor de definición (Brooks) que no cambia el resultado. Conviene fijar una sola definición en el catálogo.

## 2. Recompras, capped calls y dilución (KO-2, condición b)

**DATO EXAMINADO:** «0 recompras 2024-2026; solo se retiraron 1,4 M de acciones vía capped calls; básicas medias +7%».

**FUENTES:**
- Recompras: 10-K FY25 Item 5 l.2436-2437 («Issuer Purchases of Equity Securities: None»), 2026-02-26 · estado de flujos FY25 l.3264-3282, sin línea de recompra · 10-Q 1T26 l.3304, 2T26 l.3516 y 3T26 l.3600-3604 (Item 2 sin recompras) · flujos 9M26 l.1593-1603 · XBRL `PaymentsForRepurchaseOfCommonStock` 2024 = 0 y 2025 = 0; en 2023, 34 mil USD fueron recompra de acciones *no consolidadas* por ejercicio anticipado, no un programa.
- Capped calls: 10-Q 3T26 l.1966 (la conversión de los bonos 2026 emitió **2,207 M** de acciones) y l.1970 (los capped calls 2026 devolvieron **1,418 M**). Puente de patrimonio l.1494-1495. Los capped calls de 2025 se liquidaron **en efectivo** (+309,6 M; 10-K FY25 l.2831 y 10-Q 3T26 l.1974), sin retirar acciones. Primas pagadas: 283,4 M (capped calls 2030) y 259,5 M (2031).
- Acciones: 10-K FY25 l.3094-3095 (básicas medias 333.656 / 341.411 / 348.421) · 10-Q 3T26 l.1356-1357 (357.126 en el 3T26 frente a 349.312 en el 3T25) · portadas: 10-K FY24 l.1238 (345.074.709 al 2025-02-06), 10-K FY25 l.1259 (351.980.298 al 2026-02-12), 10-Q 3T25 l.1053 (350.281.165 al 2025-10-16), 10-Q 3T26 l.1116 (358.392.255 al 2026-10-22).

**VEREDICTO: CONFIRMADO.** No hay programa de recompras ni autorización en 2024-2026.

**¿Neutralizan la dilución los capped calls? NO.** Solo compensan la dilución *de los convertibles*, nunca la del SBC. En 2026 los bonos emitieron 2,207 M de acciones y los capped calls devolvieron 1,418 M: la conversión dejó **+0,789 M netas**. La retención fiscal de RSU (48,6 M USD; 209 mil acciones en 9M26, l.1488) funciona como una recompra implícita, pero cubre solo el ~6% de las 3,38 M de acciones entregadas por RSU.

**Dilución real (INFERENCIA):**
- Básicas medias: 2023 → 3T26 **+7,03%** (≈2,2% anual). Interanual: 2024 +2,3%, 2025 +2,1%, 3T26 frente a 3T25 +2,2%.
- Portada: feb-25 → feb-26 **+2,00%**; oct-25 → oct-26 **+2,32%**.
- Puente 9M26 (+6,353 M de acciones): compensación en acciones **4,841 M (76%)**, adquisiciones (VoidZero) 0,723 M, convertibles netos 0,789 M.
- Exceso de dilutivas: la guía del 4T26 usa ~379 M de acciones diluidas non-GAAP frente a 357,1 M básicas, un +6,1% (8-K 2026-11-05, «Financial Outlook»; dato prospectivo).

**IMPLICACIÓN:** la condición (b) se cumple sin discusión.

## 3. Tendencia decreciente y regla Amazon (KO-2, condición c). El punto débil del documento

### 3a. Los argumentos del documento para 2026: REFUTADOS

**DATO EXAMINADO 1:** «el cociente volvió a subir en 2026 (199%)».
**FUENTES:** 8-K 2026-11-05 l.847 (FCF 9M25 = 161.118; 9M26 = 222.538) · 10-Q 3T26 l.1559 · Nota 15 l.2269-2280 (cargo de reestructuración: 36.104 de SBC y 122.992 de caja pagada en 9M26).
**VEREDICTO: REFUTADO.** El documento compara 9M26 (198,5%) con el año completo 2025 (173,3%), y el 4T es estacionalmente el trimestre fuerte de FCF (4T25: 99,4 M). Comparando periodos iguales: **9M25 203,5% → 9M26 198,5% (baja)**. A doce meses: **FY25 173,3% → TTM 3T26 175,6% (plano)**. Sin la reestructuración del 2T26: **117,4% en 9M26 y 118,9% TTM**.
**IMPLICACIÓN:** la frase «volvió a subir» tiene que salir del documento.

**DATO EXAMINADO 2:** «el SBC creció +52% a/a en el 3T26 frente a +39% de los ingresos».
**FUENTES:** 10-Q 3T26 l.2107 (167.629 frente a 109.917) y l.2090: cargo acumulado de **19,6 M** de PSU con condición de desempeño, reconocido en el 3T26. 10-Q 3T25 l.1982: **reversión de 12,7 M** de SBC en el 3T25 por bajas de Performance Options.
**VEREDICTO: CORREGIDO.** El +52,5% es aritméticamente correcto pero lo distorsionan dos partidas puntuales en sentidos opuestos. Normalizado: 148,0 frente a 122,6, es decir **+20,7% frente a +39,2% de los ingresos** (INFERENCIA).
**IMPLICACIÓN:** el argumento «el SBC no declina en 2026» pierde su apoyo numérico.

### 3b. El argumento más fuerte a favor de que el KO-2 NO dispare

Lectura literal del gate 6: «…sin tendencia decreciente». El cociente bajó **tres ejercicios fiscales auditados seguidos (229 → 203 → 173%)**, y los datos comparables de 2026 son planos o bajan (TTM 175,6%; 117% sin la reestructuración). Además, el SBC normalizado sobre ingresos cae en 2026 (**18,7%** en 9M26 frente a **21,9%** en 9M25, sin reestructuración, sin el cargo de PSU y sin reversiones), tras un recorte del 20% de la plantilla (Nota 15, l.2270). Con esta lectura, la (c) no se cumple y NET pasaría al Paso 3 con penalización en R7/R9.

### 3c. ¿Sobrevive ese argumento? NO, por tres razones con base en filings

1. **El matiz del propio gate** define qué tiene que declinar: «SBC alto en fase de expansión… es costo de construcción SI luego **declina** o se **neutraliza con recompras**». Lo que debe bajar es el SBC, no el cociente. En dólares, el SBC crece a una tasa anual compuesta del **28,4%** (2023-2025), al mismo ritmo que los ingresos (29,3%). Sobre ingresos: **21,1% / 20,3% / 20,8%** (22,0% en 2025 sin la reversión de 25,9 M; 10-K FY25 l.3939). Está plano y no hay recompras.
2. **La bajada del cociente viene del denominador, no del SBC.** Una parte es el margen de FCF (9 → 10 → 12%). Otra son los intereses cobrados sobre la caja levantada con convertibles: los intereses de caja (ingreso por intereses − acreción; 10-K FY25 l.2686 y flujos l.3209) pasan de 23,7 a 45,3 y a 101,3 M. Sin ellos, el cociente operativo es **286% / 278% / 283%: plano** (INFERENCIA).
3. **Precedente interno** (`Universo_QG60_2026-09-06/03_Eliminadas_KnockOut.csv`): TTD (89 → 77 → 62%) y WDAY (100 → 74 → 69 → 59%) quedaron eliminadas con cocientes claramente decrecientes. Leer la (c) como «cociente decreciente» solo para NET rompería la integridad del catálogo.

**La regla Amazon no salva el KO-2.** Es un filtro de *admisión* al universo para tecnológicas «sin FCF probado» (NET tiene FCF positivo desde 2023), no una excepción al gate 6. Su único vínculo textual es con el gate 4. El precedente de la casa es explícito: **AMZN fue eliminada por el KO-2** en el Universo QG60 (FY22-FY25). Además, su caso de referencia (Amazon 2012-2018) tenía resultado operativo GAAP positivo; esto es INFERENCIA de memoria, **no verificada** en esta sesión, y no hace falta para el veredicto.

**VEREDICTO (c): el KO-2 DISPARA, CONFIRMADO con la lectura que el propio matiz del gate impone. El razonamiento se CORRIGE y la etiqueta «sin ambigüedad» queda REFUTADA:** la (c) no tiene métrica ni ventana definidas, y con una lectura literal alternativa el resultado cambiaría.

## 4. KO-3: resultado operativo y excepción de «fase de inversión»

**DATO EXAMINADO:** resultado operativo GAAP negativo 2019-2025; TTM 3T26 −384,8 M.

**FUENTES:** 10-K FY25 l.2684 (−207.205 / −154.761 / −185.485), 2026-02-26 · 10-K FY24 l.2523 (−154.761 / −185.485 / −201.203), 2025-02-20 · 8-K 2026-02-10 l.718 · 10-Q 3T26 y 8-K 2026-11-05 l.745 (9M26 −335.616; 9M25 −157.971) · 2017-2021: solo XBRL `OperatingIncomeLoss` de los 10-K presentados en 2020-2024 (una sola fuente estructurada).

**VEREDICTO: CONFIRMADO.**
- 2022-2025 con 2 filings independientes.
- 2019-2021 **DEGRADADO** a una sola fuente (XBRL), aunque no hace falta para el umbral de ≥3 años. XBRL muestra pérdida también en 2017-2018: nueve años seguidos.
- **TTM 3T26 = −384,85 M** (−14,1% de los ingresos TTM de 2.732,8 M); sin la reestructuración: −223,1 M (−8,2%).

Margen operativo GAAP: −37,6% / −24,8% / −19,5% / −20,6% / −14,3% / −9,3% / −9,6% (2019 → 2025). Mejoró hasta 2024 y se estancó en 2025.

**¿Es creíble y verificable la excepción? NO, en GAAP:**
- **Margen incremental 2022 → 2025:** los ingresos suben +1.192,7 M y el resultado operativo GAAP empeora 6,0 M. El retorno incremental es ≈0% (INFERENCIA).
- **Owner earnings (FCF − SBC, la definición del Paso 9):** **−154,5 / −171,5 / −190,9 M** (2023-2025) y −219,2 M en 9M26. Empeoran cada año.
- **Composición de la pérdida:** el SBC más las cargas sociales asociadas (287,5 / 356,4 / 489,9 M; 10-K FY25 l.2560 y 10-K FY24 l.2526) supera la pérdida operativa todos los años. La «inversión» es retribución recurrente, no capex que se apague.
- **Non-GAAP:** 4% (2022) → 9% → 14% → 14% (2025) → **14,5% TTM** (10-K FY24 l.2534; 10-K FY25 l.2573-2574; 8-K 2026-11-05 l.755-757).

**CORREGIDO:** el documento cita «17,5% en el 3T26». Es un solo trimestre; el dato comparable a doce meses es 14,5%, plano desde 2024.

**IMPLICACIÓN:** la excepción solo se sostiene si se ignora el SBC, y el marco lo cuenta como coste (gate 6, Paso 9). El KO-3 dispara. Pero **es el mismo hecho que el KO-2**: la tesis no tiene «dos knock-outs», tiene uno visto desde dos ángulos. Contarlo como evidencia doble infla la solidez del descarte.

## 5. Cliente >10%, going concern, alcance del 10-K/A

| Dato | Fuentes {documento, línea, fecha} | Veredicto |
|---|---|---|
| Ningún cliente >10% de los ingresos | 10-K FY25 Item 1 l.1547 + Nota 2 auditada l.3339 (2023-2025; tampoco >10% de cuentas por cobrar), 2026-02-26 · 10-K FY24 l.1523 y l.3320 (2022-2024), 2025-02-20 | **CONFIRMADO.** 2025 descansa en un solo filing (dos secciones del mismo documento), aceptable con un umbral del 50% frente al 10% declarado. |
| Sin going concern | 10-K FY25: opinión sin salvedades de KPMG, l.2947 · cero apariciones de «going concern» o «substantial doubt» en el 10-K FY25 y el 10-Q 3T26 · caja + valores 5.128,7 M (8-K 2026-11-05 l.450) | **CONFIRMADO** |
| El 10-K/A solo cubre la Parte III | 10-K/A Nota explicativa l.433-445 («filed solely to» Items 10-14, portada y certificaciones; «does not change any previously reported financial results»), 2026-04-29 · casillas de corrección de error sin marcar en el 10-K l.1255-1256 y el 10-K/A l.419-420 · `submissions.json`: ningún 8-K Item 4.02 ni NT 10-K/10-Q en 2024-2026. El 8-K/A del 2026-05-07 solo corrige el número de ítem (2.05) de la cabecera, l.368. | **CONFIRMADO** |
| KO-6: convertibles «≈4,44 B, sin covenants de mantenimiento» | 10-Q 3T26 l.3547 (principal 2.000 + 2.500 = **4.500 M**; 4.441,9 M es valor contable) · l.2027-2034 (la línea de crédito de 400 M tiene un covenant de apalancamiento neto máximo; sin disposiciones; en cumplimiento) | **CORREGIDO.** Caja neta sobre principal = **628,7 M**. El KO-6 sigue sin disparar. |

## Tabla de cifras (miles de USD salvo indicación)

| Concepto | 2023 | 2024 | 2025 | 9M25 | 9M26 | TTM 3T26 | Fuente principal |
|---|---|---|---|---|---|---|---|
| Ingresos | 1.296.745 | 1.669.626 | 2.167.937 | 1.553.430 | 2.118.329 | 2.732.836 | 10-K FY25; 10-Q 3T26 |
| SBC (flujos) | 273.989 | 338.461 | 451.454 | 327.829 | 441.742 | 565.367 | 10-K FY25 l.3204; 10-Q 3T26 l.1559 |
| CFO | 254.406 | 380.429 | 603.114 | 412.703 | 491.259 | — | íd. |
| Compras de PP&E | 114.396 | 185.037 | 315.617 | 230.427 | 237.001 | — | íd. |
| Software capitalizado | 20.546 | 28.477 | 26.935 | 21.158 | 31.720 | — | íd. |
| FCF | 119.464 | 166.915 | 260.562 | 161.118 | 222.538 | 321.982 | 10-K FY25 l.2594-2595; 8-K 2026-11-05 l.847 |
| SBC/FCF | 229,3% | 202,8% | 173,3% | 203,5% | 198,5% | 175,6% | INFERENCIA |
| SBC/FCF sin reestructuración | — | — | — | — | 117,4% | 118,9% | INFERENCIA (Nota 15) |
| SBC/FCF sin intereses de caja | 286,2% | 278,4% | 283,5% | 351,3% | 388,9% | — | INFERENCIA |
| SBC / ingresos | 21,1% | 20,3% | 20,8% | 21,1% | 20,9% | — | INFERENCIA |
| FCF − SBC (owner earnings) | −154.525 | −171.546 | −190.892 | −166.711 | −219.204 | −243.385 | INFERENCIA |
| Resultado operativo GAAP | −185.485 | −154.761 | −207.205 | −157.971 | −335.616 | −384.850 | 10-K FY25; 8-K 2026-11-05 |
| Resultado operativo non-GAAP | 122.017 | 230.111 | 303.851 | 214.254 | 306.292 | 395.889 | íd. |
| Cargo de reestructuración | — | — | — | — | 161.711 (36.104 SBC; 122.992 caja) | — | 10-Q 3T26 Nota 15 |
| Acciones básicas medias (miles) | 333.656 | 341.411 | 348.421 | 3T25: 349.312 | 3T26: 357.126 | — | 10-K FY25 l.3095; 10-Q 3T26 l.1357 |
| Acciones en portada (A+B) | — | 2025-02-06: 345.074.709 | 2026-02-12: 351.980.298 | 2025-10-16: 350.281.165 | 2026-10-22: 358.392.255 | — | portadas |
| Recompras | 0 (34 de no consolidadas) | 0 | 0 | 0 | 0 | — | Item 5 / Item 2; flujos |

## Objeción

El Paso 2 se vende como «mecánico, binario, HECHO-only», pero la condición (c) del gate 6 no tiene métrica ni ventana definidas. El documento la resolvió con una comparación errónea (9M contra año completo). El resultado correcto (dispara) se mantiene, pero por una lectura de juicio del matiz, no por un dato. Eso debe quedar escrito en el documento como juicio, no como hecho.

## Lo que no pidió

La cláusula «sin tendencia decreciente» es letra muerta en la práctica (TTD y WDAY se eliminaron con cocientes a la baja) y a la vez es la única vía por la que NET podría salvarse. Hay que definirla en abstracto: qué métrica (¿SBC/ingresos o SBC/FCF?), cuántos periodos y con qué pendiente. La definición tiene que pasar C2/C3/C6 (≥5 casos cerrados, cuarentena de 30 días, sesión distinta). Si no, la próxima tecnológica de alto crecimiento se decidirá otra vez según quién lea la cláusula. Hay que registrarlo hoy como intento en C4, no aplicarlo a NET.
