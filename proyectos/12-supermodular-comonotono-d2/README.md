# 12 — Cota comonótona en orden supermodular, d = 2, sin media finita (Côté–Wang)

**Estado:** Pregunta abierta respondida afirmativamente: en papel, con el núcleo en Lean sin `sorry`. Revisada (c8b5d93); correcciones aplicadas.
**Inicio:** 2026-12-02

## Enunciado
C. Côté, R. Wang, *On convex order and supermodular order without finite mean*, Insurance Math. Econom. 128 (2026) 103234, arXiv:2502.17803. En d ≥ 3, X ≤_sm X^co falla. La pregunta abierta es si en d = 2 vale (X, Y) ≤_sm (X^co, Y^co) para toda φ supermodular con esperanzas bien definidas (o finitas), sin media finita.

## Resultado (detalle en `TEOREMA.md`)
- **Sí [D].** (X^ct, Y^ct) ≤_sm (X, Y) ≤_sm (X^co, Y^co) para cualesquiera X, Y ∈ L⁰, y por lo tanto también con ≤_sm^†.
- La prueba tiene dos pasos:
  - potenciales Borel ψ ≤ a ⊕ b con igualdad en la diagonal, construidos à la Rockafellar [L];
  - el corolario de Simons (1977), que el paper demuestra en L⁰.
- **Corolario [D].** X^ct ≤_sm X en toda dimensión cuando existe la versión contramonótona; el paper sólo lo tenía con ≥ 3 componentes no degeneradas.
- Novedad rebajada: el paso de Simons es el argumento de truncación de Schachermayer–Teichmann (2009) y BGMS (2009). **Pendiente para Amadeo:** revisar Cambanis–Simons–Stout (1976) antes de afirmar nada.
- 2026-12-03: según la reformulación de Kołodziejek (2018, Teo. 2.2), CSS (1976) ya da la cota si E φ(X, y₀) y E φ(x₀, Y) son finitas. Lo nuestro es sacar esa condición, sólo para los extremos (TEOREMA §7). El original sigue sin leerse.
- 2026-12-03: borrador de nota en inglés (`nota/`, DRAFT) y apunte de estudio (`apunte/`).
- Sigue abierto [C] si ≤_sm = ≤_sm^◇ en (L⁰)² para pares no extremos.

## Formalización
- `lean/Potenciales.lean` (namespace `SupermodD2`): `cyc_nonpos`, `pot_paso`, `potencial`, `pot_medible`, `existen_potenciales`. Sin `sorry`.
- Fuera de Lean: la reducción por cuantiles y el corolario de Simons.

## Experimentos
- `exp01_potenciales.py`: potenciales por Bellman-Ford en grillas al azar; 0 fallas en 400.

## Decisiones
- 2026-12-02: se formaliza sólo el núcleo determinístico. Simons en L⁰ requiere teoría de esperanzas extendidas que no está en Mathlib.
- 2026-12-02: no se redacta mail a los autores; lo decide Amadeo.

## Fuentes
- Côté–Wang, fuente LaTeX de arXiv:2502.17803 (versión del 27/02/2026), Secs. 1, 4 y 5; numeración de la fuente de arXiv, contadores globales por tipo, leída el 02/12/2026.
- S. Simons, *An unexpected expectation*, Ann. Probab. 5 (1977), citado a través del Cor. 1 de Côté–Wang (no leído en el original).
