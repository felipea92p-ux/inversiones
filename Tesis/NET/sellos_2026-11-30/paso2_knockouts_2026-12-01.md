# NET (Cloudflare) — Paso 2: knock-outs mecánicos (HECHO-only)

**Fecha:** 2026-12-01 · **Fuente:** filings EDGAR descargados en `_trabajo_2026-12-01/edgar_txt/` (CIK 1477333) · **Antes de este paso no se calculó ninguna valoración.**
**Contexto de gobierno:** la tesis se ejecuta por orden de Felipe («quiero la tesis hazla», sello nº5), con el J5 del Paso 1 registrado como FALLIDO y la fila 23 exceptuada.

## Resultado

**DISPARA un knock-out sin ambigüedad (SBC > 50% del FCF ajustado ≥3 años). Un segundo (ROIC < WACC estructural ≥3 años) dispara en GAAP, aunque la excepción de "fase de inversión" es discutible.** Según el gate duro del Paso 2, el proceso termina aquí y se archiva con fecha. Ninguno de los dos es estructural: son métricos y se re-evalúan una vez al año (`knockouts.md`, «Registro de descartadas»).

| # | Knock-out | Resultado | Dato | {documento, sección, fecha} |
|---|---|---|---|---|
| 1 | Estructura VIE | NO | Delaware, propiedad directa | 10-K FY25, portada, 2026-02-26 |
| 2 | **SBC > 50% FCF ajustado ≥3a, sin recompras, sin tendencia decreciente** | **DISPARA** | SBC / FCF de la empresa: **229%** (2023: 274,0/119,5) · **203%** (2024: 338,5/166,9) · **173%** (2025: 451,5/260,6) · **199%** (9M 2026: 441,7/222,5). Recompras de acciones: 0 en 2024, 2025 y 2026 (solo se retiraron 1,4 M de acciones vía capped calls al vencer los bonos de 2026). Acciones medias básicas: 333,7 M (2023) → 357,1 M (3T26), **+7%**. Tendencia: el cociente bajó de 2023 a 2025 y **volvió a subir en 2026**. El SBC en dólares creció **+52%** a/a en el 3T26 (167,6 frente a 109,9), contra +39% de los ingresos. | FCF: 10-K FY25, MD&A «Free Cash Flow», tabla de 3 años, 2026-02-26 · 8-K 2026-11-05 Ex. 99.1, conciliación de FCF · SBC: estado de flujos de efectivo del 10-K FY25 y del 10-Q 3T26 (l.1559: 441.742 frente a 327.829), 2026-11-05 · Acciones: XBRL `WeightedAverageNumberOfSharesOutstandingBasic` |
| 3 | **ROIC < WACC estructural ≥3a** | **DISPARA en GAAP** (la excepción de fase de inversión se examina abajo) | Resultado operativo GAAP **negativo los 7 años 2019-2025** (−185,5 / −154,8 / −207,2 M en 2023-25) y TTM 3T26 **−384,8 M** (incluye la reestructuración del 2T26). NOPAT < 0 → ROIC < 0 frente a cualquier WACC. | 10-K FY25, estado de resultados, 2026-02-26 · 10-Q 3T26, 2026-11-05 · XBRL `OperatingIncomeLoss` |
| 4 | Restatement | NO | El 10-K/A del 29-abr-2026 solo añade la Parte III (ítems 10-14); no reexpresa cifras | 10-K/A FY25, nota explicativa, 2026-04-29 |
| 5 | Concentración de cliente >50% | NO | «No single customer accounted for more than 10% of our revenue» en 2023, 2024 y 2025 | 10-K FY25, Item 1 (l.1547), 2026-02-26 |
| 6 | Solvencia inminente (going concern / covenant) | NO | Sin going concern. Caja + valores 5.128,7 M frente a convertibles ≈4,44 B (2030 y 2031, sin covenants financieros de mantenimiento) | 8-K 2026-11-05 Ex. 99.1 · 10-Q 3T26, nota de deuda |

## Por qué el KO-2 no se salva con sus propias excepciones

`knockouts.md` gate 6 pide tres condiciones a la vez: (a) >50% durante ≥3 años, (b) sin recompras compensatorias, (c) sin tendencia decreciente.
- (a) Se cumple con un margen de 3 a 4 veces el umbral en los cuatro periodos.
- (b) Se cumple: no hay programa de recompras y el número de acciones sube cada trimestre.
- (c) **Es el único punto discutible.** De 2023 a 2025 el cociente bajó (229 → 203 → 173%) y en 2026 volvió a subir (199%). Aun extrapolando la mejor pendiente (−28 pp/año), tardaría unos 4 años en bajar del 50%. Una tendencia que no cruza el umbral en el horizonte de la tesis no cumple el espíritu de la excepción. El matiz de `knockouts.md` («SBC alto en fase de expansión… SI luego declina o se neutraliza con recompras») tampoco aplica: en 2026 el SBC no declina y no se neutraliza.
- Precedente interno: este knock-out es «el único mecanismo que EFECTIVAMENTE disparó en producción (CRWD, DDOG…)», según la Refundación §5. Son dos empresas del mismo tipo (software de seguridad e infraestructura de alto crecimiento).

## Por qué el KO-3 es más débil que el KO-2

La excepción de `knockouts.md` gate 4 («fase de inversión con retornos incrementales visibles») tiene un argumento real. El margen operativo *non-GAAP* subió de 4% (2022) a 9% (2023), 14% (2024) y 17,5% (3T26), y la pérdida GAAP se explica casi entera por el SBC. Pero eso convierte el KO-3 en el mismo problema que el KO-2: la «inversión» no es capex ni gasto de crecimiento que se apague, sino retribución recurrente pagada en acciones. Si se acepta la excepción del KO-3, el KO-2 sigue disparando. **El KO-2 es el que manda.**

## Condición de re-entrada (escrita ahora, antes de mirar el precio)

NET vuelve al Paso 2 cuando **dos ejercicios fiscales completos seguidos** tengan SBC (estado de flujos) < 50% del FCF de la propia empresa, o cuando las recompras netas compensen la dilución durante dos años. Primera lectura posible: 10-K FY2026 (≈feb-2027), para la serie FY26-FY27. Con la tendencia de 2026 no se espera antes del 10-K FY2028. `[CADUCA: 2027-03-15]` (re-evaluación anual con el 10-K FY2026; NO por knock-out métrico).
