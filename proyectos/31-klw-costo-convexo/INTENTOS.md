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

## Intento 2 (2026-12-03): caracterización general
- car01: cono de las f válidas sobre toda F en la grilla {0..m−1} (n = 3), por dualidad de LP.
  - Aparecen artefactos de la red: d periódico, por ejemplo (1,0,1,0,…) o (1,1,2,1,1,2,…), que corresponden a cuadráticas más funciones periódicas en ℤ.
  - Hacen falta soportes no reticulares.
- Familia de 3 puntos (p,p,r)+(p,r,r)+(q,q,q) contra (p,q,r): la condición es Φ(p,q,r) ≥ 0. e^x la cumple siempre (el mínimo en q da sinh² s), así que no alcanza.
- Clave: cúmulos chicos más un acoplamiento esférico (Arquímedes) y un desarrollo de segundo orden.
  - Con k = n−1, toda JM da E f(c−X), y rotar el polígono regular da Δ < 0 si f'' no es constante (car03).
  - Para todo 2 ≤ k ≤ n−1, con dos centros: Q(r) = −W₁r + W₂(r² − (n−1))/2, y Q′(1) = C(n−3,k−2)(B − A) por Pascal (car04).
- Teorema D:
  - (a) válida ⇒ la parte absolutamente continua de f'' es constante, con puntos de Alexandrov;
  - (b) con k = n−1, válida ⇔ cuadrática, molificando, porque ahí la condición es lineal.
  - Abierto con 2 ≤ k ≤ n−2: f'' con parte singular.
- La exploración numérica del eliptopo (car02) se descartó: la construcción con dos centros la vuelve innecesaria.

## Intento 3 (2026-12-03): parte singular de f'' (Teorema E, `caracterizacion/SINGULAR.md`)
- Primero (car05, h = 1): con f = x² + x₊ y el acoplamiento "comonótono" (cúmulo de p con desplazamiento −(k−1)V) no hubo brecha. Con x² + 10x₊ (equivale a h = 1/10) sí: brechas exactas certificadas para (n,k) = (4,2), (5,2), (5,3), (6,3).
- car06: en {−1,0,1} hay contraejemplos con (x−t)₊ para todo 4 ≤ n ≤ 8 y 2 ≤ k ≤ n−2, pero sin una familia uniforme.
- Teorema E [D, sin revisión]: si f'' tiene parte singular no nula, hay F = (1/n)Unif[p ± (k−1)h] + ((n−1)/n)Unif[p′ ± h], n-CM, en la que ninguna JM es óptima, para todo 2 ≤ k ≤ n−1. Clave: en el acoplamiento comonótono los grupos con el cúmulo de p suman exactamente el punto singular a; toda JM tiene ahí E|W_L| ≥ c* > 0 por compacidad, y la masa singular (ν(B(a,r))/r → ∞, Rudin 7.15) le gana al orden h².
- Con (D1) da la caracterización completa en 𝓕_U′ (anchos libres): válida ⟺ cuadrática, para todo 2 ≤ k ≤ n−1. En 𝓕_U (anchos iguales) queda abierto con 3 ≤ k ≤ n−2 y parte singular; con k = 2 está cerrado.
- Descartado: el argumento por "blow-up" a x₊ (cierre de la validez por límites) funciona para átomos, pero no para parte singular continua; la prueba directa lo hace innecesario.

## Intento 4 (2026-12-03): anchos iguales (Teorema E′, `caracterizacion/ANCHOS_IGUALES.md`)
- Elegí esto antes que el proyecto 25 (NWUE/DMRL con segundo momento) porque la construcción estaba al alcance.
- Idea: poner k−1 cúmulos en p (no uno). Los grupos A ∪ {j} suman exactamente el punto singular a si los k−1 desplazamientos de A suman −Y (acoplamiento esférico, |w| = 1) y todos los de B valen Y. Todos los anchos son iguales, así que F ∈ 𝓕_U.
- La cota para toda JM: c* = min Σ_j E|W_j| > 0, porque W_j ≡ 0 obliga a U_B constante = Y y (n−k)Y = 0.
- Teorema E′ [D, sin revisión]: en 𝓕_U, para todo 2 ≤ k ≤ n−1, válida ⟺ cuadrática. Prueba la conjetura de la §4 de la nota en 𝓕_U.
- car07 (LP exacto, certificados): brechas 8/15 (n = 5, k = 3 y n = 6, k = 3, M = 20); n = 6, k = 4 necesita M = 100 (152/45).
