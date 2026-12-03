# 06 — Resultados probados sobre N(z) (apuesta reactiva, arXiv:2512.10754 §5)

**Autor:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, buscar literatura y hacer los cálculos numéricos.
**Estado:** pruebas en papel cortas. §§1, 3, 5–7 (incluido el certificado p* < 0,4993) pasaron una ronda de revisión independiente (`revision.md`, 2026-12-03); §§2, 4, 8–10 siguen sin revisión independiente. La Conjetura A está marcada como tal.

Notación: t = p(1−p) ∈ (0, 1/4]. V(x) = Σ v_a x^a, con V = 1 + t x V(x²) V(x) (equivalente a V = 1/(1 − t x V(x²))). Así v_a ≥ 0, v_0 = 1, v_1 = t, y cada v_a es un polinomio en t con coeficientes enteros ≥ 0. P(x) = Π_j V(x^{2^j}) = Σ N(z)xᶻ, y vale P(x) = V(x)P(x²).

## 1. Fórmula de acarreos
Por (5.7) del paper, N(m) = Σ_α t^{|α|} Π_{j≥1} C(α_{j−1}+α_j, α_j), sobre α ∈ ℕ₀^{(ℕ₀)} con Σα_j2^j = m, donde |α| = Σα_j. Sean b_j los bits de m. Los acarreos c_0 = 0, c_{j+1} = (α_j + c_j − b_j)/2 son enteros ≥ 0, y α_j = b_j + 2c_{j+1} − c_j. Esto es una biyección entre los α y las sucesiones de acarreos (c_j)_{j≥1} con soporte finito que cumplen b_j + 2c_{j+1} − c_j ≥ 0. Sumando, **|α| = b(m) + Σ_j c_j**.

**Estructura de bloques.** Si c_{j+1} = 0, entonces α_j = b_j − c_j ≥ 0 obliga a c_j ≤ b_j. Por lo tanto, un bloque maximal de acarreos positivos [s, e] termina en una posición e con b_e = 1 y c_e = 1, mientras que su comienzo es libre.

## 2. Existe un umbral, y t* ≥ 1/24
**Proposición 1.** (a) Para cada z, N(z) es un polinomio en t con coeficientes ≥ 0. Por lo tanto el conjunto {t ∈ (0,1/4] : N(z) ≤ 1 ∀z} es un intervalo (0, t*] (cerrado a derecha por continuidad). (b) t* ≥ 1/24, es decir, N ≤ 1 en todo z si p ≤ (1 − √(5/6))/2 ≈ 0,0436.

*Prueba de (b).* Usamos C(a+b, b) ≤ 2^{a+b}, así que Π_j C(α_{j−1}+α_j, α_j) ≤ 4^{|α|}. Contemos las sucesiones de acarreos con Σc = s. Por la estructura de bloques, se eligen los finales de los bloques entre los bits 1 de z (a lo sumo 2^{b(z)} maneras). Dados los finales, la sucesión queda determinada por la concatenación de las composiciones de cada bloque: a lo sumo 2^{s−1}·C(s−1, k−1) ≤ 4^s maneras. Entonces, para z ≥ 1,
N(z) ≤ Σ_{s≥0} 2^{b}·4^{s}·4^{b+s} t^{b+s} = (8t)^{b}/(1 − 16t) ≤ 8t/(1 − 16t),
que es ≤ 1 si t ≤ 1/24. □

(La cota es grosera; la Conjetura A y la numérica sugieren t* ≈ 1/4.)

## 3. Potencias de 2
**Proposición 2.** N(2z) ≥ N(z) para todo z. Por lo tanto N(2^k) es creciente en k y g(t) := lím_k N(2^k) ∈ (0, ∞] existe.
*Prueba.* De P(x) = V(x)P(x²) sale N(2z) = Σ_{a par} v_a N(z − a/2) ≥ v_0 N(z) = N(z). □

**Proposición 3** (serie de g). Para m = 2^r, la estructura de bloques fuerza que los acarreos sean 0 salvo, a lo sumo, un bloque final [r−L+1, r] con c_r = 1. Leído de arriba hacia abajo, e_0 = c_r = 1, e_1, …, e_{L−1} ≥ 1, con e_{i+1} ≤ 2e_i (por α ≥ 0). Entonces
g(t) = Σ_{n≥1} c_n tⁿ, c_n = Σ_{L, e: 1+Σe = n} Π_i C(α_{i−1}+α_i, α_i),
donde los α son los que da §1. Además, el coeficiente de tⁿ en N(2^r) es c_n para r ≥ n−1, porque L ≤ n−1. Los primeros valores son c_1..c_12 = 1, 1, 3, 7, 23, 63, 231, 729, 2595, 8983, 32645, 115625 (`exp02`, aritmética exacta; coinciden con el desarrollo directo de 1/Q en `exp01`).

**Corolario 4.** g es creciente y continua donde es finita, y t* ≤ t_g := sup{t : g(t) ≤ 1}. Si g(t) > 1, algún N(2^k) > 1.

## 4. Representación de arriba hacia abajo y criterio de supersolución
Para f : ℕ₀ → [0, ∞] y b ∈ {0,1} sea (T_b f)(c) = Σ_{a=0}^{c} v_a f(2(c−a)+b), y sea w(c) = v_c.

**Proposición 5.** Si z tiene bits b_0..b_{K−1} y b_K = 1 (el bit más alto), entonces N(z) = (T_{b_{K−1}} T_{b_{K−2}} ⋯ T_{b_0} w)(1). El operador T_{b_{K−1}} se aplica primero, y w al final.
*Prueba.* Usamos los dígitos a_j de N(z) = Σ_{Σa_j2^j = z} Π v_{a_j}. El resto por representar después de fijar los dígitos de las posiciones > j es c_j 2^j + (z mod 2^j), con c_K = 1. Elegir a_j ≤ c_j lleva a c_{j−1} = 2(c_j − a_j) + b_{j−1}, y al final a_0 = c_0. □

**Corolario 6** (certificado de N ≤ 1). Supongamos que φ : ℕ₀ → [0, ∞) cumple w ≤ φ, T_0φ ≤ φ y T_1φ ≤ φ en todo punto. Entonces N(z) ≤ φ(1) para todo z ≥ 1. En particular, si φ(1) ≤ 1, entonces t ≤ t*.
*Prueba.* Los T_b son positivos, así que T_{b_{K−1}}⋯T_{b_0}w ≤ T_{b_{K−1}}⋯T_{b_1}φ ≤ ⋯ ≤ φ. □

**La función h.** Como T_0w ≥ w (el término a = c da v_c·v_0), la sucesión T_0^K w crece hacia h. Para m = 2^K, la Proposición 5 da N(2^K) = (T_0^K w)(1), así que h(1) = g. Además h(0) = 1 y T_0h = h (convergencia monótona, donde h es finita).

**Conjetura A.** Para t < t_g, (T_1h)(c) ≤ h(c) para todo c ≥ 0.
Con el Corolario 6 (φ = h), la Conjetura A da **sup_{z≥1} N(z) = g(t)**, con el máximo en el límite de las potencias de 2. Entonces **t* = t_g**: el umbral es la única solución de g(t) = 1.
*Evidencia:* `exp05` (h truncada en c ≤ 600; t = 0,15, 0,2, 0,24, 0,249) da T_1h − h < 0 para todo c < 150. El máximo es −7·10⁻⁸ a −1,2·10⁻⁴, y se alcanza cerca del borde de la truncación. Además, en `exp04` el máximo de N sobre 1 ≤ z ≤ 2^16 se alcanza siempre en z = 2^16 para todos los t probados. Ojo: h **no** es monótona (h(7) > h(6) para t chico), así que la desigualdad no sale término a término.

**Conjetura B (más fuerte y local).** Sea t ≤ t_g, es decir g(t) ≤ 1. Si z ≥ 0 y 2^{j+1} | z, entonces N(z + 2^j) ≤ N(z): agregar un bit por debajo del bit más bajo no aumenta N. Para z = 0 esto dice N(2^j) ≤ 1, que vale porque N(2^j) ≤ g.
- *Consecuencia:* construyendo z desde su bit más alto hacia abajo, N(z) ≤ N(2^{bit alto}) ≤ g. Así **sup_{z≥1} N(z) = g** y t* = t_g.
- *Forma de operadores (B′).* Para f_j = T_0^j w, vale T_1 f_j ≤ T_0 f_j en todo punto y para todo j ≥ 0. B′ implica B porque N(z) = (U T_0 f_j)(1) y N(z + 2^j) = (U T_1 f_j)(1), con U ≥ 0 (Prop. 5). Cuando j → ∞, B′ se convierte en la Conjetura A.
- *Evidencia.*
  - B: el máximo de N(z+2^j)/N(z) sobre z < 2^17 da 0,107 en t = 0,05; 0,350 en 0,15; 0,524 en 0,2; 0,756 en 0,24; 0,839 en 0,249; 0,850 en 0,25.
  - B′: el máximo de (T_1f_j − T_0f_j)/T_0f_j sobre j < 60 y c < 125 es −0,69, −0,32, −0,12 y −0,072 en t = 0,1, 0,2, 0,24 y 0,249.
- *Por qué no sale término a término.* Ni v_{2b+1} ≤ v_{2b} (falla con v_3 > v_2) ni f(2m+1) ≤ f(2m) son ciertas en general, así que la desigualdad depende de cancelaciones en la suma. La versión más general, N(y + 2^i) ≤ N(y) siempre que el bit i de y sea 0, también vale numéricamente para t ≤ 0,249 (máximo 0,90). En t = 1/4 falla por el efecto de agregar un bit arriba (factor g > 1), como era de esperar.

## 5. Colas de v (para la cota superior)
Sean s = log₂(q/p) > 0 y τ(A) = Σ_{a≥A} v_a.

**Lema 7.** Si 1/3 < p < 1/2, entonces τ(A) ≤ C′ A^{−s} para todo A ≥ 1, con C′ = C/(1 − e^{−1}) y C = 2^s [ (p/q)/(q(2p/q − 1)) + p/q ].
*Prueba.* Sea δ(u) = V(1) − V(1−u) para u ∈ [0, 1]. Es creciente y δ(1) = V(1) − 1 = p/q, porque V(1) = 1/q. De 1/V(x) = 1 − t x V(x²), con x = 1 − u, sale
 1/V(x) − 1/V(1) = t[(1−x)V(1) + x(V(1) − V(x²))] ≤ t[u/q + δ(2u)],
porque 1 − x² ≤ 2u. El lado izquierdo es δ(u)/(V(x)V(1)) ≥ q²δ(u). Como t/q² = p/q, queda δ(u) ≤ (p/q)[u/q + δ(2u)] (con δ(v) := δ(1) si v > 1). Iterando m veces, con 2^m u ∈ (1/2, 1]:
 δ(u) ≤ (u/q)(p/q) Σ_{i<m}(2p/q)^i + (p/q)^m δ(1).
Ahora 2p/q > 1 y 2^m ≤ 1/u, así que la suma es ≤ (2p/q)^m/(2p/q − 1) y (p/q)^m = 2^{−sm} ≤ (2u)^s. Esto da δ(u) ≤ C u^s. Por último, τ(A)(1 − (1−u)^A) ≤ Σ_a v_a(1 − (1−u)^a) = δ(u); con u = 1/A, 1 − (1 − 1/A)^A ≥ 1 − 1/e. □

*Numérico* (`exp10`): τ(A)A^s se mantiene entre 0,18 y 0,76 hasta A = 4·10⁴ (p = 0,4; 0,45; 0,49), contra C′ ≈ 5 a 9,5. Puntualmente, v_a a^{1+s} (promediando paridades) es de orden 0,02 a 0,4 y se estabiliza lento, lo que es consistente con v_a ~ a^{−1−s}. Heurística: los términos dominantes de v_a = tΣ_{2i+j=a−1}v_iv_j dan v_a ≈ (p/(2q))·v_{a/2}·(1 + o(1)) en promedio de paridad, de donde sale el exponente 1 + s. Una cota puntual rigurosa queda pendiente; es lo que hace falta para una supersolución con cola analítica en el Corolario 6.

## 6. Una identidad para los impares y el caso j = 0 de la Conjetura B
**Lema 9.** Separando por paridad, V(x) = V_e(x²) + xV_o(x²) con V_o = t·V·V_e. Por lo tanto v_{2b+1} = tΣ_{i+j=b}v_iv_{2j}, y para todo z par
 N(z+1) = t Σ_{i≥0} v_i N(z − 2i).
*Prueba.* La parte impar de V = 1 + txV(x²)V(x) da xV_o(x²) = txV(x²)V_e(x²). Entonces N(z+1) = Σ_b v_{2b+1}N(z/2−b) = tΣ_iv_iΣ_jv_{2j}N(z/2−i−j), y Σ_jv_{2j}N(y−j) = N(2y) por P(x) = V(x)P(x²). □ (Chequeo numérico `exp11`: error relativo 10⁻¹⁴.)

**Corolario 10.** Sea M(y) = tΣ_iv_iN(y−i). Para z par, N(z+1) = Σ_bv_{2b}M(z/2−b) y N(z) = Σ_bv_{2b}N(z/2−b). Por lo tanto, **si M ≤ N en todo punto, entonces N(2y+1) ≤ N(2y) para todo y**: es el caso j = 0 de la Conjetura B. A su vez, M ≤ N se sigue de t(v*v)_a ≤ v_a para todo a, porque M = [x^y] tV²P(x²) y N = [x^y] VP(x²).
*Numérico* (`exp11`, `exp12`): M/N ≤ 0,68 para y < 2¹⁵ incluso en t = 1/4. La condición coeficiente a coeficiente t(v*v)_a ≤ v_a vale con margen para t ≤ 0,24 (máximo 0,928, para a < 2¹⁴), pero **falla** en t = 0,249 (1,026 en a = 2¹⁴ − 2). Así que en el rango que importa hay que probar M ≤ N directamente. Para j ≥ 1, la descomposición N(z+2^j) − N(z) = Σ_uπ_j(u)[N(y+1−u) − N(y−u)] (con y = z/2^j y π_j los coeficientes de Π_{i<j}V(x^{2^i}) en múltiplos de 2^j) mezcla términos de los dos signos. Queda abierto.

## 7. Certificado: p* < 0,4993
**Teorema 11 (asistido por computadora, aritmética entera exacta).** Para p = 0,4993, N(2^{10301}) ≥ 1,00159 > 1. Por lo tanto p* < 0,4993.
*Prueba.* §3 (cadena de acarreos) y la construcción de `certificado/comun.py` dan una cota inferior de N(2^{r+1}): todas las entradas y la fuente son cotas inferiores enteras en escala 2⁻⁴⁸, la iteración usa pisos monótonos y la banda sólo descarta términos ≥ 0. `genera.py` calcula esa cota en forma exacta y `verifica.py` la recalcula de forma independiente (ver INTENTOS, intento 7). □
**Modelo matricial (deducción).** Sea m = 2^R. Por la estructura de bloques de §1, los acarreos son nulos salvo un bloque final [R−L+1, R] con c_R = 1. Leído de arriba hacia abajo:
- e_i := c_{R−i}, con e_0 = 1, 1 ≤ e_i ≤ 2e_{i−1} para 1 ≤ i ≤ L−1, y e_L = 0.
- α_{R−i} = a_i := 2e_{i−1} − e_i para 1 ≤ i ≤ L, y α_R = 0. En particular a_L = 2e_{L−1}.
- |α| = 1 + Σ_{i≥0} e_i = 2 + E, con E = Σ_{i≥1} e_i.
- El producto de binomiales es Π_{i=1}^{L−1} C(a_i + a_{i+1}, a_{i+1}).

Los casos L = 0 (sin acarreo) y L = 1 dan los términos t y t². Para L ≥ 2 el término es t²·t^E·Π_{i=1}^{L−1}C(a_i + a_{i+1}, a_{i+1}).
- **Estados y transiciones.** El estado es (f′, f) = (e_i, e_{i−1}). La transición a (f″, f′) = (e_{i+1}, e_i) lleva el binomial C(n, k), con n = a_i + a_{i+1} = 2f + f′ − f″ y k = a_{i+1} = 2f′ − f″, y el factor t^{f′}.
- **Fuente.** El último estado (e_{L−1}, e_{L−2}) termina con f″ = e_L = 0. Lleva C(2f + f′, 2f′)·t^{f′}, porque a_{L−1} + a_L = 2f + f′.
- **Escalas.** Para que las entradas queden ≤ 1, la matriz usa C(n,k)2^{−n}(4t)^{f′} en las transiciones y C(n,k)2^{−n}t^{f′} en la fuente.
  - A lo largo de un camino que empieza en (e_1, 1), el factor 4^{f′} aparece en todos los estados salvo el último: 2^{2E − 2e_{L−1}}.
  - Como Σ_{i=1}^{L} a_i = 2Σ_{i=0}^{L−1}e_i − Σ_{i=1}^{L}e_i = 2 + E, la suma de los n es Σ_{i=1}^{L−1}(a_i + a_{i+1}) = 2(2 + E) − a_1 − a_L = 2 + 2E + e_1 − 2e_{L−1}.
  - El producto de escalas es entonces 2^{2E−2e_{L−1}}·2^{−(2+2E+e_1−2e_{L−1})} = **2^{−2−e_1}**.
- **Fórmula final.** Sea D(e_1, 1) la suma escalada de los caminos que salen de (e_1, 1), con e_1 ∈ {1, 2} porque e_1 ≤ 2e_0. Entonces la contribución de L ≥ 2 es t²Σ_{e_1}2^{2+e_1}D(e_1,1) = t²(8D(1,1) + 16D(2,1)), y por lo tanto **N(2^R) ≥ t + t²(1 + 8D(1,1) + 16D(2,1))**.
- **Truncación.** Si D se reemplaza por la suma de los caminos con ≤ r estados (L ≤ r + 1 = R), restringidos a f ≤ F y a la banda, se descartan términos ≥ 0 y queda cota inferior de N(2^{r+1}).
- **Chequeo independiente.** La revisión (`revision.md`, C1–C2) comprobó la igualdad exacta en Fractions para r ≤ 6.

*Estado:* certificado por cómputo y revisado (`revision.md`, a50447a); no formalizado en Lean. `verifica.py` comprueba además que el vector se mantenga < 2⁵⁰ en cada paso, que es la condición de exactitud de la aritmética int64 por limbs.

## 8. Conjetura B para todo j: reformulación y condición suficiente
Notación: para una serie f, f(x) = f_e(x²) + x f_o(x²). Sean π_0 = 1, E_j = (π_j V)_e, O_j = (π_j V)_o, π_{j+1} = E_j (son series ≥ 0), y D_j = E_j − O_j.

**Lema 12.** Para todo w ≥ 0, N(2^{j+1}w) = (E_jP)(w) y N(2^{j+1}w + 2^j) = (O_jP)(w), donde P = Σ_y N(y)x^y. Por lo tanto **B_j ⟺ D_j·P ≥ 0 coeficiente a coeficiente**.
*Prueba.* De P(x) = V(x)P(x²) se obtiene Σ_y N(2^jy)x^y = π_j(x)P(x), por inducción en j. En efecto, extraer los múltiplos de 2 en π_jVP(x²) = (π_jV)P(x²) da (π_jV)_e·P. Por la misma cuenta, las posiciones impares dan (π_jV)_o·P. □ (Chequeo `exp13`: error 10⁻¹⁶.)

**Corolario 13 (condición suficiente).** Como D_jP = (D_jV)P(x²) y P ≥ 0, alcanza con **H_j := D_j·V ≥ 0 coeficiente a coeficiente**. Explícitamente, si a = (π_j)_e y b = (π_j)_o, entonces H_j = V_e·V·[a(1 − tV) − b(1 − t y V)] (se usa V_o = tVV_e). Para j = 0 queda H_0 = V_e·V·(1 − tV). La condición más simple V(1 − tV) ≥ 0 falla en t = 0,249 (exp12), pero el factor V_e la corrige.
*Numérico* (`exp14`, `exp15`, convoluciones directas, sin FFT):
- H_j ≥ 0 para todos los coeficientes a < 4096 y j ≤ 7, en t ∈ {0,05; 0,1; 0,15; 0,2; 0,24; 0,249; 1/4}.
- Con a < 2048, también para j ≤ 24 en t = 0,2499 y t = 1/4.
- El margen relativo min H_j/(E_jV) en t = 1/4 decrece con j: 0,206; 0,135; 0,101; …; 0,0367 en j = 24. Los incrementos bajan con razón ≈ 0,85, lo que sugiere un límite ≈ 0,035 > 0.
- El mínimo cae en índices 2^k − 2 y baja apenas al agrandar el rango (0,2058 → 0,2035 de a < 2048 a a < 4096).
- **Conjetura B″: H_j ≥ 0 para todo j y t ≤ 1/4.** Implica B, y por lo tanto la A.

**Qué falta.** Una prueba de H_j ≥ 0. Es una desigualdad de coeficientes de series algebraico-funcionales, sin restas entre índices distintos, lo que la vuelve más tratable que B. Al final de un rango finito, los coeficientes positivos de H_j se pueden certificar con aritmética exacta. Para la cola hace falta asintótica.

## 9. Cota puntual de v: reducción a una desigualdad de Harnack
**Lema 14.** Supongamos (Harnack) que existe c > 0 con v_{a′} ≥ c·v_a para todo a ≥ 2 y a/2 ≤ a′ ≤ a. Entonces, si 1/3 < p < 1/2, v_a ≤ (2^{1+s}C′/c)·a^{−1−s}.
*Prueba.* τ(⌈a/2⌉) ≥ Σ_{a/2≤a′≤a} v_{a′} ≥ (a/2)·c·v_a. Se aplica el Lema 7. □
*Numérico* (`exp16`, `exp17`):
- v **no** es monótona en cada clase de paridad: v_{a+2} > v_a en la mitad de los índices, con cociente ≤ 1,374 para a ≥ 10.
- Harnack sí se cumple: el mínimo de c(a) = min_{a/2≤a′≤a} v_{a′}/v_a por bloque diádico es 0,45–0,63 en p ∈ {0,4; 0,45; 0,49; 0,499}, para a < 2¹⁵.
- En p = 0,4 baja muy despacio (0,4497 en el último bloque); en p ≥ 0,45 sube.
- Probar Harnack desde v_{2b+1} = tΣ v_iv_{2j} y v_{2b} = tΣ v_iv_{2j+1} queda pendiente.

## 10. El caso j = 0 como desigualdad de coeficientes
**Modelo combinatorio.** De V = 1/(1 − txV(x²)), v_a es la suma de t^{#nodos} sobre los bosques planos (sucesiones ordenadas de árboles planos) con Σ_{nodos} 2^{profundidad} = a. La paridad de a es la del número de raíces.

**Lema 15.** H_0(a) = (v_{2a+1} − v_{2a+2})/t. Por lo tanto **H_0 ≥ 0 ⟺ v_{2m+2} ≤ v_{2m+1} para todo m ≥ 0** (y H_0 ≥ 0 implica B_0).
*Prueba.* Un bosque no vacío es un primer árbol, raíz con hijo F, seguido de un bosque G, con tamaño 1 + 2|F| + |G|. Entonces Σ_{2i+k=n−1} v_iv_k = v_n/t. Con n = 2a+1 y n = 2a+2 se obtienen las dos sumas de H_0(a) = Σ_i v_i(v_{2(a−i)} − v_{2(a−i)+1}). □ (`exp18`: error 10⁻¹⁷.)
*Numérico* (`exp18`, a < 8192): min (v_{2m+1} − v_{2m+2})/v_{2m+1} vale 0,398; 0,259; 0,208 y 0,2015 en t = 0,2; 0,24; 0,249 y 1/4. **Margen de 20 % en t = 1/4.**
- Con z = t²yV², alcanza con Q_k = (1 + … + z^{k−1})V(1 − tV) ≥ 0 para algún k. Numéricamente basta k = 1 para t ≤ 0,24 y k = 2 en t = 0,249 y 1/4.
*Intentos que no cierran:*
- Inyecciones con pérdida de peso: borrar la última raíz hoja, fusionar las dos últimas raíces (el hijo pasa a ser F₁F₂), promover una hoja de profundidad 1. Cada una exige multiplicidad de preimagen ≤ 1/t, y la fusión tiene multiplicidad igual al número de raíces del hijo, que no está acotado.
- Las recursiones por paridad son circulares: e = tVf y f = 1 − tV + tyVe devuelven e = tH_0.
- **Abierto**, aunque el margen de 20 % sugiere que es demostrable.
