# 21 — Mezclas de cuantiles de escalas de una misma ley decreciente (versiones débiles de la conjetura de Chen–Liu–Liu–Wang)

**Estado:** (i) y (iii) refutadas para **todo n ≥ 2** (03/12/2026), en papel, con aritmética exacta y la aritmética en Lean. n = 2 revisado (revision.md, a84d308, correcciones aplicadas); n ≥ 3 (`PRUEBA_n3.md`) revisado (revision_2.md, da4ea74). La conjetura principal (Λ = 𝟙𝟙ᵀ/n) también falla para todo n ≥ 2.
**Inicio:** 2026-12-03 (radar R4)

## Enunciado
Clase M_D: leyes con densidad decreciente en su soporte; "decreciente" se lee como **no creciente** (los ejemplos escalonado y uniforme lo necesitan; el de U² es estrictamente decreciente). D_n(F₁,…,F_n) son las leyes de X₁+…+X_n con X_i ~ F_i y dependencia libre. F^a es la ley de aX. Texto exacto de la fuente (arXiv:2007.12338 v2, Sección 9, Conjecture 1; `\label{conj4}` en el TeX) en `PRUEBA.md` §0.
- (i) Si γ ≺ λ en ℝ₊ⁿ, D_n(F^{λ₁},…,F^{λ_n}) ⊂ D_n(F^{γ₁},…,F^{γ_n}).
- (iii) Si λ ∈ Δ_n, D_n(F^{nλ₁},…,F^{nλ_n}) ⊂ D_n(F,…,F).

## Resultado (ver `PRUEBA.md`)
- **Lema 1 [D]:** la masa atómica máxima de X+Y en c es ∫ min(g₁(x), g₂(c−x)) dx, y se alcanza.
- **Teorema [D, núcleo en L]:** sea F la ley de U² (densidad 1/(2√x), continua y estrictamente decreciente). Para todo a ∈ (0,2) con a ≠ 1 y 0 < c ≤ min(a, 2−a), la masa atómica máxima en c es √(2c)(√(1+s)−1)/s en D₂(F^a, F^{2−a}), con s = √(a(2−a)), y es (2−√2)√c en D₂(F,F). La primera es estrictamente mayor. Por lo tanto (iii) falla con n = 2 para **todo** λ ≠ (1/2,1/2), y (i) falla con γ = (1,1).
- **Ejemplo escalonado [D, exacto]:** f = 2 en [0,1/4) y 2/3 en [1/4,1], a = 1/2, c = 1/2. La masa en c es 5/9 a la izquierda y 1/3 a la derecha.
- **Uniforme [D, exacto]:** D₂(U[0,2/3], U[0,4/3]) ⊄ D₂(U,U). La izquierda pone masa 15/16 en {2/3, 5/4}; la derecha, a lo sumo 5/6. Responde de manera negativa la pregunta de la fuente para uniformes con n = 2.
- **n ≥ 3 [D] (`PRUEBA_n3.md`):** F con densidad α en [0,s) y β en [s,1], s = 1/(2(n−1)), λ = (s,…,s,1/2), c = ns. La derecha cumple P(ΣX = c) ≤ nβ/2 (algún x_i ∈ [s,c]). La izquierda alcanza β[(n−1)(1−s)+s] (colas útiles con cabezas comonótonas). La diferencia es β[(n−3)/2 + 1/(2(n−1))] > 0. Para n = 3, con α = 3 y β = 1/3, da 7/12 contra 1/2. Verificado en exacto para n ≤ 8, con Monte Carlo para n = 3 y el LP reticular converge a las dos cotas.

## Novedad / estado del arte (chequeo del 03/12/2026)
- He, Zenodo doi:10.5281/zenodo.24669508 (30/11/2026), refuta la conjetura principal y (ii) con dos leyes distintas. Usa la misma técnica de un átomo y deja (i) y (iii) explícitamente "unresolved" (según la revisión, a84d308).
- Las 14 citas en OpenAlex (radar, 02/12/2026) y una búsqueda web del 03/12/2026 no muestran nada sobre (i) ni (iii). La versión publicada (Math. Finance) no la leí; según He, ahí es la Conjetura 9.1.

## Estado de la formalización
- `lean/Contraejemplo.lean`:
  - `nucleo` e `izquierda_gt_derecha`: la desigualdad entre las formas cerradas, para todo a ≠ 1;
  - `escalonado`: 5/9 > 1/3.
- `lean/NMayor3.lean`: cubre **sólo** la desigualdad final (`izq_gt_der_n`: la diferencia es positiva para todo n ≥ 3 y β > 0) y α ≥ β (`alpha_ge_beta`). La cota de la unión, la construcción y la capacidad están en papel.
- Cota óptima para β (observación de la revisión 2): β ≤ 1/(n(1−s)). Con n = 3 da 7/9 contra ≤ 2/3.
- La reducción de la medida (Lema 1) no está formalizada.

## Decisiones
- 2026-12-03: paquete de lectura. `nota/main.tex` (inglés, DRAFT, 3 págs.): Lema del átomo, Teorema U² (n = 2, todo a ≠ 1, c ≤ min(a, 2−a)), ejemplo escalonado, uniformes (15/16 > 5/6) y familia para n ≥ 3. La revisión cubre n = 2 (`revision.md`) y n ≥ 3 (`revision_2.md`); el recuadro de la nota lo dice (actualizado el 2026-12-03). `apunte/apunte_mezclas_cuantiles.tex` (castellano, 4 págs.). Refs. exportadas de doi.org el 2026-12-03; capítulos de Rüschendorf 2013 verificados en Crossref.
- 2026-12-03: se elige R4 (entre R4, R6, R11 y R18) porque las versiones restantes admiten un test computable (masas atómicas por LP exacto en celdas) y un contraejemplo sería definitivo.
- 2026-12-03: el test de un átomo que compara suprema sobre c (`exp01`) era incorrecto, porque el átomo tiene que estar en el mismo c. Corregido en `exp02`–`exp04`.

## Fuentes
- Chen, Liu, Liu, Wang, Math. Finance 32 (2022), doi:10.1111/mafi.12323; arXiv:2007.12338 v2.
- He, Zenodo, doi:10.5281/zenodo.24669508.
- Wang & Wang (2016), condición media-longitud (citada en la fuente).
