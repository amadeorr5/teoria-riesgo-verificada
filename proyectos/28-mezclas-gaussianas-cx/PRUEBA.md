# Proyecto 28 — El acoplamiento gaussiano de Jourdain–Pagès no es necesario (n = 3, d = 2)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para facilitar la búsqueda, la exploración numérica (LP) y la verificación.

## 0. Pregunta

Jourdain–Pagès (JMVA 209 (2025) 105448, arXiv:2410.07958, Teorema 1.1) comparan N(0,Σ) con Σ_i p_i N(0,Σ_i) y prueban la cadena (1.5) ⇒ (1.6) ⇒ (1.7):

- **(1.5)** Existe Γ ∈ S₊(nd), con bloques diagonales Σ_i, tal que Σ ≤ (p₁I,…,p_nI) Γ (p₁I,…,p_nI)ᵀ. Es decir, existe un acoplamiento gaussiano (Z_i), Z_i ~ N(0,Σ_i), con Cov(Σ p_i Z_i) ⪰ Σ.
- **(1.6)** N(0,Σ) ≤_cx Σ p_i N(x_i,Σ_i) para todos los x_i con Σ p_i x_i = 0. En particular vale el orden convexo centrado (x_i = 0).
- **(1.7)** √(ξᵀΣξ) ≤ Σ p_i √(ξᵀΣ_iξ) para todo ξ.

Lo que se sabía:

- Jourdain–Pagès comparan su condición necesaria (1.7) con la suficiente (1.5): "we have not been able to exhibit an example where the necessary condition is satisfied but the sufficient condition is not, we believe that the latter is stronger". Esa comparación ya la resolvió el registro de Zenodo (ver abajo). La pregunta Q1 de este proyecto no la formulan literalmente.
- Guéant (arXiv:2610.07404) prueba que con n = 2 todo es equivalente: el orden convexo centrado coincide con (1.7), y "the sufficient condition of Jourdain and Pagès is also necessary". Dice que "the case of mixtures with n ≥ 3 centred Gaussian components remains open".
- El registro de Zenodo (doi:10.5281/zenodo.23284190) prueba que (1.7) no implica el orden centrado con n = 3. Dice explícitamente que no decide si el orden convexo puede valer sin (1.5): "Our example does not decide whether full convex order can hold without that sufficient Gaussian-block certificate".
- Por lo tanto Q1 es la pregunta que dejan abierta Guéant (necesidad de (1.5) para n ≥ 3) y el registro de Zenodo.

**Pregunta Q1:** el orden convexo centrado, N(0,Σ) ≤_cx Σ p_i N(0,Σ_i), ¿implica (1.5)?

**Respuesta: no.**

## 1. Familia

Sean u_i = (cos α_i, sin α_i) con α_i ∈ {0, π/3, 2π/3}, p_i = 1/3, X ~ N(0, I₂) y

Y_λ ~ (1/3) Σ_{i=1}^3 N(0, λ² u_i u_iᵀ),  λ > 0.

Es decir, Y_λ = λ u_I g con I uniforme en {1,2,3} y g ~ N(0,1) independiente de I.

**Versión racional.** Se aplica M = diag(1, 1/√3), que preserva todas las condiciones porque son invariantes por transformaciones lineales invertibles. Queda X′ ~ N(0, diag(1, 1/3)) y componentes con covarianzas λ²·[[1,0],[0,0]], (λ²/4)·[[1,1],[1,1]] y (λ²/4)·[[1,−1],[−1,1]]. Con λ = 19/10 todas las entradas son racionales.

## 2. Resultados

**Proposición 1 ((1.7) y (1.5) en la familia) [D].**

- (a) (1.7) vale si y sólo si λ ≥ √3.
- (b) (1.5) vale si y sólo si λ ≥ 2.

*Prueba de (a).* Para un ξ unitario a ángulo θ, Σ_i (λ/3)|cos(θ − α_i)| alcanza su mínimo λ√3/3 en θ = π/6 (módulo π/3). La condición es 1 ≤ λ/√3.

*Prueba de (b).* Las componentes son de rango uno, así que en cualquier acoplamiento gaussiano Z_i = λ u_i g_i con (g_i) gaussiano de correlación R. Entonces (1.5) dice que existe R de correlación con (λ²/9) U R Uᵀ ⪰ I, donde U = [u₁ u₂ u₃].

- Las u_i forman un marco ajustado, U Uᵀ = (3/2) I, así que G = UᵀU cumple G² = (3/2)G y sus autovalores son 0 y 3/2.
- **Si λ < 2 no hay solución (certificado de Farkas).** Tomamos Λ = I e y = (λ²/6)(1,1,1). Vale diag(y) − (λ²/9)G = (λ²/9)((3/2)I − G) ⪰ 0, y Σ y_i = λ²/2 < 2 = tr(Λ Σ).
- Para toda R de correlación: tr(Λ((λ²/9)URUᵀ − I)) = (λ²/9) tr(GR) − 2 ≤ Σ y_i − 2 < 0. Por lo tanto (λ²/9)URUᵀ − I no es PSD.
- **Si λ ≥ 2, R = G funciona.** G tiene diagonal 1 y es PSD, y U G Uᵀ = (U Uᵀ)² = (9/4)I, así que (λ²/9)UGUᵀ = (λ²/4)I ⪰ I. ∎

En coordenadas racionales el certificado es Λ′ = diag(1,3), con el mismo y. Para λ = 19/10, `experimentos/exp04` lo verifica en aritmética exacta: diag(y) − WᵀΛ′W tiene autovalores {361/600, 0, 0} y la brecha es tr(Λ′Σ′) − Σy = 39/200 > 0.

**Teorema 2 (orden convexo sin (1.5)) [D].** Si λ ≥ π/√3 ≈ 1,8138, entonces X ≤_cx Y_λ.

En consecuencia, para λ ∈ [π/√3, 2), por ejemplo λ = 19/10, vale el orden convexo centrado y (1.5) falla. La condición suficiente de Jourdain–Pagès **no es necesaria** con n = 3 y d = 2.

*Prueba: acoplamiento de martingala explícito.* Sea a = 2/π.

1. **Polares.** Escribimos X = R e(Θ), con R de Rayleigh y Θ uniforme, independientes.
2. **Hexágono.** Los vértices del hexágono regular inscrito en el círculo unidad son w_k = (cos kπ/3, sin kπ/3), k = 0,…,5. Cada w_k es s_k u_{i_k}, con i_k = k mod 3 y s_k = +1 si k < 3, −1 si no. Su radio interior es √3/2.
   Como aλ ≥ 2/√3, el punto e(θ)/(aλ) está dentro del hexágono. Si θ ∈ [kπ/3, (k+1)π/3] y φ = θ − kπ/3:
   e(θ)/(aλ) = α w_k + β w_{k+1},  con α = 2 sin(π/3 − φ)/(√3 aλ), β = 2 sin φ/(√3 aλ),
   y α + β = 2 cos(φ − π/6)/(√3 aλ) ≤ 1.
3. **Elección de recta y signo.** Dado X, elegimos (I, S) así:
   - (i_k, s_k) con probabilidad α;
   - (i_{k+1}, s_{k+1}) con probabilidad β;
   - la tercera recta, con signo ±1 equiprobable, con probabilidad 1 − α − β.
   Entonces Σ P(I=i, S=s | X) · s u_i = e(Θ)/(aλ).
4. **Variable gaussiana.** Sea V uniforme en [0, 2π), independiente de todo lo anterior. Definimos g = S·R·|cos V| e Y = λ u_I g.
5. **Martingala.** E[g | X, I, S] = S·R·E|cos V| = a S R. Por lo tanto
   E[Y | X] = λ a R Σ_{i,s} P(I=i, S=s | X) s u_i = R e(Θ) = X.
6. **Ley de Y.**
   - La regla de elección depende sólo de Θ y es equivariante por rotaciones de π/3, que permutan las rectas. Como Θ es uniforme, P(I = i) = 1/3.
   - Por la simetría antipodal (θ ↦ θ + π cambia s_k por −s_k), dado I = i el signo S es ±1 equiprobable. Además S es independiente de R y de V, porque la regla no mira R.
   - Entonces, dado I = i, g = S R |cos V| tiene la ley de R cos V′ con V′ uniforme, es decir N(0,1).
   - Por lo tanto Y = λ u_I g tiene la ley de Y_λ.
7. **Conclusión.** (X, Y) es una martingala de un paso con las marginales correctas. Por Strassen (o directamente por Jensen condicional), X ≤_cx Y_λ. ∎

Para λ = 19/10 la hipótesis es 3λ² = 10,83 ≥ π² ≈ 9,87.

*Por qué no es gaussiano.* El acoplamiento elige la recta según la dirección de X. En (1.5), en cambio, el índice es independiente y las medias condicionales son lineales.

*Heurística, sin prueba:* con P(I = i | X) constante, la mejor elección sería la gaussiana, que exige λ ≥ 2. (Un argumento de varianza lo confirma en un caso: si P(I = i | X) = 1/3 y E[g | X, I = i] = h_i(X), la identidad (λ/3) Σ u_i h_i(X) = X y Var h_i ≤ 1 obligan a 12/λ² ≤ 3. Ver `PRUEBA_2.md`.)

*La cota π/√3 es justa para esta construcción.* α + β alcanza su máximo 2/(√3 aλ) = π/(√3 λ) en φ = π/6, y eso es ≤ 1 si y sólo si λ ≥ π/√3. Por ejemplo, con λ = 1,8 el máximo es ≈ 1,0077 > 1. Para bajar hasta √3 hace falta otra construcción (`PRUEBA_2.md` §1).

**Corolario 2′ (covarianzas definidas positivas) [D].** Sea λ = 19/10 y 0 ≤ δ < 4693/651100 ≈ 0,0072. Para Σ = (1+δ)I y Σ_i = λ² u_i u_iᵀ + δI vale el orden convexo centrado y (1.5) falla. El ejemplo no es un artefacto de las componentes de rango uno.
- **Orden convexo.** Se suma N(0, δI) independiente a X y a Y_λ en el Teorema 2. Sumar ruido independiente preserva ≤_cx.
- **(1.5) falla.** Certificado de Farkas con bloques completos: Λ = I e Y = diag(Y₁, Y₂, Y₃), con Y_i = (y/λ²) u_i u_iᵀ + 5 v_i v_iᵀ, v_i ⊥ u_i unitario, y = λ²/6 + η y η = (2 − λ²/2)/6.
  - Y − (1/9)(J ⊗ I₂) es definida positiva: los seis menores principales líderes son > 0, verificados exactamente en ℚ(√3), y el autovalor mínimo es ≈ 3,25·10⁻³.
  - Σ_i tr(Y_i Σ_i) = 761/400 + (22421/1444)δ < 2 + 2δ = tr Σ si y sólo si δ < 4693/651100.
  - Para todo Γ factible: tr(Λ(PΓPᵀ − Σ)) ≥ 0 y tr((Y − PᵀΛP)Γ) ≥ 0, y juntas dan Σ tr(Y_iΣ_i) ≥ tr Σ, que es una contradicción.
  - Verificación en `experimentos/exp07`.

## 3. Numérica

- [N] `exp02`: un LP sobre acoplamientos "angulares" (P(I=i|X) y medias condicionales dependientes sólo de Θ), en una grilla de θ y de k, es factible hasta λ ≈ 1,7321 ≈ √3. Sugiere que en esta familia el orden convexo vale exactamente cuando vale (1.7) [C]. La construcción exacta del Teorema 2 cubre λ ≥ π/√3. La solución del LP muestra medias condicionales casi constantes, ≈ ±2/π, y de ahí salió la construcción.
- [N] `exp03`: Monte Carlo del acoplamiento del Teorema 2 con λ = 1,9 y 2·10⁶ muestras.
  - P(I=i) ≈ 1/3.
  - g | I tiene media ≈ 0 y varianza ≈ 1, con p-valores KS de 0,68, 0,85 y 0,45.
  - E[Y − X | celda]: el máximo es 2,2 errores estándar en 36 celdas.
- [D] `exp04`: certificado de Farkas exacto para λ = 19/10.
- [D] `exp07`: certificado con bloques completos para Σ_i + δI, δ < 4693/651100 (Corolario 2′).

## 4. Qué queda abierto

- **¿Orden convexo ⇔ (1.7) en esta familia** (λ ∈ [√3, π/√3))? El LP dice que sí. Respondido afirmativamente en `PRUEBA_2.md` §1 [D, revisado en `revision_2.md`].
- **(Q2)** ¿(1.6) (orden para todos los corrimientos de medias) vale en el ejemplo, o (1.6) ⇔ (1.5)? Si (1.6) fallara aquí, la pregunta "¿(1.6) ⇒ (1.5)?" seguiría abierta.
- ¿Hay una caracterización general del orden convexo con n ≥ 3 (un SDP o un LP sobre acoplamientos angulares)?

## 5. Estado

[D] La Proposición 1, el Teorema 2 y el Corolario 2′ tienen pruebas cortas y los certificados están verificados en aritmética exacta. Revisados (`revision.md`, 03/12/2026), con las correcciones aplicadas. El certificado de Farkas para λ = 19/10 está en Lean (`lean/CertificadoFarkas.lean`). El umbral exacto (√3) y Q2 están en `PRUEBA_2.md`.
