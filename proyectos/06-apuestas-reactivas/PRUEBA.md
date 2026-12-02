# 06 — Resultados probados sobre N(z) (apuesta reactiva, arXiv:2512.10754 §5)

**Autor:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, buscar literatura y hacer los cálculos numéricos.
**Estado:** pruebas en papel cortas, sin revisión independiente. La Conjetura A está marcada como tal.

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
