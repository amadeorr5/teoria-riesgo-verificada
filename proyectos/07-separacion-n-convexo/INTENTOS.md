# Intentos — 07 separación n-convexa

## Intento 1 (2026-12-02): búsqueda por LP con la condición sobre Y en una grilla de t
- **Idea.** Elegir X al azar e Y como vértice del poliedro de las Y que dominan a X en el orden 4-wcx. Después, LP de existencia de Z (`exp01`).
- **Resultado.** Hubo "candidatos", pero eran inválidos: entre puntos de la grilla, E(X−t)₊³ ≤ E(Y−t)₊³ fallaba (mínimo ≈ −10⁻³).
- **Decisión.** Imponer el orden con coeficientes de Bernstein, que son exactos y lineales.

## Intento 2 (2026-12-02): pares con Bernstein (`exp02`) y redondeo (`exp03`)
- **Resultado.** Con N ≤ 4 no hubo candidatos en 300 pares. Con N = 5 y 6 hubo 12 y 14, infactibles en grillas de Z de hasta 1/128.
- **Problema.** Redondear X después de elegir Y volvía factible el LP: la infactibilidad depende de qué restricciones quedan activas.
- **Decisión.** Tomar X racional desde el principio y reconstruir Y como vértice exacto (`exp04`).

## Intento 3 (2026-12-02): par exacto y certificado de Farkas — **contraejemplo**
- **Qué se hizo.**
  - `exp04`: X = (3/50, 0, 11/20, 1/100, 19/50, 0) e Y = (0, 111/400, 0, 119/200, 1/20, 31/400), con el LP de Z infactible en las grillas 8, 32 y 64.
  - `exp05`: dual por LP, redondeado y verificado en forma exacta (Bernstein en [1,5]). Hay un certificado con μ en t = 5/2 y t = 3, y ninguna restricción 4-cx salvo el soporte.
  - `exp06`: certificado con racionales chicos, verificado con sympy.
  - `exp07`: certificado **global en ℝ**, con el término −300(51/50 − z)₊³ − (z−5)₊³; da val = 1467/2000000 > 0.
- **Lean.** `gen_lean.py` genera `lean/Contraejemplo.lean`, que compila sin `sorry` y con axiomas estándar. Contiene `momentos`, `orden_4wcx`, `psi_nopos` y `no_existe_Z` (para toda medida de probabilidad en ℝ).
- **Resultado [D, L].** La Conjetura 5.1 de Su–Guan–Zou–Hu es falsa para n = 4.
