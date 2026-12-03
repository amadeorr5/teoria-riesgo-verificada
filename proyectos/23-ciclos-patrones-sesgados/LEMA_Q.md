# 23 — Lema Q (versión débil): prueba

**Autor:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar, calcular y redactar borradores.
**Fecha:** 2026-12-03.
**Etiquetas:** [D] demostrado, [N] numérico, [C] conjetura.

Este archivo cierra el único hueco de `PRUEBA.md` (§4). `PRUEBA.md` está en revisión y no se tocó.

## Enunciado
**Lema Q′ [D].** Para toda clase (L, B) con L ≥ 1, sea V = W_1 + W_2 − W_3, con W_i independientes y con la ley común de la clase en p = 1/2. Entonces

  max_{0 ≤ v ≤ L} P(V = v) < 2,46 · min_{0 ≤ v ≤ L} P(V = v).

Por lo tanto q_b / q_m < 2,46 para todos b < m en B, y el Lema C de `PRUEBA.md` aplica.

**Corolario [D].** El teorema principal de `PRUEBA.md` vale para todo L. Para cada L hay η_L > 0 tal que en 0 < |p − 1/2| < η_L no hay ciclos entre patrones de longitud ≤ L. En consecuencia, ℓ(p) → ∞ cuando p → 1/2: la longitud mínima de un ciclo de tres patrones crece sin cota cerca de la moneda justa. Esto responde la parte "cómo depende de p la longitud mínima" de la Pregunta 44 de Riis–Paterson cerca de p = 1/2. (Que existan ciclos para todo p ≠ 1/2 sigue abierto.)

*Estructura lógica.* El teorema para todo L se apoya en tres piezas:
1. la certificación exacta para L ≤ 20 (`exp07`, PRUEBA.md, Paso 3);
2. el Lema Q′ para L ≥ 19 (§2 de este archivo);
3. el Lema C (PRUEBA.md, Paso 4), que junto con Q′ da el orden lexicográfico dentro de cada clase cuando L ≥ 19.

El orden 0 es el Paso 1 de `PRUEBA.md` y vale para todo L. El cálculo exacto de Q para L ≤ 18 (`exp08`, cociente máximo 1,70) es sólo un control cruzado: la prueba no lo usa.

## 1. Notación (p = 1/2)
- Ĉ(x) = Σ_{b∈B} 2^b x^{L−b} = 2^L c(x/2), con c(w) = Σ_{b∈B} w^{L−b}. Es el polinomio de autocorrelación: tiene c(0) = 1 y exponentes k = L − b ∈ {0} ∪ (períodos).
- D(x) = x^L + (1 − x) Ĉ(x) y F(x) = Σ_t P(W = t) x^t = x^L / D(x).
- μ = E[W] = Ĉ(1) = Σ_{b∈B} 2^b, con 2^L ≤ μ < 2^{L+1}.
- Todas las raíces de D cumplen |x| > 1. Razón: F es una f.g.p. con radio de convergencia > 1 (colas geométricas) y D(0) = 2^L ≠ 0.
- a_v := P(V = v). Para v ≤ L se tiene u(s) = P(W_1 + W_2 = s) = 0 si s < 2L, y:

  a_v = Σ_t u(t+v) P(W = t) = (1/2πi) ∮_{|z|=1} G(z) dz,  con G(z) = F(z)² F(1/z) z^{−v−1}.

  En |z| = 1 las dos series convergen absolutamente.

## 2. Prueba para L ≥ 19
Fijamos R = 1 + 1/L y r = 1/R.

**(i) D tiene un único cero ζ_0 en |x| < R. Es real, está en (1, 1 + 2/μ) y es simple. Además, D no se anula en |x| = R.**
- **Cota de c.** Sea ρ = R/2 = (1 + 1/L)/2 ≤ 10/19 (porque L ≥ 19), y supongamos |w| ≤ ρ.
  - Si el período mínimo es ≥ 2, entonces |c(w) − 1| ≤ Σ_{k≥2} ρ^k = ρ²/(1−ρ) ≤ (10/19)² / (9/19) = 100/171 < 0,585, así que |c(w)| ≥ 71/171 > 0,415. Esto vale para cualquier polinomio de la forma 1 + Σ_{k∈S} w^k con S ⊆ {2, 3, …}, no sólo para autocorrelaciones.
  - Si el período es 1, el patrón es a^L y c(w) = (1 − w^L)/(1 − w), así que |c(w)| ≥ (1 − ρ^L)/(1 + ρ) > 0,65. Acá se usa L ≥ 19, que da ρ^L ≤ (10/19)^{19} < 10⁻⁵.
  - En los dos casos, |c| > 0,415 en |w| ≤ ρ.
- **Rouché en |x| = R.** |(1−x) Ĉ(x)| ≥ (1/L) · 2^L · 0,415 > e ≥ R^L = |x^L|, porque 0,415 · 2^19/19 ≈ 1,1·10⁴. Entonces D y (1−x)Ĉ tienen la misma cantidad de ceros en |x| < R. La de (1−x)Ĉ es exactamente uno (x = 1), porque Ĉ no se anula ahí.
- **Ubicación.** D(1) = 1 > 0. Si x = 1 + 2/μ, entonces x^L ≤ exp(2L/2^L) < 1,0001 y (1−x)Ĉ(x) ≤ −(2/μ)Ĉ(1) = −2, así que D(x) < 0. Como 1 + 2/μ < R, el cero real en (1, 1+2/μ) es ζ_0.

**(ii) Cotas sobre ζ_0.**
- ζ_0^L ≤ exp(L · 2^{1−L}) < 1,0001.
- De D(ζ_0) = 0 se obtiene ζ_0 − 1 = ζ_0^L / Ĉ(ζ_0) ≤ 1,0001/μ, porque Ĉ(ζ_0) ≥ Ĉ(1) = μ.
- Para x ≥ 1, Ĉ(x) ≤ x^{L−1} μ y Ĉ'(x) ≤ (L−1) x^{L−2} μ.
- −D'(ζ_0) = Ĉ(ζ_0) − L ζ_0^{L−1} + (ζ_0 − 1) Ĉ'(ζ_0). Esto está entre μ − 1,0001 L > 0 y 1,0001 μ + 1,001 L ≤ 1,0002 μ. En particular D'(ζ_0) < 0 y el cero es simple.

**(iii) Descomposición.**
- En el anillo r < |z| < 1, el único polo de G es β_0 = 1/ζ_0. Los polos de F(1/z) son los 1/ζ con D(ζ) = 0, y por (i) sólo ζ_0 cumple 1 < |ζ| < R. F(z)² es analítica en |z| ≤ 1. No hay polos sobre |z| = r.
- Moviendo el contorno a |z| = r se obtiene a_v = Res_{β_0} G + E_v, con E_v = (1/2πi) ∮_{|z|=r} G.
- Cerca de β_0, D(1/z) ≈ −D'(ζ_0) ζ_0 (z − β_0)/z. Por lo tanto

  Res_{β_0} G = K ζ_0^{v+1},  con K = F(β_0)² ζ_0^{L−2} / (−D'(ζ_0)) > 0.

- [N] Validación (`exp10`): |a_v / (K ζ_0^{v+1}) − 1| ≤ 5,6·10⁻⁵, 3,7·10⁻⁶ y 2,4·10⁻⁷ para L = 8, 10, 12, en todas las clases.

**(iv) Cota inferior de K.**
- Por Jensen, F(β_0) = E[ζ_0^{−W}] ≥ ζ_0^{−μ} ≥ exp(−μ(ζ_0 − 1)) ≥ e^{−1,0001} > 0,3678.
- Entonces K ≥ 0,3678² / (1,0002 μ) > 0,1352/μ > 0,0676 · 2^{−L}.

**(v) Cota del error.**
- |E_v| ≤ r^{−v} · max_{|z|=r} |F(z)|² |F(1/z)|.
- r^{−v} ≤ R^L ≤ e.
- **|F(z)| en |z| = r.** |F(z)| ≤ F(r) = E[r^W] ≤ P(W ≤ T) + r^T.
  - P(W ≤ T) ≤ T · 2^{−L}, porque cada t es el final de una aparición con probabilidad 2^{−L}.
  - r^T ≤ e^{−T/(L+1)}.
  - Con T = ⌈(L+1) L ln 2⌉ queda F(r) ≤ φ := ((L+1) L ln 2 + 2) 2^{−L} ≤ L² 2^{−L}, usando L ≥ 19.
- **|F(1/z)| = |F(x)| en |x| = R.** |D(x)| ≥ 0,415 · 2^L / L − e, así que |F(x)| ≤ e / (0,415 · 2^L/L − e) ≤ 6,56 L 2^{−L}.
- **Total.** |E_v| ≤ e · (L² 2^{−L})² · 6,56 L 2^{−L} = e · 6,56 · L⁵ · 8^{−L}. Como K ≥ 0,0676 · 2^{−L}, queda

  ε := max_v |E_v| / K ≤ (e · 6,56 / 0,0676) · L⁵ 4^{−L} < 264 · L⁵ 4^{−L}.

- L⁵ 4^{−L} es decreciente para L ≥ 4, porque (1 + 1/L)⁵ < 4 si L ≥ 4. Para L = 3 falla: (4/3)⁵ ≈ 4,21. En L = 19 vale 9,0·10⁻⁶, así que ε < 2,4·10⁻³ para todo L ≥ 19. Con la φ exacta (sin la cota φ ≤ L² 2^{−L}), ε(19) = 1,28·10⁻³ (`exp10`).

**(vi) Conclusión.**
- Como ζ_0^{v+1} ≥ 1, |E_v| ≤ ε K ζ_0^{v+1}. Entonces a_v = K ζ_0^{v+1} (1 + θ_v) con |θ_v| ≤ ε.
- Por lo tanto max_v a_v / min_v a_v ≤ ζ_0^L (1+ε)/(1−ε) < 1,0001 · 1,005 < 1,01 < 2,46. ∎

## 3. Comentarios
- La prueba da algo más fuerte para L ≥ 19: P(V = v) es constante en [0, L] a menos de un factor 1,01. Es lo que se veía en `exp08`, donde el cociente max/min vale 1,00007 en L = 18. La monotonía exacta (Lema Q fuerte) no hace falta y sigue siendo [C] para L ≥ 19.
- Las constantes son groseras a propósito. La única entrada no trivial es la cota |c(w)| > 0,415 en |w| ≤ 10/19, que sale de que los períodos no nulos son ≥ 2 (salvo a^L). Es una versión elemental de las cotas de Guibas–Odlyzko.
- Qué conviene revisar con cuidado:
  - la orientación y el signo del residuo (validado numéricamente en (iii));
  - que |z| = r no encierra otros polos de F(1/z) entre r y 1 (lo da Rouché en (i));
  - la cota de P(W ≤ T).

## Archivos
- `experimentos/exp10_lema_q_asint.py` y `exp10_salida.txt`: validación de la descomposición y de la constante ε.
- `experimentos/exp08_lema_q.py` y `exp08_salida.txt`: Q exacto para L ≤ 18.
- `experimentos/exp07_exacto.py`: certificación directa para L ≤ 20.
