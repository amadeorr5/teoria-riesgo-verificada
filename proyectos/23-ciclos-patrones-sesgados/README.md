# 23 — Ciclos no transitivos de patrones con moneda sesgada (carreras independientes)

**Estado:** En exploración (03/12/2026)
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

## Estado de la formalización
- Sin Lean por ahora.

## Decisiones
- 2026-12-03: elegido entre los ítems libres del radar (R3, R12 y R29 ya resueltos; R8 probablemente refutado en Zenodo; R20 con competencia anunciada). Es una pregunta explícita de sí o no, con estructura finita y certificable.

## Fuentes
- Riis, Paterson, arXiv:2601.16580v2 (fuente TeX leída: §IV, §VI, §VII y el apéndice del censo).
