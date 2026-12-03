# Revisión 3 — Proyecto 15, PRUEBA §9–§10 (frontera en k = ⌈λ⌉ y `lean/Borde.lean`)

Fecha: 2026-12-03. Alcance: PRUEBA.md l. 110–150, `exp13`, `exp14` y `lean/Borde.lean`.

Script: `experimentos/revision_3.py`, con la salida en `experimentos/revision_3_salida.txt`. El código es propio:
- G se calcula con `gammainc` en 40 dígitos;
- los intervalos usan una enclosure directa de G/m² y de su derivada, no la de `exp14`.

**Veredicto general.**
- La Prop. 12, el Teorema 13 y el término A son correctos.
- `Borde.lean` compila, es fiel, y su hipótesis condicional está declarada con honestidad.
- Hay un **problema de cita (C1)**: el Teorema 13 y la corrección A no se siguen de Szegő–Watson, que sólo da 1/3 < θ_n < 1/2. Hace falta $\theta_n\to1/3$, y para A hace falta $\theta_n=1/3+O(1/n)$. Eso está en otra fuente (ver abajo).
- Hay dos observaciones menores sobre cifras (O1).

---

## Prop. 12 (l. 113–119)

| Afirmación | Veredicto |
|---|---|
| Para 2 ≤ k ≤ 200, G(·,k) tiene un único cero en (k−1, k), con G > 0 a la izquierda y G < 0 a la derecha | **Confirmado.** <br>• Para los 199 valores de k: exactamente un cambio de signo en 399 puntos interiores, más la raíz a 40 dígitos. <br>• **Intervalos propios** para k ∈ {2, 3, 5, 10, 20, 40, 100, 200}: G > 0 en [k−1, λ*−10⁻⁶], G < 0 en [λ*+10⁻⁶, k] y (G/m²)′ < 0 en [λ*−10⁻⁶, λ*+10⁻⁶]. <br>• Las cajas encierran s (suma finita) y r (suma parcial más la cola geométrica) por monotonía, y G/m² y su derivada (con s′ = −1 − sδ, r′ = 1 − rδ) se evalúan con aritmética de intervalos directa. Son entre 211 y 799 cajas por k. <br>• No reproduje los 199 valores con intervalos; para eso está `exp14`. |
| La equivalencia C1− > C1+ ⟺ k − λ > c_k | **Correcto.** G > 0 en (k−1, λ*) es lo mismo que k − λ > c_k. |
| c_2, c_10, c_40, c_100 y c_200 (pedidos) | **Recalculados**, junto con c_3, c_5 y c_20: <br>c_2 = 0,602450903, c_3 = 0,642333424, c_5 = 0,679913370, **c_10 = 0,715239383**, **c_20 = 0,738826392**, c_40 = 0,754893744, c_100 = 0,768780005, c_200 = 0,775660863. <br>Todos coinciden con la l. 119 **redondeando** a 5 cifras. **O1:** la l. 119 dice "cifras exactas del encierro" con "…", pero c_10 = 0,71523… y c_20 = 0,73882… si se truncan. Las cifras del texto (0,71524… y 0,73883…) están redondeadas, no truncadas: corregir los dos valores o quitar el "…". |
| La franja de falla para k = 2 es λ ∈ (1,397…, 2) y contiene a λ = 3/2 | **Correcto:** 2 − c_2 = 1,3975491. |
| [N] c_k crece en k y c_k < c_∞ | **Confirmado** para k = 2..200 (numérico, no intervalos). |

## Teorema 13 (l. 121–130)

| Afirmación | Veredicto |
|---|---|
| c_∞ = (3π−4)/(6π−12) = 0,791989… | **Correcto** (0,7919897323). |
| (2t+1)λ + t² + t y xa − λb = t/2 + mα(2λ+t) | **Correcto** (sympy). |
| G/λ = (2t+1)/4 − (t + 2/3)/π + O(λ^{−1/2}) | **Correcto.** El límite simbólico, con λm² = 1/(2π) y α = 2/3 + t, da f(t) (sympy). <br>Numérico: √λ·\|G/λ − f(t)\| ≤ 0,180 para k = 10², 10⁴ y 10⁶ y t ∈ {−0,9; −0,5; −0,2; −0,05}, o sea que el error es O(λ^{−1/2}) con constante ≈ 0,18. <br>El único término de orden λ^{−1/2} es −mt/2. |
| El cero de f es t_∞ = (8−3π)/(6π−12), y 1 + t_∞ = c_∞ | **Correcto** (sympy). f′ = 1/2 − 1/π > 0. |
| El paso 2: a = a(x) − ∫ₓ^λ π_x, con π_x(u)/π_x(x) = 1 + O(1/x) y α = τ_x + t + O(1/x) | **Correcto.** Necesita **τ_x → 2/3, es decir θ_x → 1/3**: ver C1. |
| La uniformidad en t ∈ [−1, 0] y la conclusión | **Correcto.** |

## La corrección A (l. 132–134)

- **A = π(3π−8)/(6√(2π)(π−2)²) = 0,2283671…: correcto.** Es $-t_\infty\pi/((\pi-2)\sqrt{2\pi})$: el término −mt/2, con m ≈ (2πk)^{−1/2}, desplaza el cero en $t_\infty m/(2f')$, y $f'=(\pi-2)/(2\pi)$.
- **Numérico propio:** √k(c_∞ − c_k) vale 0,24271; 0,23210; 0,22946; 0,22871; 0,22847 y 0,22840 para k = 10 a 10⁶. A 10⁶ coincide con A a 1,7·10⁻⁵. Además k(c_k − c_∞ + A/√k) → −0,0335, como dice el texto: la corrección siguiente es O(1/k).
- **Qué hace falta de θ_n.** Para A, el error de α tiene que ser O(1/x), así que hace falta θ_n − 1/3 = O(1/n). Para el Teorema 13 alcanza con θ_n → 1/3.

**C1 (cita, importante).** El texto atribuye "τ_x → 2/3" (l. 124) y "θ_n − 1/3 = O(1/n)" (l. 132) a Szegő y Watson. Pero:
- **Szegő (1928) y Watson (1929) prueban la desigualdad 1/3 < θ_n < 1/2**, que no implica θ_n → 1/3.
- Watson estudia además θ(x) como función de variable real. Según la fuente secundaria (arXiv math/0411282, §6), tiene una representación integral θ(x) = 1/3 + ½∫₀^∞ e^{−xt}ξ′(t+1)dt, de la que sale θ_n − 1/3 = O(1/n). No pude ver el original para confirmarlo.
- **La forma refinada de Ramanujan, θ_n = 1/3 + 4/(135(n + k_n)) con 2/21 < k_n < 8/45, fue probada por Flajolet, Grabner, Kirschenhofer y Prodinger**, "On Ramanujan's Q-function", J. Comput. Appl. Math. 58 (1995) 103–116. Lo dice Hirschhorn (Fibonacci Quart. 53(1), 2015), entre otros.
- Esa forma da directamente 0 < θ_n − 1/3 < 4/(135(n + 2/21)) = O(1/n), con constante explícita.
- **Recomendación:**
  - citar FGKP 1995 para θ_n → 1/3 y θ_n = 1/3 + O(1/n), en las l. 121, 124 y 132, y mantener Szegő–Watson para el Teorema 5;
  - con esa cita, el rótulo de la corrección A puede pasar de "[D si …]" a [D];
  - conviene leer FGKP para confirmar el enunciado exacto.
- Control numérico: k_n ∈ [0,09527; 0,14810] ⊂ (2/21, 8/45) para n = 1..2000, y θ_n ∈ (1/3, 1/2) en el mismo rango.

## `lean/Borde.lean` (§10, l. 143–150)

- **Compilación:** `lake env lean proyectos/15-stein-poisson-colas/lean/Borde.lean` da exit 0, en 1 min 03 s, sin errores ni `sorry`. `#print axioms` da `[propext, Classical.choice, Quot.sound]` tanto para `borde_uno` como para `borde_condicional`.
- **Fidelidad:**
  - `pmf`, `F`, `Fbar`, `C1minus` y `C1plus` son idénticas a `Contraejemplo.lean`, que ya se revisó contra el Lema 4.1(iii).
  - `borde_de_G`: con λ = j+1 y k = j+2, de b > 0 y ab − n·m·(a − b) > 0 se obtiene C1+ < C1−. Es exactamente G/n > 0 del Teorema 5.
  - `pmf_sq_le` usa `Stirling.le_factorial_stirling`.
  - `borde_uno` usa e > 2,7182818283 (`Real.exp_one_gt_d9`), de donde sale e > 8/3.
  - En `borde_condicional`, π > 3,14 alcanza para (2/3)(2/3+2l)·4 < 2πl con l ≥ 2: 0,947·l ≥ 1,894 > 16/9.
- **La hipótesis condicional es honesta:**
  - `borde_condicional (n) (hn : 2 ≤ n) (θ) (hθ : F n (n−1) + θ·pmf n n = 1/2) (h1 : 1/3 < θ) (h2 : θ < 1/2)` es literalmente la definición de θ_n de Ramanujan más la desigualdad de Szegő–Watson para ese n.
  - Como pmf > 0, hθ determina θ de forma única, así que no se puede elegir otro θ "a medida".
  - Las hipótesis son satisfacibles, porque son el teorema clásico; no es vacuo.
  - El docstring y PRUEBA §10 declaran el carácter condicional.
  - Detalle: h2 (θ < 1/2) sólo se usa para τ > 1/2, es decir para la positividad. La prueba también funcionaría con θ < 1.
- **Sugerencia:** agregar un corolario que exprese la dependencia como una única hipótesis nombrada, por ejemplo `def SzegoWatson : Prop := ∀ n ≥ 1, ∃ θ, F n (n−1) + θ·pmf n n = 1/2 ∧ 1/3 < θ ∧ θ < 1/2`, y el teorema `SzegoWatson → ∀ n ≥ 1, C1plus n (n+1) < C1minus n (n+1)`. Así se lee de un vistazo qué falta para que sea incondicional.

## Resumen de veredictos
- **Prop. 12: correcto.** Re-verificado con intervalos propios en 8 valores de k y numéricamente en los 199. Los c_k están confirmados; dos cifras de la l. 119 están redondeadas, no truncadas (O1).
- **Teorema 13: correcto**, pero hay que corregir la cita: θ_n → 1/3 no sale de Szegő–Watson (C1).
- **A: correcto**, y el numérico converge a A. El dato que necesita (θ_n = 1/3 + O(1/n)) es de FGKP 1995, no de la desigualdad de Szegő–Watson.
- **Borde.lean:** compila, es fiel, y la hipótesis está bien declarada.
