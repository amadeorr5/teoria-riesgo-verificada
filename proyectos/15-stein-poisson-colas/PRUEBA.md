# Proyecto 15: prueba en papel

Notación: Y ~ Poisson(λ), π_n = P(Y = n), k ≥ 2 entero, x = k − 1, a = P(Y ≤ x), b = P(Y ≥ x+1) = 1 − a, m = π_x.
Además r = b/m = Σ_{j≥1} λ^j x!/(x+j)! y s = a/m = Σ_{j=0}^{x} x!/((x−j)! λ^j), una suma finita.
Marcas: [D] demostrado, [N] numérico, [C] conjetura.

## 1. Reformulación
Según Liu–Xia, Lema 4.1(iii) (cotejado en el PDF el 03/12/2026: C1± = F(k−1)/(kπ_k)·(1 − ·), con F(k−2)λ/(F(k−1)(k−1)) en C1− y F̄(k+1)k/(F̄(k)λ) en C1+), C1− > C1+ ⟺ λF(k−2)/((k−1)F(k−1)) < kF̄(k+1)/(λF̄(k)), con F(n) = P(Y ≤ n) y F̄(n) = P(Y ≥ n).

**Lema 1 [D].** C1− > C1+ ⟺ G > 0, donde
 G := [(x−λ)(x+λ) + x]·ab − λm·[xa − λb].
Si además c := x(x+1) − λ² > 0 (en particular si x ≥ λ), también ⟺ **(⋆) r > λxs/(λ² + cs)**. (Revisión: alcanza con c > 0, que es lo que hace falta para despejar.)
*Prueba.* F(k−2) = a − m y F̄(k+1) = b − π_k, con kπ_k = λm. Multiplicando por k(k−1)ab·λ > 0, la desigualdad queda k(k−1)(b − π_k)a > λ²(a − m)b. Se reordena como (k(k−1) − λ²)ab > λm[(k−1)a − λb], que es G > 0 porque k(k−1) − λ² = (x−λ)(x+λ) + x. Dividiendo por m² queda G/m² = s(cr − λx) + λ²r, y G/m² > 0 se despeja en (⋆). □
*Chequeos:* el signo de G coincide con la forma de lx.py en 300/300 pares al azar (`exp01`). También coincide con C1− − C1+ calculados resolviendo la ecuación de Stein directamente, en 15/15 pares a ambos lados de la frontera (`exp04`).

## 2. Contraejemplo
**Proposición 3 [D].** Con λ = 3/2 y k = 2 (k > λ), C1− < C1+.
*Prueba.* x = 1, E = e^{−3/2}, a = (5/2)E, m = (3/2)E, b = 1 − (5/2)E. Entonces G = −ab/4 − (9/4)E·(a − (3/2)b) = 2,75E − 12,5E². Esto es < 0 ⟺ E > 11/50 ⟺ e³ < (50/11)² = 20,661…, que vale porque e³ = 20,0855…. □
(Directo: C1− = 0,444444 < C1+ = 0,470663; `exp04`. **En Lean:** `lean/Contraejemplo.lean`, teorema `contraejemplo`, sin `sorry`.) Con k = 2 y λ ∈ (1, 2), G(λ) es explícita en λ y e^{−λ}, y la falla ocurre exactamente para λ > λ₂ ≈ 1,40 [N].

*El contraejemplo no depende del Lema 4.1(iii)* (observación de la revisión, `revision.md` §1). Sólo usa la convención del paper, que dice textualmente "we set f(0) = f(1) and f(j) = 0 for j < 0".
- Con esa convención, Δf(0) = 0, así que sup_{i≤1}|Δf(i)| = |Δf(1)|. Esto sale de los valores explícitos f(1) y f(2) de la solución de Stein y da C1−(3/2, 2) = 4/9.
- Por otro lado, sup_{i≥2}|Δf(i)| ≥ Δf(2), y Δf(2)/P(Y ≥ 2) es exactamente la fórmula cerrada de C1+, que vale 0,470663….
- Por lo tanto C1− < C1+ sin usar las partes (ii) ni (iii) del Lema 4.1. La revisión lo confirmó resolviendo la ecuación de Stein por separado.

## 3. La versión corregida lejos de la media
**Proposición 2 [D].** Si λ > 0 y k ≥ [(λ+1) + √((5λ+1)(λ+1))]/2, entonces C1− > C1+.
*Prueba.* El umbral implica x ≥ λ, así que vale (⋆). Hay dos cotas:
- r > λ/(x+1) + λ²/((x+1)(x+2)), quedándose con dos términos de una serie positiva.
- λxs/(λ² + cs) < λx/c.
Basta entonces (λ/(x+1))(1 + λ/(x+2)) ≥ λx/c, es decir (x+2+λ)c ≥ x(x+1)(x+2), que se reduce a x(x+1) ≥ λ(x+2+λ). La raíz positiva es x* = [(λ−1) + √((5λ+1)(λ+1))]/2, y k = x + 1. □
*Comparación (corregida tras la revisión):* Lu–Tan–Xia enuncian su Prop. 1 con el umbral (λ+1) + √((λ+1)(5λ+1)).
- Su propia prueba (Apéndice) usa las mismas dos cotas y termina en k² − (λ+1)k − λ(λ+1) > 0, que da exactamente el umbral de acá.
- O sea, **la prueba de LTX ya da la mitad del umbral que enuncian**: perdieron un factor 2 al escribir el enunciado. La Prop. 2 no es una mejora propia.
- Lo nuevo de esta sección es la forma (⋆) del Lema 1.
`exp03`: 75.000 pares por encima del umbral, sin fallas.

## 4. Lo que falta: la ventana central [N, C]
`exp02`: el margen de (⋆) se hace mínimo en x = λ. Ahí r − λxs/(λ²+cs) vale 0,103; 0,146; 0,176; 0,209; 0,228 y 0,232 para λ = 3; 8; 20; 100; 1000 y 3000.
- **Heurística:** con Ramanujan, P(Y ≤ λ) ≈ 1/2 + (2/3)m, así que r − s ≈ −4/3 y s²/λ ≈ π/2. Por lo tanto el margen tiende a π/2 − 4/3 ≈ 0,2375. Es positivo pero de orden 1 frente a r, s ~ √λ, y la prueba necesita precisión de segundo orden (tipo θ_n de Ramanujan–Szegő) para λ real y x ≥ λ.
- En la cola lejana con λ chico, el margen relativo es ≥ 1,3 % (λ = 0,3); esa zona se cubre extendiendo la Prop. 2 con más términos.

## 5. El borde k = λ + 1 con λ entero
**Teorema 5 [D, con Szegő–Watson].** Para todo entero n ≥ 1, con λ = n y k = n + 1, vale C1− > C1+.
*Prueba.*
- Ramanujan define θ_n por P(Y ≤ n−1) + θ_n π_n = 1/2. Szegő (1928) y Watson (1929) probaron que 1/3 < θ_n < 1/2.
- Con x = n, m = π_n y τ := 1 − θ_n ∈ (1/2, 2/3), se tiene a = 1/2 + τm y b = 1/2 − τm. Como x = λ, G = n[ab − nm(a − b)] = n[1/4 − τ²m² − 2nτm²].
- Entonces G > 0 ⟺ 1/4 > m²τ(τ + 2n). Por Stirling, n! ≥ √(2πn)(n/e)ⁿ, así que m² ≤ 1/(2πn); y τ < 2/3. Basta (2/3)(2/3 + 2n)/(2πn) ≤ 1/4, es decir 16/9 ≤ n(2π − 16/3), que vale para n ≥ 2.
- Para n = 1: ab − m(a − b) = (3e − 8)/e² > 0. □

*Numérico* (`exp06`): θ_n = 0,3591; 0,3473; …; 0,33336 para n = 1, 2, …, 1000. El margen 1/4 − m²τ(τ+2n) va de 0,021 a 0,0378 y tiende a 1/4 − 2/(3π) ≈ 0,0378.

## 6. Reducción al borde por monotonía en λ
Se fija x = k − 1 y se mueve λ ∈ (0, x]. Valen a′ = −m, b′ = m y m′ = mδ, con δ = (x−λ)/λ. Por lo tanto r′ = 1 − rδ, s′ = −1 − sδ y (s/r)′ = −(r+s)/r² = −1/(mr²).

**Lema 6 [D].** Sea H := G/(mb) = cs + λ² − λx·s/r. Entonces H′ = −2λs − c(1 + sδ) + 2λ − x s/r + λx(r+s)/r², y
 Q := H′/(λs) = −2 − cδ/λ + [(2λ − c)/λ + x/r]/s + (x/r²)(1 − r/λ).
(Se deriva con las fórmulas de arriba; `exp06` y `exp10` lo confirman contra diferencias finitas con error de 10⁻³⁸.)

**Proposición 7 (reducción) [D].** Supongamos que H es decreciente en λ sobre R_x = {λ ≤ x : λ(x+2+λ) > x(x+1)}. Entonces **C1− > C1+ para todo λ > 0 y todo entero k ≥ λ + 1** (la Conjetura 4.2 corregida).
*Prueba.*
- R_x es un intervalo [λ₀, x], porque λ(x+2+λ) es creciente. Fuera de R_x vale la Prop. 2.
- Dentro de R_x, G = mb·H(λ) ≥ mb·H(x). Si x = λ es entero, H(x) > 0 por el Teorema 5.
- Ojo: λ = x sólo es parámetro válido si λ es entero, pero H(x) se evalúa con λ = x real = x entero. Por lo tanto la monotonía sobre [λ₀, x] cubre todo λ real en ese intervalo. □

**Lema 8 (cota tipo Birnbaum para el cociente de Mills de la Poisson) [D].** Para todo entero x ≥ 0 y todo λ > 0, con d = x + 1 − λ,
 r_x = P(Y ≥ x+1)/P(Y = x) ≥ L(d) := (√(d² + 4λ) − d)/2.
*Prueba.*
- r satisface r_x = λ(1 + r_{x+1})/(x+1), y L(d) es la raíz positiva de L(d + L) = λ. Además L es decreciente y convexa en d, con L′(d) = −L/√(d²+4λ).
- **Subsolución.** Como x + 1 = d + λ y dL = λ − L², la desigualdad (x+1)L(d) ≤ λ(1 + L(d+1)) equivale a λ(L(d) − L(d+1)) ≤ L².
  - Por convexidad, L(d) − L(d+1) ≤ −L′(d) = L/√(d²+4λ).
  - Por otro lado, L√(d²+4λ) = L(2L + d) = λ + L² ≥ λ.
- **Conclusión.** Iterando, r_x − L_x ≥ Π_{i=1}^{n}(λ/(x+i))·(r_{x+n} − L_{x+n}) ≥ −Π_{i=1}^{n}(λ/(x+i))·L_{x+n} → 0. □
(`exp09`: r/L ≥ 1 en 39.300 puntos, y tiende a 1 en la cola.)

**Lema 9 [D].** Para x ≥ λ, s = P(Y ≤ x)/P(Y = x) ≥ max(1 + x/λ, λ√(π/(2x))).
*Prueba.* La primera cota son los dos primeros términos de s = Σ_{j=0}^{x} x!/((x−j)!λ^j). Para la segunda: s = ∫_λ^∞ e^{λ−t}(t/λ)^x dt. Con t = λ + w y log(1+u) ≥ u − u²/2, el exponente es ≥ (x/λ − 1)w − xw²/(2λ²) ≥ −xw²/(2λ²). □

**Corolario 10 (criterio explícito) [D].** Como r ≤ λ/(x+1−λ) ≤ λ para x ≥ λ, los dos términos de Q que dependen de r decrecen en r. Por los Lemas 8 y 9, Q ≤ S₂ con
 S₂ := −2 − cδ/λ + max(0, (2λ − c)/λ + x/L)/s_lo + (x/L²)(1 − L/λ),
donde s_lo es la cota del Lema 9 y L = L(x+1−λ). Por lo tanto **S₂ < 0 en R_x implica H′ < 0 en R_x**.

## 7. Estado de la monotonía
- **[N]** H′ < 0 en todo λ ∈ (0, x]. El máximo de Q es −0,26 (x = 1) y tiende a ≈ −0,74 (x = 3·10⁴); siempre se alcanza en λ = x (`exp05`–`exp08`).
- **[N]** S₂ < 0 en R_x para todo x de la grilla con x ≥ 38 (hasta 3000). Para x ≤ 37 el criterio falla cerca de la diagonal (λ/x ≥ 0,56 en x = 1, ≥ 0,99 en x = 37), donde las correcciones O(1/√λ) importan.
- **[C → plan]** Faltan dos cosas para cerrar la Conjetura 4.2 corregida.
  - (i) x ≤ 37: verificar H′ < 0 en R_x con aritmética de intervalos. Para x fijo todo es elemental: s es una suma finita, r = e^λx!/λ^x − s y m es explícita.
  - (ii) x ≥ 38: probar S₂ < 0 analíticamente. En escala z = (x−λ)/√λ, el límite es S₂^∞(z) = −2 − 2z² + √(2/π)·max(0, 1/ℓ − 2z) + 1/ℓ², con ℓ = (√(z²+4) − z)/2. Vale −0,20 en z = 0 y decrece. Hay que acotar las correcciones finitas de forma uniforme, o verificar con intervalos hasta un X₁ y usar la asintótica más allá.

## 8. La Conjetura 4.2 corregida: prueba completa
**Teorema 11 [D, asistido por computadora; usa Szegő–Watson].** Para todo λ > 0 y todo entero k ≥ λ + 1, C1−(λ,k) > C1+(λ,k).
*Prueba.* Sea x = k − 1 ≥ λ y λ₀(x) = [−(x+2) + √(5x²+8x+4)]/2.
1. **λ ≤ λ₀(x):** Prop. 2.
2. **x ≤ 95 y λ ∈ [λ₀(x), x]:** verificación rigurosa con aritmética de intervalos (`exp12`; 7241 cajas, todas con cota inferior de Fm > 0).
   - Se usa la forma (⋆), Fm = r(λ² + cs) − λxs > 0, con c > 0.
   - En cada caja [u, v] se aprovechan las monotonías: s decrece en λ (suma finita de términos decrecientes), r crece (serie de potencias positiva) y c decrece. Entonces Fm ≥ r(u)(u² + c(v)s(v)) − v·x·s(u).
   - Los valores en los extremos se encierran con intervalos: s es una suma finita y r = e^λx!/λ^x − s.
3. **x ≥ 96 y λ ∈ [λ₀(x), x]:** aquí λ ≥ λ₀(96) = 59,22…, así que ε := 1/√λ ≤ 0,12994.
   - Por el Cor. 10, H′/(λs) = Q ≤ S₂ ≤ Φ(w, ε), con w = (x−λ)/√λ ≥ 0. Φ es S₂ usando sólo la cota gaussiana de s, que da una cota mayor (§6, `exp11`).
   - **Forma cerrada (revisión 2, `revision_2.md` (d)):** como ℓ(v)(v + ℓ(v)) = 1, Φ = −2 − w² + ρ(1 + wℓ(v)) + √(2ρ/π)·max(0, 2ε − w + ρℓ(v)), con ρ = 1 + wε y v = w + ε.
   - **w ∈ [0, 8]:** Φ < 0 en [0, 8] × [0, 0,13], verificado con intervalos (`exp11`: 2427 cajas, cota superior máxima −3,3·10⁻⁴).
   - **w ≥ 8:** ρ = x/λ ≤ x/λ₀(x) ≤ 1,63 y ℓ ≤ 1, así que 2ε − w + ρℓ ≤ 0,26 + 1,63 − 8 < 0 y el max se anula. Como wℓ(v) < vℓ(v) < 1, queda Φ = −2 − w² + ρ(1 + wℓ) < −2 − w² + 2ρ < 0.
   - Entonces H′ < 0 en [λ₀(x), x], así que H(λ) ≥ H(x). Además H(x) > 0 por el Teorema 5 (λ = x entero), y G = mb·H > 0. □

*Qué es riguroso y qué no.*
- Las pruebas en papel son los Lemas 1, 6, 8 y 9, la Prop. 2, el Cor. 10, el Teorema 5 y la cola w ≥ 8.
- El Teorema 5 cita el resultado clásico 1/3 < θ_n < 1/2: G. Szegő, "Über einige von S. Ramanujan gestellte Aufgaben", J. London Math. Soc. 3 (1928) 225–232; G. N. Watson, "Theorems stated by Ramanujan (V): approximations connected with e^x", Proc. London Math. Soc. (2) 29 (1929) 293–308. (Títulos, volúmenes y páginas de Szegő y Watson dados de memoria: **a verificar**.)
- Las dos verificaciones con intervalos (`exp11`, `exp12`) usan `mpmath.iv` con 60 dígitos. No están en Lean.
- Lo que **no** se prueba es la segunda parte de la conjetura ("the gap increases exponentially as a function of k − λ").

## 9. La frontera exacta en k = ⌈λ⌉ (la conjetura original)
Sea k ≥ 2 y λ ∈ (k−1, k), así que k = ⌈λ⌉ y x = k − 1 < λ. Escribimos t := x − λ ∈ (−1, 0) y k − λ = 1 + t. El Teorema 11 cubre k ≥ λ + 1; lo único que falta para la conjetura original (k > λ) es esta franja.

**Proposición 12 [D, asistido por computadora] (k ≤ 200).** Para cada entero 2 ≤ k ≤ 200, G(·, k) tiene exactamente un cero λ*_k en (k−1, k). G > 0 en (k−1, λ*_k) y G < 0 en (λ*_k, k). Con c_k := k − λ*_k:
 **C1−(λ, k) > C1+(λ, k) ⟺ k − λ > c_k** (con igualdad en k − λ = c_k).
*Prueba.* Verificación con aritmética de intervalos (`exp14`, `mpmath.iv` a 60 dígitos, 199 valores de k, ≈ 2·10⁵ cajas).
- Se encierra G/m² = s(cr − λx) + λ²r con las mismas monotonías que `exp12`: s decrece, r crece, c decrece.
- La derivada se encierra con s′ = −1 − sδ, r′ = 1 − rδ, δ = (x−λ)/λ (§6).
- Se verifica: G > 0 en [x, λ*_k − 10⁻²⁵], G < 0 en [λ*_k + 10⁻²⁵, k], y d(G/m²)/dλ < 0 en el intervalo intermedio. □
Valores (truncados a 5 cifras; el encierro tiene 22): c_2 = 0,60245…, c_3 = 0,64233…, c_5 = 0,67991…, c_10 = 0,71523…, c_20 = 0,73882…, c_40 = 0,75489…, c_100 = 0,76878…, c_200 = 0,77566…. Para k = 2 la falla es λ ∈ (1,397…, 2), y λ = 3/2 (Prop. 3) cae adentro.

**Teorema 13 [D, con Stirling y θ_n → 1/3 (FGKP 1995)] (límite).** Sea c_∞ := (3π − 4)/(6π − 12) = 0,791989…. Para todo ε > 0 existe K tal que, para k ≥ K y λ ∈ (k−1, k):
- si k − λ ≥ c_∞ + ε, C1− > C1+;
- si k − λ ≤ c_∞ − ε, C1− < C1+.
En particular, si c_k está definido (cero único), **c_k → c_∞**. *El radar decía 3/4; el límite correcto es c_∞ ≈ 0,792* (c_40 ≈ 0,755 todavía está lejos).
*Prueba.* Todo es uniforme en t ∈ [−1, 0].
1. **m.** Por Stirling, m = π_x(λ) = (2πx)^{−1/2}·e^{−t²/(2λ)+O(1/λ)}, así que λm² = 1/(2π) + O(1/λ).
2. **a.** Como ∂_λ P(Y ≤ x) = −π_x(λ), a(λ) = a(x) − ∫_x^λ π_x(u) du. En λ = x (entero) vale a(x) = 1/2 + τ_x π_x(x), con τ_x = 1 − θ_x → 2/3. Esto es la forma refinada de Ramanujan, θ_n = 1/3 + 4/(135(n + k_n)) con 2/21 < k_n < 8/45, probada por P. Flajolet, P. Grabner, P. Kirschenhofer y H. Prodinger, "On Ramanujan's Q-function", J. Comput. Appl. Math. 58 (1995) 103–116 (FGKP). Szegő–Watson sólo da 1/3 < θ_n < 1/2, que no alcanza. Para u ∈ [x, x+1], π_x(u)/π_x(x) = exp(−(u−x) + x log(u/x)) = 1 + O(1/x). Por lo tanto a = 1/2 + mα y b = 1/2 − mα, con α = τ_x + t + O(1/x) = 2/3 + t + o(1).
3. **G.** Con x = λ + t: (x−λ)(x+λ) + x = λ(2t+1) + t² + t y xa − λb = t/2 + mα(2λ + t). Entonces
 G/λ = (2t+1)/4 − 2λm²α − mt/2 + O(1/λ) = f(t) + O(λ^{−1/2}),  f(t) := (2t+1)/4 − (t + 2/3)/π.
4. **Conclusión.** f es lineal con f′ = 1/2 − 1/π > 0, y su cero es t_∞ = (8 − 3π)/(6π − 12), o sea k − λ = 1 + t_∞ = c_∞. Como el error es uniforme, G tiene el signo de f fuera de un entorno de t_∞ que se achica. □

**Corrección de primer orden [D, con FGKP 1995; N].** Por FGKP, 0 < θ_n − 1/3 < 4/(135(n + 2/21)) = O(1/n). Con eso el término −mt/2 desplaza el cero:
 **c_k = c_∞ − A/√k + O(1/k)**, A = π(3π − 8)/(6√(2π)(π − 2)²) = 0,228367….
*Numérico* (`exp13`, raíz con 40 dígitos): √k(c_∞ − c_k) = 0,2680; 0,2427; 0,2346; 0,2321; 0,2295; 0,2287; 0,22840 para k = 2, 10, 40, 100, 1000, 10⁴, 10⁶. Además k·(c_k − c_∞ + A/√k) ≈ −0,0335 para k = 10³–10⁶, consistente con O(1/k).

**Resumen de la conjetura original (k > λ).**
- **[D]** Vale si k ≥ λ + 1 (Teorema 11).
- **[D]** Para k = ⌈λ⌉ ≤ 200: vale ⟺ k − λ > c_k (Prop. 12).
- **[D]** Para k grande vale si k − λ ≥ c_∞ + ε y falla si k − λ ≤ c_∞ − ε (Teorema 13).
- **[N]** El cero es único para todo k (grilla de 400 puntos en k ≤ 150 con `exp13`; intervalos en k ≤ 200). c_k es creciente en k y c_k ∈ [c_2, c_∞) = [0,6024…, 0,7920…).
- **[C]** Unicidad del cero y c_k < c_∞ para todo k > 200. Si se confirma, la conjetura vale siempre que k − λ ≥ c_∞ y falla siempre que k − λ ≤ c_2 = 0,6024….

## 10. El Teorema 5 en Lean
`lean/Borde.lean` compila sin `sorry` (`#print axioms`: `propext`, `Classical.choice`, `Quot.sound`).
- `borde_de_G`: en λ = n, k = n + 1, si b > 0 y ab − n·m·(a − b) > 0, entonces C1+ < C1− (Lema 1 en el borde, con C1± del Lema 4.1(iii)).
- `pmf_sq_le`: π_n(n)²·2πn ≤ 1, de `Stirling.le_factorial_stirling` de Mathlib.
- `borde_uno`: **n = 1, incondicional** (sale de e > 8/3, `Real.exp_one_gt_d9`).
- `borde_condicional`: **n ≥ 2, condicional**. La hipótesis es la desigualdad de Szegő–Watson, P(Y ≤ n−1) + θπ_n = 1/2 con 1/3 < θ < 1/2, para el n dado. Usa π > 3,14 (`Real.pi_gt_d2`).
- `SzegoWatson : Prop` empaqueta la hipótesis (∀ n ≥ 2, ∃ θ con P(Y ≤ n−1) + θπ_n = 1/2 y 1/3 < θ < 1/2). **`borde : SzegoWatson → ∀ n ≥ 1, C1+(n, n+1) < C1−(n, n+1)`** es el Teorema 5 como implicación (revisión 3).
- Lo que no está en Lean: la desigualdad de Szegő–Watson (no está en Mathlib; formalizarla es un proyecto aparte) y, como en el contraejemplo, la identificación de C1± con sup|Δf|/P(Y ≥ k) (Lema 4.1(iii) de Liu–Xia).
