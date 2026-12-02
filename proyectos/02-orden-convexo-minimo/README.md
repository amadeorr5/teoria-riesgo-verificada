# 02 — Orden convexo mínimo con marginales de conteo

**Estado (02/12/2026):** fases 1–3 hechas. Contraejemplos unimodales sin mínimo convexo (el más chico en {0..5}) y un ejemplo binomial con mínimo, todos certificados en Lean sin `sorry`. Borrador de nota en `nota/`. **Falta:** que Amadeo confirme los enunciados (punto de control) y teoría para las conjeturas C1 (log-cóncavas), C2 (homogéneas unimodales) y C3 (decrecientes heterogéneas).
**Inicio:** 2026-11-30

## Enunciado
Dadas marginales de conteo $F_1,\dots,F_n$ de la familia de Panjer (binomial, Poisson, binomial negativa), ¿cuándo existe una dependencia cuya suma $S_0$ sea mínima en orden convexo entre todas las sumas posibles? Es el problema abierto OP11 de Wang (2015), MF-OP-018 en formal-mathfin, restringido a conteos.

## Novedad / estado del arte
Ver `BITACORA.md`. Problema general abierto. El caso de conteos de Panjer no aparece tratado.

## Plan
1. LP exacto (racional) y barrido de parámetros.
2. Contraejemplo certificado en Lean, o teorema para una familia (binomial).
3. Nota: *Letter* en EAJ, o artículo en IME / Dependence Modeling.

**Actualización (02/12/2026, noche):**
- **Teorema A demostrado** (`teorema_L2.md`): con pmf decrecientes en {0,1,2}, la suma mínima convexa existe para todo n (C3 con L ≤ 2).
- Las conjeturas H y DJM2 quedaron **refutadas** (INTENTOS 13 y 16). La conjetura vigente para el cuerpo es DJM3 (intervalos de niveles).
