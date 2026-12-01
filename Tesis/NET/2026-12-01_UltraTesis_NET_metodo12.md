# Ultra Tesis NET (Cloudflare) — método de 12 pasos · Capa 2 (expediente)

**Fecha:** 2026-12-01 · **Empresa:** Cloudflare, Inc. (NYSE: NET), CIK 1477333 · **Precio de referencia:** 319,50 USD (IBKR, 1-dic-2026, REALTIME, no es cierre) · **Posición:** ninguna (IBKR `get_account_positions`, 1-dic-2026; coincide con la declaración de Felipe).
**Artefacto narrado:** https://claude.ai/artifact/HKEACvMC71QQpmZs5HaTxB (privado) · **Capa 1:** `2026-12-01_NET_Capa1.md` · **Sellos:** `sellos_2026-11-30/SELLOS.md`.

> **Nota de gobierno.** Esta tesis se ejecutó por orden expresa de Felipe («quiero la tesis hazla», sello nº5), después de un dictamen que proponía detenerla en el Paso 1. Quedan registradas dos excepciones: *paso 1 · gate J5 · antes: STOP · después: tesis ejecutada · motivo: orden de Felipe*, y *paso 12 · fila 23 · antes: ningún expediente nuevo con caducidades vencidas abiertas · después: expediente NET abierto · motivo: el mismo*. La fila 23 prohíbe también *emitir veredictos nuevos*, no solo abrir expedientes. Que la orden de Felipe cubra el veredicto es lectura del asistente: **confirmación explícita pendiente**; sin ella, este documento es un borrador sin veredicto. Consecuencia fijada antes de investigar: el J5 cuenta como FALLIDO y la tesis no puede emitir COMPRAR sin un Paso 1 nuevo, escrito y sellado por Felipe. Ese Paso 1 queda marcado como posterior a esta lectura.

## 0. Veredicto

**NO, por knock-out métrico (SBC > 50% del FCF ajustado ≥3 años).** El proceso termina en el Paso 2. Seis campos:
| Campo | Valor |
|---|---|
| P_justo | No aplica: el gate duro del Paso 2 corta antes del Paso 9. El DCF inverso (§4) es contexto. |
| P_tramo1 | No aplica |
| Tamaño en %NAV | 0% (sin posición, sin compra) |
| Alternativa real | Lo que ya está en cartera o el efectivo; NET no compite por capital hasta que el knock-out se apague |
| Test de alcanzabilidad | No aplica |
| Caducidad | `[CADUCA: 2027-03-15]` · re-evaluación con el 10-K FY2026 |

**Test del hoy:** ¿la comprarías hoy, a este precio, con esta tesis? No. Hay un knock-out, falta el círculo de competencia y el precio exige crecer ~35% al año durante 10 años sin frenar.

**Robustez:** la condición (c) del knock-out admite dos lecturas. Con la literal no dispararía, pero el NO se mantiene por el círculo de competencia fallido. La lectura de (c) cambia el motivo del NO, no el NO.

## 1. Pasos 0 y 1 — inclinación, monólogo y círculo de competencia (sellos 1, 2, 4)
- Inclinación: «Inclinado a comprar». Monólogo: «gana dinero cobrando de las sucripciones por el servicio de alojamiento, dominios y heramientas digitales». Frase del Paso 1: «El mejor lugar para construis sitios web y eso va en aumento».
- Dictamen (`2026-12-01_NET_Paso1_dictamen_circulo.md`): **J5 FALLIDO**. La frase es un ranking más una tendencia, no un mecanismo. El monólogo describe el mecanismo de GoDaddy (alojamiento + dominios), no el de Cloudflare.
- Mecanismo real según el filing [HECHO]: ingresos «primarily from sales to our customers of subscriptions to access our network and products» (10-Q 3T26, «Components of Our Results of Operations»). Hay cuatro grupos de producto: application services (seguridad y rendimiento delante de webs y APIs), SASE (Zero Trust + servicios de red corporativa), developer services (Workers, almacenamiento, IA) y consumo (10-K FY25, Item 1). Los contratos con empresas duran de 1 a 3 años y la mayoría no se pueden cancelar; el pago por uso es mensual. El nivel gratuito usa capacidad ociosa y abarata el ancho de banda con los ISP (10-K FY25, Item 1, «Our Network»). La red no aloja la web del cliente: se pone delante de ella.
- Que Cloudflare Registrar venda dominios a precio de costo es **SUPUESTO** (descripción pública del producto, recordada de memoria). El 10-K solo lo lista como producto (l.1541) y no dice nada del precio. No sostiene nada en esta tesis.
- Sesgo observado: halo del consumidor con sustitución de empresa (GDDY → NET), con inclinación a comprar sellada antes de investigar.

## 2. Paso 2 — knock-outs (sello nº6 = v1; sello nº8 = v2 tras el verificador; detalle en `2026-12-01_NET_Paso2_Knockouts.md`)
| Knock-out | Resultado | Cifra clave | Fuente |
|---|---|---|---|
| SBC > 50% FCF ajustado ≥3a | **DISPARA** con la lectura del matiz en la condición (c); con la lectura literal no dispararía | 229,3% · 202,8% · 173,3% (2023-25) · 175,6% TTM 3T26; sin recompras; SBC ≈21% de los ingresos y plano | 10-K FY25 MD&A (FCF 119.464 / 166.915 / 260.562 miles USD); estado de flujos (SBC 273.989 / 338.461 / 451.454); 10-Q 3T26 l.1559 (SBC 9M 441.742); 8-K 5-nov-2026 (FCF 9M 222.538) |
| ROIC < WACC estructural ≥3a | Se cumple en GAAP; es el mismo hecho que el KO de SBC, no un segundo knock-out | EBIT GAAP −185,5 / −154,8 / −207,2 M (2023-25); TTM −384,8 M | 10-K FY25; 10-Q 3T26 |
| Concentración | No | Ningún cliente >10% de los ingresos en 2023-25 | 10-K FY25 l.1547 |
| Restatement | No | 10-K/A = solo Parte III | 10-K/A FY25 |
| VIE | No | Delaware | 10-K FY25 |
| Solvencia | No | Caja + valores 5.128,7 M; convertibles 4.500 M de principal; la línea de crédito de 400 M tiene covenant de apalancamiento (sin disposiciones, en cumplimiento) | 8-K 5-nov-2026; 10-Q 3T26 |

Verificación adversarial: `_trabajo_2026-12-01/candadoA/verificador_paso2.md` (resultado en §6).

## 3. Contexto de negocio (HECHO; no forma parte de un Paso 3 ejecutado)
- Ingresos: 287,0 (2019) → 2.167,9 M (2025); 3T26 782,5 M (+39% a/a); TTM 2.732,9 M; guía FY26 2.963-2.964 M (8-K 5-nov-2026).
- Clientes que pagan >100.000 USD anualizados: 2.756 (2023) → 3.497 (2024) → 4.298 (2025) → 5.006 (3T26). Clientes de pago: 332.466 (2025).
- Margen bruto GAAP 74,0% → 71,2% (3T25 → 3T26). Compras de equipo 15% → 16% de los ingresos; margen de FCF 13% → 10% (3T25 → 3T26).
- Margen operativo non-GAAP 4% (2022) → 9% (2023) → 14% (2024) → 14% (2025) → 14,5% TTM 3T26 (17,5% en el 3T26 aislado).
- Reestructuración de mayo de 2026: ≈20% de la plantilla, cargos de hasta 165 M (125 M en efectivo, 35 M en SBC) (10-Q 3T26, nota 15).
- SBC del 3T26: 167,6 M frente a 109,9 M en el 3T25 (+52,5% bruto). Normalizado (sin el cargo de PSU de 19,6 M del 3T26 ni la reversión de 12,7 M del 3T25): ≈+14% a +21% según se resten o no los 8,3 M de SBC de reestructuración del 3T26, frente a +39,2% de los ingresos (INFERENCIA).
- Acciones básicas medias: 326,3 M (2022) → 357,1 M (3T26), +9,4%. En circulación al 22-oct-2026: 325,1 M de clase A + 33,3 M de clase B. Doble clase accionarial.
- Convertibles: notas 2030 (jun-2025) y 2031 (ago-2026); las notas 2026 se pagaron (capped calls: 1,4 M de acciones recibidas y retiradas).

## 4. DCF inverso sobre beneficio del dueño (contexto, NO es Paso 9)
Script: `_trabajo_2026-12-01/valoracion/dcf_inverso.py` → `dcf_inverso.json`.
- Tasa (candado B, bottom-up de mercado): rf **4,93%** (UST 10a, Treasury 30-nov-2026, `mercado/ust_2026.csv`) · β **1,30** (Blume sobre la cruda de 60 meses 1,44, frente al SPY, Yahoo mensual; 36 meses: 1,30 cruda y 1,20 Blume) · ERP **4,20%** (Damodaran 1-oct-2026, último dato en el repo: **SUPUESTO de vigencia**, no actualizado hoy) → Ke 10,39%. La deuda pesa ≈4% del valor → **WACC ≈10,2%** (banda 9,2-11,2%).
- Base: ingresos TTM 2.732,9 M; beneficio del dueño TTM = FCF 322,0 − SBC 565,4 = **−243,4 M (−8,9% de los ingresos)**, que incluye la reestructuración (≈123 M de caja + 36 M de SBC); sin ella ≈−84 M (−3%); 379 M de acciones diluidas (guía 4T26); caja neta 628,7 M sobre el principal de los convertibles; EV ≈120,5 B.
- Crecimiento anual constante exigido durante 10 años (sin desaceleración, un supuesto generoso) para justificar 319,50 con g∞ 4%:

| Margen del dueño al año 10 | WACC 9,2% | WACC 10,2% | WACC 11,2% | Ingresos al año 10 (10,2%) |
|---|---|---|---|---|
| 20% | 37,1% | 40,5% | 43,7% | 82,1 B |
| 25% | 34,0% | 37,3% | 40,4% | 65,1 B |
| 30% | 31,4% | 34,7% | 37,7% | 53,8 B |
| 35% | 29,4% | 32,6% | 35,5% | 45,8 B |

Lectura: el precio da por hecho multiplicar por 17-30 los ingresos en una década, sin un solo año de frenado, y pasar de −9% a +25-35% de margen después del SBC. Sin clase de referencia (Paso 4 no ejecutado), esto se deja como pregunta y no como dictamen.

## 5. Pasos 3-11 — no ejecutados
El gate duro del Paso 2 prohíbe seguir cuando dispara un knock-out. No hay foso medido, scuttlebutt, motor de reinversión, lectura de gestión e incentivos (el DEF 14A 2026 está descargado y sin leer), percepción variante, pre-mortem, valoración ni monólogo final. **Lo que este análisis no sabe:** si la red de Cloudflare tiene un foso que justifique pagar el SBC como coste de construcción; cómo se reparten los ingresos entre seguridad, Zero Trust y plataforma de desarrollo (el filing no lo desglosa); qué incentivos tiene la gerencia para bajar el SBC; y cuál es la tasa base de empresas que crecieron >30% durante 10 años desde 2.700 M.

## 6. Control adversarial
El abogado del diablo es obligatorio antes de una COMPRA. Con un NO, el riesgo es el error de omisión, así que el control fue un `verificador` con contexto limpio y mandato de refutar el knock-out.
Informe: `_trabajo_2026-12-01/candadoA/verificador_paso2.md` (sello nº7). Resultado:
- **KO-2 CONFIRMADO, razonamiento CORREGIDO.** Cifras confirmadas en dos filings independientes: 229,3 / 202,8 / 173,3 / 198,5% (9M26). Ninguna definición razonable de FCF ajustado baja del 50% (mínimo 63,4%). Sin recompras. **Refutado:** que el cociente «volviera a subir» en 2026 (comparaba 9M con año completo) y el «+52%» del SBC (partidas puntuales). **Refutada también la etiqueta «sin ambigüedad»:** la condición (c) no tiene métrica ni ventana. La v2 la resuelve con el matiz del gate (lo que debe bajar es el SBC) y con el precedente TTD/WDAY/AMZN, y deja la ratificación a Felipe.
- **KO-3 CONFIRMADO**, pero es el mismo hecho que el KO-2. Non-GAAP: 14,5% TTM, no 17,5%.
- **KO-4, KO-5 y KO-6 CONFIRMADOS**; corrección del principal de los convertibles (4.500 M) y del covenant de la línea de crédito.

## 7. Re-entrada y caducidad
Se reabre cuando **dos ejercicios fiscales completos seguidos** tengan SBC (estado de flujos) < 50% del FCF de la empresa, o cuando las recompras netas compensen la dilución durante dos años. **Además** hace falta un Paso 1 nuevo, de Felipe y sellado. Primera lectura posible: 10-K FY2026. `[CADUCA: 2027-03-15]`.

## 8. Diario (Paso 12) — borrador para firma de Felipe
```
## 2026-12-01 · NET · NO — KNOCK-OUT SBC (Paso 2) + J5 FALLIDO (Paso 1) · sin posición (IBKR 1-dic) · ref. 319,50
**Tesis (≤5 frases):** [Felipe: con tus palabras]. Contexto: la empresa paga en acciones casi dos veces la caja libre que genera (SBC/FCF 173-229% en 2023-25, 199% en 9M26), sin recompras; el beneficio del dueño es negativo. Mi modelo del negocio era el de GoDaddy, no el de Cloudflare.
**Qué espero y para cuándo:** que el cociente SBC/FCF siga >50% en el 10-K FY2026 (≈feb-2027). [CADUCA: 2027-03-15]
**Falsable:** si FY2026 y FY2027 cierran ambos con SBC < 50% del FCF, este NO se reabre (no se convierte en compra automática).
**Sesgo que podría estar operando:** [Felipe]. Observado: halo del consumidor con sustitución de empresa; anclaje al momento (+62% en el año).
```
