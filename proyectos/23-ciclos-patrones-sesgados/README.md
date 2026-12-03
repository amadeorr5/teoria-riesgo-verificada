# 23 — Ciclos no transitivos de patrones con moneda sesgada (carreras independientes)

**Estado:** Resultado probado y revisado (03/12/2026): nota DRAFT y apunte listos, pendientes de la lectura de Amadeo. Resultado parcial: sin ciclos cerca de 1/2 para longitudes ≤ 20 [D] (`PRUEBA.md`); para todo L [D] con el Lema Q débil probado en `LEMA_Q.md` (revisado): la longitud mínima de un ciclo tiende a ∞ cuando p → 1/2. La familia (C, 1ⁿ, 1^a01^b) no cubre un intervalo hacia 1 [N].
**Inicio:** 2026-12-03 (radar R17)

## Enunciado
Riis & Paterson, *Coin flipping and waiting times paradoxes: why fair coins are exceptional*, arXiv:2601.16580v2 (05/10/2026), Open Question 44.
- Cada jugador mira su propia sucesión i.i.d. de una moneda con P(1) = p, y gana quien ve primero su patrón. Los empates se sortean.
- Win(A > B) = P(W_A < W_B) + ½ P(W_A = W_B), donde W_A y W_B son independientes.
- **Pregunta:** ¿para todo p ≠ 1/2 existen patrones finitos A, B, C con A → B → C → A (cada uno gana con probabilidad > 1/2)? Si es así, ¿cómo depende de p la longitud mínima?

## Novedad / estado del arte
- El paper prueba que con p = 1/2 no hay ciclos, porque la dominancia estocástica da un preorden total.
- Certifica 16 familias de ciclos con longitudes ≤ 8, todas en ventanas angostas de p, y prueba que no hay ciclos con longitudes ≤ 4.
- arXiv:2601.16580 v2 es del 05/10/2026, verificado el 03/12/2026.

## Plan
1. Calculadora de Win para muchos patrones a la vez (autómata KMP más cola geométrica) y censo en una grilla de p.
2. Mirar la cobertura de (1/2, 1) por longitud y buscar familias paramétricas.
3. Analizar el régimen cerca de p = 1/2 (perturbación) y cerca de p = 1.

## Resultados (ver `PRUEBA.md`; `INTENTOS.md`, intentos 2 y 3)
- **Teorema [D, L ≤ 20].** Cerca de 1/2, "gana" es un orden débil estricto: primero E[W] en 1/2; dentro de cada clase de bordes, el orden lexicográfico de (d_L, d_{b_k}, …, d_{b_1}), con d_b = 2·(unos del prefijo b) − b. No hay ciclos. Para todo L [D] con `LEMA_Q.md` (Lema Q débil: raíz dominante, Rouché, contorno): la longitud mínima de un ciclo tiende a ∞ cuando p → 1/2.
- Versión anterior (intento 2, reemplazada):
- **Proposición [D + N].** Para L ≤ 12 existe η_L > 0 tal que, para p ∈ (1/2 − η_L, 1/2 + η_L), la relación "gana" sobre los patrones de longitud ≤ L es un orden débil estricto (clave lexicográfica: rango en 1/2, después la derivada g dentro de cada clase de bordes). Por lo tanto no hay ciclos. Los dos chequeos numéricos están en `exp04`/`exp06`; η_L no es explícito; la familia #6 del paper da η_6 ≤ 0,0074.
- **Conjetura [C].** Lo mismo vale para todo L, así que la longitud mínima de un ciclo tiende a ∞ cuando p → 1/2.
- **[N]** Las ventanas de (C, 1ⁿ, 1^a01^b) con |C| ≤ 5 y n ≤ 14 son islas de ancho ≲ 2·10⁻³ en [0,72; 0,85], con huecos ≥ 5·10⁻³. No cubren un intervalo.

## Estado de la formalización
- Sin Lean por ahora.

## Decisiones
- 2026-12-03: elegido entre los ítems libres del radar (R3, R12 y R29 ya resueltos; R8 probablemente refutado en Zenodo; R20 con competencia anunciada). Es una pregunta explícita de sí o no, con estructura finita y certificable.

## Fuentes
- Riis, Paterson, arXiv:2601.16580v2 (fuente TeX leída: §IV, §VI, §VII y el apéndice del censo).
- Atribución a Blom (1984), cotejada en la fuente TeX de Riis–Paterson v2: en la introducción hablan de "Blom's fair-source theorem", y antes de la prueba del Teorema de orden total dicen "The stochastic-order statement is due to Blom". La Prop. 48 es su prueba coeficiente a coeficiente.
