# Intentos — Proyecto 31

## Intento 1 (2026-12-03): cotejo del enunciado y contraejemplos exactos
- Bajé el TeX de arXiv:2204.11438v4 (e-print `JM_final.tex`). La pregunta 4 está transcrita en el README.
  - La minimización es sobre todos los acoplamientos con marginales F, y M es un conjunto de probabilidades sobre 2^[n].
  - El teorema que cita la pregunta (`prop:average:var`, Teorema 4 en v4) pide F n-CM y M simétrico.
  - El Teorema 5 (`th:opt`) es el de unicidad, con media 0.
  - La lectura del radar es correcta.
- exp01: enumeré en exacto los vértices del politopo de órbitas (acoplamientos intercambiables). Reproduce el radar: 2/9 frente a 1/3, y 13/12 frente a 10/9. Con x², el mínimo coincide con el de las JM, como dice el Teorema 4.
- exp02: el cono exacto de f para n = 3, U{0,1,2} y k = 2 es Δ²f(2) ≤ Δ²f(1) + Δ²f(3).
- exp03 y exp05: certificados primal y dual racionales.
  - Valen para f estrictamente convexa, con f = (x−2)₊ + x²/4.
  - Valen para f = 3^x, con n = 4 y k = 3 (531/2 frente a 270), y para 2^x y 3^x con n = 3 en U{−2..2}.
  - Valen con M = todo 2^[n]: |x| con n = 3 en U{−1,0,2}, y (x−3/2)₊ con n = 4 centrada.
- exp04 y exp04b: barrido numérico. Con F ≥ 0 y f creciente, M = todo es trivial (la JM es óptima).
- Lean: el caso n = 3 en `lean/KLWPregunta4.lean`.
