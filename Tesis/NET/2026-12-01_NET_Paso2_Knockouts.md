# NET (Cloudflare) — Paso 2: knock-outs mecánicos (HECHO-only) · v2 tras el verificador

**Fecha:** 2026-12-01 · **Fuente:** filings EDGAR en `_trabajo_2026-12-01/edgar_txt/` (CIK 1477333) · **Verificación adversarial:** `_trabajo_2026-12-01/candadoA/verificador_paso2.md` (sus correcciones prevalecen y están aplicadas aquí). La v1 queda sellada intacta (sello nº6).
**Contexto de gobierno:** la tesis se ejecuta por orden de Felipe («quiero la tesis hazla», sello nº5), con el J5 del Paso 1 registrado como FALLIDO y la fila 23 exceptuada.

## Resultado

**DISPARA el KO de SBC (> 50% del FCF ajustado ≥3 años).** Las condiciones (a) y (b) son robustas. La (c), «sin tendencia decreciente», **admite dos lecturas**: la del matiz del propio gate, que se aplica aquí, la cumple; la literal sobre el cociente no la cumpliría. El KO de ROIC también se cumple en GAAP, pero es **el mismo hecho** que el de SBC y no un segundo knock-out. Ninguno es estructural: son métricos y se re-evalúan una vez al año.

**Robustez del veredicto:** si Felipe prefiriera la lectura literal de (c), el knock-out no dispararía y el proceso pasaría al Paso 3. Aun así la salida seguiría siendo NO, porque el círculo de competencia está FALLIDO y sin un Paso 1 nuevo no se puede emitir COMPRAR. La lectura de (c) cambia el motivo del NO, no el NO.

| # | Knock-out | Resultado | Dato | {documento, sección, fecha} |
|---|---|---|---|---|
| 1 | VIE | NO | Delaware, propiedad directa | 10-K FY25, portada, 2026-02-26 |
| 2 | **SBC > 50% FCF ajustado ≥3a** | **DISPARA** (con la lectura del matiz en la condición c) | SBC/FCF de la empresa: **229,3%** (2023) · **202,8%** (2024) · **173,3%** (2025) · **175,6%** TTM 3T26 · 9M25 203,5% → 9M26 198,5%. Sin recompras. | FCF: 10-K FY25 l.2594-2595 (119.464 / 166.915 / 260.562 miles); 8-K 2026-11-05 l.847 (9M 161.118 / 222.538) · SBC: 10-K FY25 estado de flujos l.3204-3205 (273.989 / 338.461 / 451.454); 10-Q 3T26 l.1559 (441.742 / 327.829) |
| 3 | ROIC < WACC estructural ≥3a | Se cumple en GAAP; es el mismo hecho que el KO-2 | Resultado operativo GAAP negativo 2019-2025 (2019-21 solo en XBRL, DEGRADADO; no hace falta para el umbral de 3 años); TTM 3T26 −384,8 M (−223,1 M sin reestructuración). Owner earnings −154,5 / −171,5 / −190,9 M (2023-25): empeoran esos tres años. TTM −243,4 M **con** la reestructuración (≈123 M de caja de despidos + 36 M de SBC); sin ella ≈−84 M, que **mejora** (INFERENCIA del verificador de la Capa 1; corrección del 1-dic) | 10-K FY25 l.2684; 10-K FY24 l.2523; 8-K 2026-11-05 l.745 |
| 4 | Restatement | NO | El 10-K/A solo añade la Parte III | 10-K/A FY25, nota explicativa, 2026-04-29 |
| 5 | Concentración >50% | NO | Ningún cliente >10% de los ingresos en 2023-25 | 10-K FY25 l.1547 |
| 6 | Solvencia inminente | NO | Caja + valores 5.128,7 M frente a **4.500 M de principal** en convertibles (2.000 de 2030 + 2.500 de 2031; 4.441,9 M es valor contable). La línea de crédito de 400 M **tiene** covenant de apalancamiento neto máximo, sin disposiciones y en cumplimiento. Sin going concern | 8-K 2026-11-05 Ex. 99.1; 10-Q 3T26 l.3547 y l.2027-2034 |

## Las tres condiciones del KO-2 (`knockouts.md`, gate 6)
- **(a) >50% durante ≥3 años:** se cumple, de 3,5 a 4,6 veces el umbral. Ninguna definición razonable de FCF ajustado baja del 50%. El mínimo hallado es 63,4%, y solo con un denominador que vuelve a sumar el propio SBC. Con solo el CFO, sin capex, da 74,9%.
- **(b) Sin recompras compensatorias:** se cumple. No hay programa de recompras. Los capped calls solo compensan la dilución de los convertibles (en 2026, 2,207 M de acciones emitidas por conversión y 1,418 M devueltas), nunca la del SBC. Dilución real ≈2,0-2,3% anual; el 76% sale del SBC (INFERENCIA del verificador).
- **(c) Sin tendencia decreciente:** es el punto discutible.
  - *A favor de que NO se cumpla (lectura literal del cociente):* el cociente bajó tres ejercicios auditados seguidos (229 → 203 → 173%). En 2026, con periodos comparables, está plano o baja (TTM 175,6%; 9M 203,5 → 198,5%), y sin la reestructuración sería 117%. El SBC normalizado sobre ingresos cae en 9M26 frente a 9M25 (≈18-19% frente a 21,9%; el 18,7% del primer verificador no se reproduce, el de la Capa 1 recalcula 18,2%: cifra DEGRADADA).
  - *Por qué se aplica la otra lectura:* el matiz del gate dice qué tiene que bajar: «SBC alto en fase de expansión… es costo de construcción SI luego **declina** o se **neutraliza con recompras**». Es el SBC, no el cociente. El SBC crece a un 28,4% anual compuesto (2023-25), al ritmo de los ingresos (29,3%), y se queda en 21,1% / 20,3% / 20,8% de los ingresos. La bajada del cociente viene del denominador: margen de FCF de 9 a 12% e intereses cobrados sobre la caja de los convertibles (23,7 → 45,3 → 101,3 M). Sin esos intereses, el cociente operativo está plano en 286% / 278% / 283% (INFERENCIA).
  - *Precedente de la casa* (`Universo_QG60_2026-09-06/03_Eliminadas_KnockOut.csv`): TTD (89 → 77 → 62%) y WDAY (100 → 74 → 69 → 59%) quedaron eliminadas con cocientes claramente decrecientes, y AMZN también fue eliminada por este knock-out. Leer (c) como «cociente decreciente» solo para NET rompería la coherencia del catálogo.
  - **Corrección de la v1:** la v1 decía que el cociente «volvió a subir en 2026» y que el SBC creció «+52%». Las dos cosas están **refutadas**. La primera comparaba 9 meses con un año completo. La segunda incluía un cargo puntual de PSU de 19,6 M en el 3T26 y una reversión de 12,7 M en la base del 3T25; normalizado, el SBC sube ≈+14% a +21% (+20,7% sin restar los 8,3 M de SBC de reestructuración del 3T26; ≈+14% restándolos) frente a +39,2% de los ingresos.
- **La regla Amazon no aplica:** es un filtro de admisión al universo para tecnológicas sin FCF probado (NET tiene FCF positivo desde 2023), no una excepción al gate 6.
- **Decisión pendiente de Felipe (la propongo, no la impongo):** ratificar la lectura de (c) que se usa aquí, «lo que debe bajar es el SBC», como regla escrita del catálogo. Hoy no tiene métrica ni ventana definidas, y con otra lectura el resultado cambiaría.

## KO-3 (ROIC), corregido
La excepción de «fase de inversión con retornos incrementales visibles» no se sostiene. El margen incremental GAAP es ≈0% y el beneficio del dueño empeora cada año. Además, el margen operativo non-GAAP es **14,5% a doce meses**, plano desde 2024 (14% en 2024 y 2025). La v1 citaba 17,5%, que es un solo trimestre. Como la pérdida GAAP es casi entera el SBC, el KO-3 no añade información al KO-2.

## Condición de re-entrada (escrita en la v1, antes de mirar el precio; sin cambios)
NET vuelve al Paso 2 cuando dos ejercicios fiscales completos seguidos tengan SBC (estado de flujos) < 50% del FCF de la propia empresa, o cuando las recompras netas compensen la dilución durante dos años. Primera lectura posible: 10-K FY2026 (≈feb-2027). `[CADUCA: 2027-03-15]`.
