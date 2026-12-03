# 18 — Juegos de solvencia con saltos hacia arriba ≥ 2

**Estado:** Cerrado (03/12/2026, decisión del coordinador): la subpregunta es trivial y ya está en BKSV 2008; el caso general (ℓ, m ≥ 2) queda fuera del alcance actuarial y no se explora.
- **La subpregunta del radar (ℓ = 1, m ≥ 2) es trivial** y ya está en sustancia en Berger–Kapur–Schulman–Vazirani (2008).
  - Con pérdidas de a lo sumo 1, la acción de menor raíz primaria es óptima en toda fortuna: p_opt(n) = θ*^n.
  - Las óptimas son exactamente las estrategias que usan sólo acciones con φ_A(θ*) = 1. La óptima es computable y la unicidad es decidible (PRUEBA, Prop. 1).
- Lo abierto de verdad es ℓ ≥ 2 con m ≥ 2.
**Inicio:** 2026-12-03 (radar R1)

## Enunciado
Juego de solvencia: fortuna n ∈ ℕ; en cada ronda se elige una acción de un conjunto finito A; cada acción es una ley racional sobre ganancias enteras en {−ℓ, …, m}; se minimiza la probabilidad de ruina (llegar a ≤ 0). Existen estrategias óptimas deterministas sin memoria σ: ℕ>0 → A.
- **Pregunta abierta (GLMOW 2026):** con m ≥ 2, ¿existe siempre una σ óptima computable? ¿Es decidible la unicidad?
- **Subpregunta atacable:** ℓ = 1, m ≥ 2: ¿hay siempre una óptima ultimadamente periódica?

## Novedad / estado del arte
- GLMOW (arXiv:2609.19438, fuente TeX leída el 03/12/2026), l. 197 y 1131: "Computability of optimal strategies remains an open question in the general case with gains in {−ℓ,…,m} for m > 1". Resuelven (ℓ,1): ultimadamente periódica si ℓ = 2, aperiódica posible si ℓ = 3, computable siempre. Si la óptima es única, es computable para todo (ℓ, m).
- La API de arXiv ("solvency games") no muestra trabajos posteriores.
- BKSV 2008 (FSTTCS, LIPIcs 2): Teorema 8 (estrategia del rico) y Lema 10 (a_A subarmónica). Con ℓ = 1 la cota a ≤ p ≤ λ^{−l}a se vuelve igualdad y su argumento da la Prop. 1 directamente. **No es resultado nuevo.**

## Plan de la demostración
1. Cotejar la fuente y buscar trabajos posteriores.
2. ℓ = 1, m = 2, dos acciones: calcular la óptima con aritmética exacta y buscar patrones.

## Estado de la formalización
- Nada todavía.

## Decisiones
- 2026-12-03: se abre como proyecto 18 (prover, tras cerrar la ronda de R28).

## Fuentes
- Guilmant, Luca, Mayr, Ouaknine, Worrell, *On Periodic and Aperiodic Optimal Strategies in Solvency Games*, arXiv:2609.19438.
