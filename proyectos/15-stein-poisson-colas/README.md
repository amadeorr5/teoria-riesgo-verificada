# 15 — Constantes de Stein para colas de la Poisson (Conjetura 4.2 de Liu–Xia)

**Estado:** En exploración (03/12/2026).
- Conjetura refutada en k = ⌈λ⌉, con un contraejemplo de forma cerrada: λ = 3/2, k = 2, G = 2,75E − 12,5E² < 0 con E = e^{−3/2}, lo que equivale a e^{3/2} < 50/11.
- Reformulación exacta como cota inferior de un cociente de Mills (Lema 1).
- La versión corregida (k ≥ λ+1) está probada para k ≥ [(λ+1) + √((5λ+1)(λ+1))]/2 (Prop. 2), la mitad del umbral de Lu–Tan–Xia.
- Falta la ventana central λ+1 ≤ k < ese umbral.

**Inicio:** 2026-12-03 (radar R27)

## Enunciado
Y ~ Poisson(λ), h = 1[k,∞), y f es la solución de Stein λf(j+1) − jf(j) = h(j) − P(Y ≥ k). Liu–Xia definen C1−(λ,k) = sup_{i≤k−1}|Δf(i)|/P(Y≥k) y C1+(λ,k) = sup_{i≥k}|Δf(i)|/P(Y≥k).
- **Conjetura 4.2 (Liu–Xia, JAP 2020):** C1− > C1+ para todo k > λ, con una brecha que crece exponencialmente en k − λ.
- **Lo que se ataca:**
  - (a) Refutación en k = ⌈λ⌉.
  - (b) La versión corregida: C1− > C1+ para todo entero k ≥ λ + 1.
  - (c) La frontera en k = ⌈λ⌉: c_k → 3/4.

## Novedad / estado del arte
- Lu–Tan–Xia (MCAP 2026, Prop. 1) la prueban para k ≥ (λ+1) + √((λ+1)(5λ+1)). Lo tomo del radar; falta cotejarlo con el paper.
- Según OpenAlex, nadie más la trata. El survey *Methods of Poisson approximation* (Probab. Surveys 2026) no se pudo leer: hay que confirmar que no la refuta.
- El contraejemplo y el patrón (falla sólo en k = ⌈λ⌉) son del radar del 02/12/2026 (`relevamientos/radar/r27.md`, `lx*.py`).

## Plan de la demostración
1. Reformulación algebraica, G > 0 ⟺ (⋆) [hecho, PRUEBA §1].
2. Contraejemplo exacto y certificable en Lean (e^{3/2} < 50/11) [en papel, PRUEBA §2; falta Lean].
3. (⋆) lejos de la media [hecho para k ≥ umbral/2 de LTX, PRUEBA §3]. Siguiente paso: con más términos de la serie, la zona de desvíos moderados x − λ ≫ √λ.
4. La ventana central x − λ = O(√λ), donde el margen absoluto de (⋆) tiende a π/2 − 4/3 ≈ 0,2375. Hacen falta cotas de tipo Ramanujan–Szegő (θ_n ∈ (1/3, 1/2)) para λ real, a partir de la representación integral r = λ∫_{−1}^0 e^{x log(1+u) − λu}du, s = λ∫_0^∞(…).

## Estado de la formalización
- Todavía nada en Lean. El primer objetivo es el contraejemplo: G(3/2, 2) < 0 a partir de e³ < (50/11)².

## Decisiones
- 2026-12-03: se abre como proyecto 15 (prover R10, por indicación del coordinador). Primero refutación + versión corregida; nota corta.

## Fuentes
- Q. Liu, A. Xia, *On moderate deviations in Poisson approximation*, J. Appl. Probab. 57(3) (2020) 1005–1027, arXiv:1906.10016, §4.
- Y. Lu, Y. Tan, C. H. Xia, *Relative Error of Scaled Poisson Approximation for Tail Distributions via Stein's Method*, MCAP (2026), arXiv:1810.04300, §2.4.
