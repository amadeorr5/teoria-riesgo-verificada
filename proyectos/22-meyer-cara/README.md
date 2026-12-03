# 22 — ¿Hay medidas de riesgo v-Meyer que no sean γ-SD-consistentes para ningún γ?

**Estado:** Resuelto y revisado (03/12/2026) [D, N]. En un espacio sin átomos, para toda v ∈ 𝒰(ℝ): v-Meyer ⇔ (sup R_v)-SD-consistente; si sup R_v = ∞, sólo queda el peor caso. Revisión independiente en `revision.md` (a6e21e8), correcciones aplicadas en 7f73e8f. Sin átomos es esencial (ejemplo de dos puntos del revisor, [N]). Paquete: `nota/` (borrador en inglés) y `apunte/` (español). Abierto [C]: dominios I ≠ ℝ.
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
