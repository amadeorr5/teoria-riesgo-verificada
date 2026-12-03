# Proyecto 30, PRUEBA_3: ninguna S(1,β) con 0 < β ≤ 1 es super Cauchy (β* = 0) [D]

Este archivo cierra la Conjetura de PRUEBA_2 §4 (β* = 0). PRUEBA.md y PRUEBA_2.md están en revisión y no se tocan.

> **Nota de prioridad (2026-12-03).** El enunciado del Teorema 7 **no es nuevo**: lo prueba G. C. de M. Paiva, zenodo.24467497 v2 (23/11/2026), Prop. 3.6, punto (b), con α = 1 y β₁ = 0.
> - Paiva usa la cola derecha: el término (β₂ − β₁) log y/y² de la cola de S(1,β) hace que φ − Lx ~ c·log x → +∞.
> - Lo de este archivo es una **prueba alternativa**. Usa la cola izquierda y una descomposición exacta, X = (1−β)C + βY + s.
> - Cita sólo hechos de primer orden y la transformada de Laplace de S(1,1). En cambio, Paiva usa una expansión de segundo orden de la cola, que deduce de la estabilidad.
> - Hay que citar a Paiva como fuente del resultado. Ver la nota de prioridad de PRUEBA.md.

Al final no hizo falta la expansión de Zolotarev. Alcanzó con una descomposición exacta de S(1,β) como Cauchy más S(1,1) independientes. Lo único que se cita es la cola de primer orden y la transformada de Laplace de S(1,1), que son estándar.

## Enunciado

**Teorema 7.** Sea X ~ S(1,β) en la parametrización 1 de Nolan, con 0 < β ≤ 1:

E e^{itX} = exp(−|t|(1 + iβ(2/π) sgn(t) log|t|)).

Entonces C ≰_skew X, es decir, X no es super Cauchy. Como S(1,0) es la Cauchy, dentro de la familia {S(1,β) : 0 ≤ β ≤ 1} la única super Cauchy es β = 0.

- El caso β = 1 ya está probado como Teorema 4 de PRUEBA.md, con certificado por intervalos (exp06).
- Acá se prueba 0 < β < 1.
- ≤_skew es invariante por afines crecientes. Por eso el resultado no depende de la parametrización ni de la escala; para α = 1 las parametrizaciones 0 y 1 difieren en una traslación.

## Hechos que se usan

Llamamos Y ~ S(1,1) (parametrización 1) y C a la Cauchy estándar, con F_C(v) = 1/2 + arctan(v)/π.

- **(H1) Descomposición.** Si C e Y son independientes, entonces X =d (1−β)C + βY + s, con s = (2/π) β log β.
  - Prueba: la función característica de (1−β)C + βY tiene exponente −(1−β)|t| − β|t|(1 + i(2/π) sgn t · log(β|t|)), que es igual a −|t|(1 + iβ(2/π) sgn t · log|t|) − i(2/π)(β log β) t. ∎
  - Control [N]: exp10 compara la convolución con la F_X de scipy (S1), con β ∈ {0,2; 0,5; 0,8} y x ∈ {−5, −1, 2}. Coinciden hasta 1e−5, el error de cuadratura.
- **(H2) Cola izquierda liviana de Y.** Para γ > 0, E e^{−γY} = exp((2/π) γ log γ) < ∞.
  - Referencia: Samorodnitsky–Taqqu, *Stable Non-Gaussian Random Processes* (1994), Prop. 1.2.12. También sale de continuar analíticamente el exponente en t = iγ.
  - Control [N]: exp10, con γ = 1/2, 1, 2, coincide hasta 1e−6.
  - Consecuencias: E[Y⁻] < ∞, y por Chernoff P(Y ≤ −u) ≤ e^{−u} E e^{−Y} = e^{−u}.
- **(H3) Colas de primer orden.**
  - P(Y > t) · t → 2/π.
  - Para X: T(y) := P(X ≤ −y) cumple T(y) · y → (1−β)/π.
  - Referencia: Samorodnitsky–Taqqu, Prop. 1.2.15, con C₁ = 2/π.

## Prueba (0 < β < 1)

**Paso 1: la concavidad obliga a que D(x) = K(x) − x/(1−β) sea no creciente.**

- Sea K = F_C⁻¹∘F_X = −cot(πF_X). Está definida en todo ℝ, porque X tiene soporte ℝ cuando β < 1.
- Supongamos que X es super Cauchy, o sea que K es cóncava (PRUEBA.md, "Forma equivalente").
- Fijamos x₀. La pendiente de la cuerda s(x) = (K(x₀) − K(x))/(x₀ − x) es no decreciente cuando x baja hacia −∞, porque K es cóncava.
- Por (H3), K(−y) = −cot(πT(y)) ~ −1/(πT(y)) ~ −y/(1−β). Entonces K(x)/x → 1/(1−β) y s(x) → 1/(1−β) cuando x → −∞.
- Luego s(x) ≤ 1/(1−β) para todo x < x₀, es decir D(x) ≥ D(x₀). En particular, D está acotada inferiormente en (−∞, x₀].

**Paso 2: cota superior de T con un término log y / y².**

- Sea y′ = y + s. Por (H1), T(y) = E[g(y′ + βY)], con g(w) = F_C(−w/(1−β)).
- g es no creciente, g ≤ 1, y g(w) ≤ (1−β)/(πw) para w > 0, porque arctan(1/v) ≤ 1/v.
- Partimos según A = {Y ≤ −y′/(2β)}. Fuera de A vale w = y′ + βY ≥ y′/2 > 0. Entonces

  T(y) ≤ P(A) + ((1−β)/π) · E[1/(y′ + βY); Aᶜ].

- Usamos la identidad 1/(y′+βY) = 1/y′ − βY/(y′(y′+βY)). En Aᶜ hay dos cotas:
  - si 0 ≤ Y ≤ y′, entonces Y/(y′+βY) ≥ Y/((1+β)y′);
  - si Y < 0, entonces Y/(y′+βY) ≥ −2Y⁻/y′.
- Además Y/(y′+βY) ≥ 0 cuando Y > y′. Juntando,

  E[1/(y′+βY); Aᶜ] ≤ 1/y′ − (β/y′²) · [ m(y′)/(1+β) − 2E Y⁻ ],

  con m(t) = E[Y; 0 ≤ Y ≤ t].
- Por (H3): m(t) = ∫₀ᵗ (P(Y > u) − P(Y > t)) du ≥ (2/π − ε) log t − C_ε. Es decir, la media truncada diverge como log t.
- Por (H2), P(A) ≤ e^{−y′/(2β)}, que es o(1/y²).
- También (1−β)/(πy′) = (1−β)/(πy) + O(1/y²).
- Resultado: para todo ε > 0 hay C con

  Δ(y) := (1−β)/(πy) − T(y) ≥ c_ε · log y / y² − C/y²,   c_ε = β(1−β)(2/π − ε)/(π(1+β)) > 0.

**Paso 3: D(−y) → −∞.**

- Sea φ(u) = 1/u − cot u = Σ_{n≥1} 2^{2n}|B_{2n}| u^{2n−1}/(2n)!. Tiene coeficientes positivos, así que φ(u)/u crece, y φ(1) = 0,358 < 1. Por eso cot u ≥ 1/u − u en (0, 1].
- Para y grande, πT(y) ≤ 1. Entonces

  K(−y) = −cot(πT) ≤ −1/(πT) + πT.

- Además 1/(πT) = 1/((1−β)/y − πΔ) ≥ (y/(1−β)) · (1 + πΔy/(1−β)), porque 1/(1−z) ≥ 1 + z.
- Resulta D(−y) = K(−y) + y/(1−β) ≤ −πΔ(y) · y²/(1−β)² + πT(y) ≤ −π(c_ε log y − C)/(1−β)² + O(1/y), que tiende a −∞.
- Eso contradice el Paso 1. Por lo tanto K no es cóncava y X no es super Cauchy. ∎

## Comentarios

- **La constante exacta.** La prueba usa una cota cruda: el factor 1/(1+β) en c_ε sale de acotar Y ≤ y′ dentro de la media truncada. Lo que sugiere el cálculo heurístico es T(y) = (1−β)/(πy) − (2β(1−β)/π²) log y / y² + O(1/y²) [C].
  - Ese valor resulta de restar el término log y / y² de la propia cola derecha de Y, que es +(4/π²) log t / t².
  - La β = 0 obliga a esa cancelación, porque la Cauchy no tiene término logarítmico.
  - exp09 [N, scipy S1] da (lead − T) · y²/log y ≈ 0,028–0,029 para β = 0,2 (predicho 0,0324), 0,040–0,044 para β = 0,5 (predicho 0,0507) y 0,025–0,027 para β = 0,8 (predicho 0,0324). Los valores suben despacio, como corresponde a una corrección O(1/y²) dividida por log y.
  - exp09 también muestra D(−y) siguiendo −(2β/(π(1−β))) log y más una constante. Para y ≥ 100–300, scipy da T = 0 por underflow; esas filas no se usan.
  - Nada de esto entra en la prueba.
- **Por qué falla la concavidad.** La no concavidad se ve en la cola izquierda, que es la cola pesada de la Cauchy que "le falta" a X. Es la misma idea que el argumento heurístico de PRUEBA_2 §4, ahora riguroso.
- **β = 1 no lo cubre este argumento.** Allí la cola izquierda es liviana y K(x) → −∞ más rápido que lineal. El caso queda probado por el certificado del Teorema 4.
- **β < 0.** No se trata. Por reflexión, que X sea super Cauchy con −β es lo mismo que X ≤_skew C con β. Es otra pregunta: si S(1,β) es sub Cauchy.
- **Revisión.** Igual que el resto del proyecto 30, esto no tiene revisión independiente todavía. El estado [D] es el del autor de la prueba hasta que vuelva la revisión.

## Archivos

- `experimentos/exp09_cola_izquierda.py`, `exp09_salida.txt`: segundo orden de la cola izquierda y D(−y) [N].
- `experimentos/exp10_descomposicion.py`, `exp10_salida.txt`: (H1) y (H2) [N].
