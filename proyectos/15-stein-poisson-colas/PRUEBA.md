# Proyecto 15: prueba en papel

Notación: Y ~ Poisson(λ), π_n = P(Y = n), k ≥ 2 entero, x = k − 1, a = P(Y ≤ x), b = P(Y ≥ x+1) = 1 − a, m = π_x.
Además r = b/m = Σ_{j≥1} λ^j x!/(x+j)! y s = a/m = Σ_{j=0}^{x} x!/((x−j)! λ^j), una suma finita.
Marcas: [D] demostrado, [N] numérico, [C] conjetura.

## 1. Reformulación
Según Liu–Xia, Lema 4.1(iii) (cotejado en el PDF el 03/12/2026: C1± = F(k−1)/(kπ_k)·(1 − ·), con F(k−2)λ/(F(k−1)(k−1)) en C1− y F̄(k+1)k/(F̄(k)λ) en C1+), C1− > C1+ ⟺ λF(k−2)/((k−1)F(k−1)) < kF̄(k+1)/(λF̄(k)), con F(n) = P(Y ≤ n) y F̄(n) = P(Y ≥ n).

**Lema 1 [D].** C1− > C1+ ⟺ G > 0, donde
 G := [(x−λ)(x+λ) + x]·ab − λm·[xa − λb].
Si además x ≥ λ, también ⟺ **(⋆) r > λxs/(λ² + cs)**, con c = x(x+1) − λ² > 0.
*Prueba.* F(k−2) = a − m y F̄(k+1) = b − π_k, con kπ_k = λm. Multiplicando por k(k−1)ab·λ > 0, la desigualdad queda k(k−1)(b − π_k)a > λ²(a − m)b. Se reordena como (k(k−1) − λ²)ab > λm[(k−1)a − λb], que es G > 0 porque k(k−1) − λ² = (x−λ)(x+λ) + x. Dividiendo por m² queda G/m² = s(cr − λx) + λ²r, y G/m² > 0 se despeja en (⋆). □
*Chequeos:* el signo de G coincide con la forma de lx.py en 300/300 pares al azar (`exp01`). También coincide con C1− − C1+ calculados resolviendo la ecuación de Stein directamente, en 15/15 pares a ambos lados de la frontera (`exp04`).

## 2. Contraejemplo
**Proposición 3 [D, salvo el Lema 4.1(iii) de Liu–Xia].** Con λ = 3/2 y k = 2 (k > λ), C1− < C1+.
*Prueba.* x = 1, E = e^{−3/2}, a = (5/2)E, m = (3/2)E, b = 1 − (5/2)E. Entonces G = −ab/4 − (9/4)E·(a − (3/2)b) = 2,75E − 12,5E². Esto es < 0 ⟺ E > 11/50 ⟺ e³ < (50/11)² = 20,661…, que vale porque e³ = 20,0855…. □
(Directo: C1− = 0,444444 < C1+ = 0,470663; `exp04`. **En Lean:** `lean/Contraejemplo.lean`, teorema `contraejemplo`, sin `sorry`.) Con k = 2 y λ ∈ (1, 2), G(λ) es explícita en λ y e^{−λ}, y la falla ocurre exactamente para λ > λ₂ ≈ 1,40 [N].

## 3. La versión corregida lejos de la media
**Proposición 2 [D].** Si λ > 0 y k ≥ [(λ+1) + √((5λ+1)(λ+1))]/2, entonces C1− > C1+.
*Prueba.* El umbral implica x ≥ λ, así que vale (⋆). Hay dos cotas:
- r > λ/(x+1) + λ²/((x+1)(x+2)), quedándose con dos términos de una serie positiva.
- λxs/(λ² + cs) < λx/c.
Basta entonces (λ/(x+1))(1 + λ/(x+2)) ≥ λx/c, es decir (x+2+λ)c ≥ x(x+1)(x+2), que se reduce a x(x+1) ≥ λ(x+2+λ). La raíz positiva es x* = [(λ−1) + √((5λ+1)(λ+1))]/2, y k = x + 1. □
*Comparación:* el umbral de Lu–Tan–Xia (según el radar) es (λ+1) + √((λ+1)(5λ+1)), exactamente el doble del de acá. `exp03`: 75.000 pares por encima del umbral, sin fallas.

## 4. Lo que falta: la ventana central [N, C]
`exp02`: el margen de (⋆) se hace mínimo en x = λ. Ahí r − λxs/(λ²+cs) vale 0,103; 0,146; 0,176; 0,209; 0,228 y 0,232 para λ = 3; 8; 20; 100; 1000 y 3000.
- **Heurística:** con Ramanujan, P(Y ≤ λ) ≈ 1/2 + (2/3)m, así que r − s ≈ −4/3 y s²/λ ≈ π/2. Por lo tanto el margen tiende a π/2 − 4/3 ≈ 0,2375. Es positivo pero de orden 1 frente a r, s ~ √λ, y la prueba necesita precisión de segundo orden (tipo θ_n de Ramanujan–Szegő) para λ real y x ≥ λ.
- En la cola lejana con λ chico, el margen relativo es ≥ 1,3 % (λ = 0,3); esa zona se cubre extendiendo la Prop. 2 con más términos.
