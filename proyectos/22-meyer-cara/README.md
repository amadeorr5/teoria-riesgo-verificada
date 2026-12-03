# 22 — ¿Hay medidas de riesgo v-Meyer que no sean γ-SD-consistentes para ningún γ?

**Estado:** Resuelto (03/12/2026) [D], sin revisión independiente. "None do" es cierta para toda v ∈ 𝒰(ℝ). Todo v-Meyer es b*(v)-SD-consistente, donde b*(v) = sup R_v si R_v es continua. Si R_v es continua, v-Meyer ⇔ (sup R_v)-Meyer, y si sup R_v = ∞ sólo queda el peor caso, lo que extiende el Thm `thm:unbounded`. Prueba en `PRUEBA.md` §3 (en revisión), chequeo numérico en `experimentos/exp01_*`. Adenda `PRUEBA_SUP.md` (sin revisión): con un paso puntual, v-Meyer ⇔ (sup R_v)-Meyer para **toda** v ∈ 𝒰(ℝ), y la versión con b*(v) falla si b* < sup R_v (ejemplo de Pompeiu).
**Inicio:** 2026-12-03 (radar R11)

## Enunciado
Laudage & Liebrich, *Meyer risk measures*, arXiv:2509.24747 v2, después del Thm (MARA): "Whether there exist v-Meyer risk measures that are not also λ-SD-consistent for some λ ∈ ℝ remains open, although our results tentatively suggest that none do." Las medidas de riesgo son monetarias (antítonas y cash-aditivas) sobre 𝒳 = L^∞, y v ∈ 𝒰(ℝ).

## Plan
1. Lema de ventanas: por la cash-aditividad, consistencia con ≤_v equivale a consistencia con cada orden trasladado ≤_{v(·+m)}.
2. Ver qué v quedan fuera y atacar ese caso.
3. (Hecho) Cerrar el caso Γ(v) = −∞ con ventanas chicas y ruina del jugador en finitos pasos, con holgura y dominancia estocástica.

## Decisiones
- 2026-12-03: se elige R11 frente a R18 (enunciado vago: "closed form ... challenging, not our focus") y a R6(b) (cómputo pesado; límite de 2 CPU).

- 2026-12-03: el caso Γ(v) = −∞ no da contraejemplo. La cadena local con holgura evita la falta de continuidad de ρ y da el teorema completo.
- 2026-12-03: corregido el marco. La fuente pide v dos veces derivable, no C², así que se define b*(v) por intervalos.

- 2026-12-03: la [C] de R_v discontinua se resuelve en un archivo aparte (`PRUEBA_SUP.md`), para no tocar `PRUEBA.md` mientras está en revisión.

## Fuentes
- arXiv:2509.24747 v2 (fuente TeX leída el 2026-12-03).
