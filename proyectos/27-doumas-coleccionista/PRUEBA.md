# Proyecto 27 — Conjetura de Doumas: s_n = π²/6 + n w_n − n² c_n² es decreciente

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para facilitar la búsqueda, la verificación numérica y la redacción.

**Novedad: probablemente ya resuelta por otro autor.** K. K. Giam, "Decreasing nature of a sequence related to the Coupon Collector's problem", *Statist. Probab. Lett.* 236 (2026) 110790, doi:10.1016/j.spl.2026.110790, publicado en línea el 21/04/2026 (preprint en SSRN 6447308).
- Cita a Doumas 2022 y su título es exactamente la conjetura.
- **No pudimos leerlo**: ScienceDirect y SSRN devuelven 403 y OpenAlex no tiene el abstract.
- Lo encontramos el 03/12/2026 entre los trabajos que citan Doumas 2022 en OpenAlex. El radar R30 se armó desde arXiv:2603.11129 (marzo de 2026), que todavía la daba por abierta.
- Lo que sigue es una prueba propia, escrita antes de leer la de Giam. Puede coincidir con la suya o no.

## 1. Fuente

- A. V. Doumas, *SPL* 185 (2022) 109426: V[M_{N(n)}] ~ s_n N², y conjetura que s_n decrece.
- A. V. Doumas, "An inequality involving alternating binomial sums", *SPL* (2026) 110735, arXiv:2603.11129 (TeX leído). Prueba s_n = Var(ln W) con W = max(X₁,…,X_n), X_i iid Exp(1). De ahí sale s_n > 0. Cierra con: "it was conjectured that the sequence … is decreasing in n. This question remains open."

## 2. Resultado [D]

**Teorema.** Sea Y_x = ln W_x, donde W_x tiene distribución (1 − e^{−w})^x en w > 0, con x > 0 real.
- Para x < y, la función ψ = G_y^{−1} ∘ G_x (con G_x la distribución de Y_x) cumple ψ(Y_x) ~ Y_y y es una contracción estricta: |ψ(a) − ψ(b)| < |a − b| para a ≠ b.
- En particular Y_y ≤_disp Y_x y Var(Y_y) < Var(Y_x).
- Con x = n e y = n+1, **s_{n+1} < s_n para todo n ≥ 1.**

**Prueba.**

1. **Reducción.** Sea F(z) = 1 − exp(−e^z), la distribución de ln E. Entonces G_x = F^x, y con t = x/y ∈ (0,1) queda ψ(z) = F^{−1}(F(z)^t).
   - Con u = e^z y v = e^{ψ(z)}, la relación es 1 − e^{−v} = (1 − e^{−u})^t.
   - Derivando: ψ′(z) = t·r(u)/r(v), con r(w) = w/(e^w − 1).
2. **Cambio de variables.** Sea p = 1 − e^{−u}. Entonces r(u) = k(p) y r(v) = k(p^t), donde k(q) = −ln(1−q)(1−q)/q.
   - Sea s = −ln p y K(s) = k(e^{−s}). La condición ψ′ < 1 es K(ts) > t K(s).
   - Esto vale para todo t ∈ (0,1) si K(s)/s es estrictamente decreciente en s > 0.
3. **K(s)/s es estrictamente decreciente.** Con a = e^{−s}, K(s)/s = h(a) := (1−a) ln(1−a)/(a ln a), y hay que ver que h es estrictamente creciente en a ∈ (0,1).
   - Sea g(x) = x ln x < 0 en (0,1), de modo que h(a) = g(1−a)/g(a). Entonces (ln h)′(a) = −[μ(a) + μ(1−a)], con μ(x) = g′(x)/g(x) = 1/x + 1/(x ln x).
   - Multiplicando por a(1−a) > 0, la condición μ(a) + μ(1−a) < 0 equivale a (1−a)/(−ln a) + a/(−ln(1−a)) > 1.
   - Como −ln x < (1−x)/x en (0,1), el primer sumando es > a y el segundo es > 1−a. La suma es > 1. ∎
4. **Conclusión.** ψ′ < 1 en todo ℝ, así que por el valor medio ψ es una contracción estricta. Entonces
   Var(Y_y) = Var(ψ(Y_x)) = ½E[(ψ(Y) − ψ(Y′))²] < ½E[(Y − Y′)²] = Var(Y_x),
   con Y, Y′ copias independientes de Y_x. La desigualdad es estricta porque Y ≠ Y′ con probabilidad 1. ∎

**Observación (criterio general).** Para el máximo de n copias iid de una variable con distribución continua F y densidad f, las mismas cuentas muestran lo siguiente. Si Φ(p) = f(F^{−1}(p))/p (la tasa de falla invertida en el cuantil p) cumple que s ↦ Φ(e^{−s})/s es decreciente, entonces los máximos decrecen en orden dispersivo.
- Para ln E, Φ(e^{−s})/s = K(s)/s, y vale.
- Para la exponencial misma, Φ(e^{−s})/s = (e^s − 1)/s, que crece: los máximos crecen en dispersión, como se sabe.
- No verificamos si este criterio está en la literatura (Kochar, Khaledi, Shaked–Shanthikumar §3.B).

## 3. Numérica [N] (`experimentos/exp01`)
- s_n por las sumas alternadas, a 200 dígitos, coincide con Var(ln M_n) por cuadratura para n = 1, 2, 3, 5, 10.
- s_n es estrictamente decreciente para n = 1,…,300, con s_300 = 0,03724.
- h es creciente en una grilla de (0,1).
- max ψ′ = 0,99999 < 1 en una grilla con n ∈ {1, 2, 5, 50, 1000}.

## Estado
- Prueba [D] propia, sin revisión.
- Novedad: **muy probablemente ya resuelta** (Giam 2026). Antes de cualquier uso hace falta leer el paper de Giam (acceso UBA) y comparar los métodos.
- Si la prueba de Giam es distinta, esta sirve a lo sumo como prueba alternativa corta, más la generalización a x real y al orden dispersivo.
