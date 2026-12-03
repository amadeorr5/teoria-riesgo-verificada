# 18 — Juegos de solvencia con saltos hacia arriba ≥ 2

**Estado:** Chequeo de novedad (03/12/2026).
**Inicio:** 2026-12-03 (radar R1)

## Enunciado
Juego de solvencia: fortuna n ∈ ℕ; en cada ronda se elige una acción de un conjunto finito A; cada acción es una ley racional sobre ganancias enteras en {−ℓ, …, m}; se minimiza la probabilidad de ruina (llegar a ≤ 0). Existen estrategias óptimas deterministas sin memoria σ: ℕ>0 → A.
- **Pregunta abierta (GLMOW 2026):** con m ≥ 2, ¿existe siempre una σ óptima computable? ¿Es decidible la unicidad?
- **Subpregunta atacable:** ℓ = 1, m ≥ 2: ¿hay siempre una óptima ultimadamente periódica?

## Novedad / estado del arte
Ver PLAN.md, R1.

## Plan de la demostración
1. Cotejar la fuente y buscar trabajos posteriores.
2. ℓ = 1, m = 2, dos acciones: calcular la óptima con aritmética exacta y buscar patrones.

## Estado de la formalización
- Nada todavía.

## Decisiones
- 2026-12-03: se abre como proyecto 18 (prover, tras cerrar la ronda de R28).

## Fuentes
- Guilmant, Luca, Mayr, Ouaknine, Worrell, *On Periodic and Aperiodic Optimal Strategies in Solvency Games*, arXiv:2609.19438.
