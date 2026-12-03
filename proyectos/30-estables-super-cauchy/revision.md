# Proyecto 30: revisión independiente de PRUEBA.md, PRUEBA_2.md, PRUEBA_3.md y PRUEBA_4.md

Fecha: 2026-12-03. Revisión adversarial pedida por Amadeo Rodríguez Ribas (autor del proyecto). No se tocó ningún archivo existente. Lo nuevo es este archivo, `experimentos/revision.py` (partes A a J, sólo mpmath/sympy, un proceso) y `experimentos/revision_salida.txt`.

Marcas: **[V]** verificado por mí (a mano o con cálculo propio independiente); **[V-N]** verificado numéricamente por mí, sin certificado; **[cita]** se apoya en una referencia que confirmé que existe y dice eso, pero no re-probé; **[cita-NV]** cita no verificada.

## Resumen de veredictos

| Afirmación | Archivo, líneas | Veredicto |
|---|---|---|
| Definiciones, dirección del orden, forma equivalente K = −cot(πG) cóncava | PRUEBA 32–46 | **Correcto** [V] (contra el fuente LaTeX de arXiv:2411.10139v2) |
| Teorema 1: Z_{24/25} y Z_{97/100} no son super Cauchy | PRUEBA 48–64 | **Correcto** [V]; recomputado por serie y por Kanter, coincide en todos los dígitos que muestra la tabla |
| Umbral α* ≈ 0,95534 | PRUEBA 66–78 | **Bien rotulado [N]/[C]**; mi barrido confirma el cambio de signo entre 0,95 y 0,956 [V-N] |
| Proposición 2 (Lévy) | PRUEBA 82–96 | **Correcta** [V]; **no es nueva** (Paiva, Prop. 3.6(a)) |
| Proposición 3 (reducción con (M)) | PRUEBA 98–125 | Correcta como reducción, (M) rotulada como hipótesis; **la cita de Bobkov–Chistyakov (l. 110) no la pude confirmar** y la cota conocida que encontré es más débil; ya no se usa (Lema 5, Teorema 8) |
| Teorema 4: S(1,1) no es super Cauchy | PRUEBA 127–139 | **Correcto** [V]; no es nuevo (Paiva 3.6(b)) |
| Lema 5 (f̃ ≤ k/e) | PRUEBA_2 15–19 | **Correcto** [V] |
| Teorema 6 (α ≤ 1/c) | PRUEBA_2 25–47 | **Correcto** dado Simon 2011 [V + cita] |
| Certificados S(1,1/5), S(1,1/2) | PRUEBA_2 69–71 | **Correctos** [V] |
| β* = 0 rotulado como conjetura en PRUEBA_2 | PRUEBA_2 60, 67 | Sí, rotulado [C] |
| Teorema 7: ninguna S(1,β), 0 < β < 1, es super Cauchy | PRUEBA_3 9–77 | **Correcto** [V]; no es nuevo (Paiva 3.6(b)), es una prueba alternativa por la cola izquierda |
| Teorema 8: Z_α super Cauchy para todo α ≤ 1/2 | PRUEBA_4 21–56 | **Correcto** dado Simon 2011 [V + cita]; el margen 0,22507 > 0,21835 lo re-certifiqué con intervalos propios |
| Novedad | README, PRUEBA (nota de prioridad) | Paiva (Zenodo 24467497, v2, 23/11/2026) cubre Lévy, S(1,β) y la no monotonía en β. **No** cubre Teorema 1, α* ni Teorema 8 |

No encontré errores matemáticos en ningún resultado. Las observaciones son de citas, de rotulado y de novedad.

## 1. Fuente y definiciones (PRUEBA §0, l. 30–46) [V]

Leí el fuente LaTeX de arXiv:2411.10139v2 (`stable-rev.tex`).
- Def. de ≤_skew: F ≤_skew G si G⁻¹∘F es convexa. Clase super Cauchy: S(F_C) = {G : F_C ≤_skew G}. Coincide con PRUEBA l. 32–33.
- Criterio (6) de Müller: f(F⁻¹(u))/g(G⁻¹(u)) no decreciente. Coincide (l. 34).
- Teorema 2.5 (`th:stable-d-`): S(α,β) ∈ D⁻ si y sólo si (α = 1, β ≥ 0) o (α < 1, β = 1), en la parametrización 1 de Nolan. Coincide (l. 35).
- Sección 4: las dos preguntas están textualmente como las cita PRUEBA l. 36–37. La de monotonía en β se refiere a α = 1.
- Dirección: SC ⇔ G⁻¹∘F_C convexa ⇔ su inversa K = F_C⁻¹∘G = −cot(πG) cóncava. Correcto (la inversa de una creciente convexa es cóncava). Un contraejemplo necesita cuerda − K(s₂) > 0, que es lo que se certifica.
- Normalización: S(α,1) de Nolan (α < 1) es cos(πα/2)^{−1/α}·Z_α más una traslación, y ≤_skew es invariante por afines crecientes. Correcto.

**Controles del criterio en casos que Müller prueba** (parte A, [V-N]):
- Fréchet(1) y |Cauchy|: K cóncava en (0,1; 20) (máx K″ = −2,4·10⁻⁴ y −1,3·10⁻⁴): super Cauchy, como prueba Müller.
- |Cauchy| respecto de la Fréchet: F_Fr⁻¹∘G tiene derivada segunda > 0 para x grande: no es super Fréchet, como prueba Müller.
- Normal: cuerda − K = 104,85 > 0 en (1, 2, 3): no super Cauchy (control negativo).

## 2. Teorema 1, α = 24/25 y 97/100 (PRUEBA l. 48–64) [V]

**Serie.** 1 − G(s) = (1/π) Σ_{n≥1} (−1)^{n+1} Γ(nα)/n! · sin(nπα) s^{−nα} es la serie clásica de Pollard/Feller para E e^{−tZ} = e^{−t^α}. La verifiqué de dos maneras independientes:
- con α = 1/2 coincide con erfc(1/(2√s)) (error 1,3·10⁻⁵¹);
- contra la integral de Kanter, P(Z ≤ s) = (1/π)∫₀^π exp(−A(u) s^{−α/(1−α)}) du, cuya normalización la comprobé por momentos de Mellin: E Z^u = Γ(1−u/α)/Γ(1−u) con u = −1 y u = 1/2, en 15 dígitos (parte B).

**Cota de cola.** Γ alcanza su mínimo en 1,461632…, así que Γ(nα) ≤ Γ(n) si nα ≥ 1,4617 y n ≥ 2. Entonces |término_n| ≤ x^n/(πn), con x = s^{−α} < 1 en todos los puntos usados (x ≤ 1,25^{−0,96} ≈ 0,807), y la cota geométrica de la cola es correcta. Mi implementación corta cuando la cola es < 10⁻⁴⁵ (n = 146 a 553).

**Recomputación (parte B).**

| α | s | G por serie | G por Kanter | diferencia |
|---|---|---|---|---|
| 0,96 | 1,25 | 0,879818494469216198115081 | idem | 1,7·10⁻⁴⁷ |
| 0,96 | 1,40 | 0,913821847861907152822247 | idem | 6,4·10⁻³⁹ |
| 0,96 | 1,55 | 0,933075953670020520186386 | idem | 1,4·10⁻³³ |
| 0,97 | 1,2 | 0,888029695002365995747869 | idem | 1,8·10⁻⁴³ |
| 0,97 | 1,5 | 0,944340199003918882123468 | idem | 5,9·10⁻²⁸ |
| 0,97 | 2,0 | 0,970012150188259439568680 | 0,…9440 | 3,3·10⁻²⁰ |

Cuerda − K(s₂): **8,16181953579·10⁻⁴** (α = 24/25) y **1,11192636929·10⁻²** (α = 97/100), por los dos métodos. Coinciden con la tabla de PRUEBA l. 57–58. El signo es el que refuta la concavidad. La diferencia 3·10⁻²⁰ con α = 0,97, s = 2 es de la cuadratura de Kanter, no de la serie; no afecta el signo (el margen es 10⁻²).

Nota sobre mis propias corridas: la primera marcó "MAL" para α = 0,97 sólo porque exigía coincidencia serie–Kanter en 10⁻²⁵; con 10⁻¹⁵ (la precisión de la cuadratura) pasa. También tuve que reescribir la fórmula de Nolan en escala logarítmica: con exp(V) directo, mpmath se quedaba calculando exponenciales gigantes cerca de θ = π/2. Ninguna de las dos cosas afecta a los certificados del autor.

**Conclusión.** El Teorema 1 es correcto y refuta la primera pregunta de Müller en la familia α < 1, β = 1. Z_{24/25} está en D⁻ por el Teorema 2.5 de Müller.

## 3. Umbral α* (PRUEBA l. 66–78) [V-N]

Parte F: barrido de cuerdas en tríos consecutivos de s ∈ [1,2; 1,7]:
- α = 0,95: máx (cuerda − K) = −1,8·10⁻⁵ (cóncava en la grilla);
- α = 0,956: máx = +3,0·10⁻⁶ (no cóncava).

Es consistente con α* ≈ 0,95534. **Está bien rotulado como [N] y "Conjetura [C]"** (l. 77–78). Lo que no está probado: que Z_α sea super Cauchy para α ∈ (1/2, α*); la numérica sólo mira una ventana de s (aunque `exp02` hace un barrido global con Q). El enunciado "si y sólo si" debe quedar como conjetura.

## 4. Proposición 2, Lévy (PRUEBA l. 82–96) [V]

Revisé a mano las tres regiones.
- x ≥ √3: 1/y − cot y = Σ 2y/(n²π² − y²) ≤ 4y/π² ≤ y/2 en (0, π/2], la cota de Mills y x² + 3 ≥ 6 > 2πe^{−3}. Correcto.
- x_q ≤ x ≤ √3: lado izquierdo ≤ 0 ≤ derecho. Correcto.
- 0 < x < x_q: D ≥ xφ(x) porque φ decrece en [0, x]; cot z ≤ 1/z. Correcto.

Parte D: la desigualdad final en una grilla de (0, 10] (mín 3,76), 1/N² =_d 2Z_{1/2} y x_q = 0,6744897502 [V-N].

**No es nueva**: Paiva, Prop. 3.6(a), prueba lo mismo con un argumento de tres regiones muy parecido (lo leí en el PDF de la v2).

## 5. Proposición 3 y la cita de Bobkov–Chistyakov (PRUEBA l. 98–125)

- El cambio de variable a y = log s y la condición (∗) ℓ − 1 ≤ 2πf̃ cot(πF̃) son correctos [V]: con K(s) = K̃(log s), K″ = (K̃″ − K̃′)/s², y −Ψ″/Ψ′ = 2π cot(πp).
- (M) está **claramente rotulada como hipótesis** en el título ("[D salvo una hipótesis (M) verificada numéricamente]", l. 98) y en l. 125. Mi parte E reproduce F̃(y_m) = 0,365; 0,352; 0,332; 0,317 para α = 0,1; 0,25; 0,4; 0,5 [V-N].
- (c), la varianza por Mellin: correcta [V] (abajo, §8).
- **Cita problemática (l. 110):** "Para una densidad log-cóncava, sup f̃ ≤ 1/σ (Bobkov–Chistyakov)". No encontré esa constante. Lo que sí está publicado y leí (Bobkov–Madiman, arXiv:1006.2883, ec. (11), densidades log-cóncavas en ℝ) es σ/√2 < 1/sup f ≤ √12 σ, es decir 1/(√12 σ) ≤ sup f < √2/σ. Con esa cota, σ ≥ π/√2 sólo da f̃ < 2/π ≈ 0,64, y el caso 2 necesita f̃ ≤ 1/2: no alcanza. **Recomiendo no usar esa cita.** No hace daño hoy, porque PRUEBA_2 (Lema 5) y PRUEBA_4 la reemplazan, pero PRUEBA.md l. 110 sigue diciéndola: conviene una nota que remita al Lema 5.

## 6. Teorema 4, S(1,1) (PRUEBA l. 127–139) [V]

- Fórmula de Nolan (Teorema 3.3, β = 1): mi `G_nolan_11` (con log V y corte, para no calcular exponenciales gigantes) y Gil-Pelaez con la función característica de Müller coinciden en ~10⁻²⁰ y con scipy (S1) en doble precisión: G(3) = 0,779296673358868, G(8) = 0,910953085258825, G(20) = 0,965528085874370. Los tres caen dentro de los encierros del autor (PRUEBA l. 137).
- La función característica que uso en Gil-Pelaez es la de Müller para α = 1 (exp(−|u|(1 + 2iβ/π sgn u log|u|))). Que coincida con la fórmula de Nolan confirma la parametrización.
- V creciente: verifiqué la identidad (log V)′ = [(φ − sin φ cos φ)² + sin⁴φ]/(φ sin²φ) y en grilla [V].
- Encierro de Riemann: integrando monótono con valores en (0,1], así que izquierda y derecha encierran con ancho ≤ 1/n. Correcto.
- Cuerda en (3, 8, 20): 0,0737699 > 0, dentro de [0,0706; 0,0769] (parte C). Además, como control, S(1; 0,05) ≰_skew S(1,1) en esos puntos [N].

Conclusión sobre (ii): Cauchy = S(1,0) ≰_skew S(1,1), así que S(1,β) no es creciente en ≤_skew en β ∈ [0,1]. Correcto. **No es nuevo** (Paiva 3.6(b)).

## 7. PRUEBA_2

**Lema 5 (l. 15–19) [V].** Kanter da Z =_d (A(U)/E)^{1/k}, k = α/(1−α), con U uniforme en (0,π) y E exponencial independientes (lo comprobé por momentos de Mellin, §2). Entonces k log Z = log A(U) − log E. La densidad de −log E es la de Gumbel, e^{−z−e^{−z}}, con máximo 1/e en z = 0. Sumar una variable independiente no aumenta el sup de la densidad, y dividir por k lo multiplica por k: f̃ ≤ k/e. Parte G: máx f̃ en grilla 0,076; 0,145; 0,242 contra k/e = 0,092; 0,198; 0,368 para α = 0,2; 0,35; 0,5. Reemplaza correctamente a Bobkov–Chistyakov en el caso 2 (k ≤ 1 para α ≤ 1/2, así que 2k/e < 1).

**Teorema 6 (l. 25–47) [V dado Simon].** Revisé los cuatro casos:
- caso 1: trivial;
- caso 2: ℓ ≤ f̃/F̃ (F̃ log-cóncava), w ≤ 2 en (0, 1/2], f̃ ≤ 1/e;
- caso 3: cot z ≤ 1/z da derecho ≥ −2h ≥ −2α ≥ −1;
- caso 4: f̃ w(p) − 1 ≤ αS̃w(p) − 1 = αψ(S̃) − 1 ≤ αc − 1 (uso w(p) > 0 para p > 1/2).
- Cota de c: x/(1−x) ≤ x + 2x² ⇔ x²(1 − 2x) ≥ 0, y z cot z ≤ 1 − z²/3 por la serie. Máximo de 2 + x − (2π²/3 − 2)x² en 1/(2(2π²/3−2)): 2 + 1/(4(2π²/3 − 2)) = 2,05459. Parte G: c = 2,045324 (numérico), 1/c = 0,48892.
- **Dónde se usa Simon 2011**: en (a), para ℓ no creciente, F̃ log-cóncava (ℓ ≤ f̃/F̃, casos 2 y 4) y h no decreciente (de ahí h ≤ α, casos 3 y 4). Es el único insumo citado. Confirmé la referencia: T. Simon, "Multiplicative strong unimodality for positive stable laws", Proc. AMS 139 (2011) 2587–2595: Z_α es multiplicativamente fuertemente unimodal (log Z con densidad log-cóncava) si y sólo si α ≤ 1/2 [cita].

**h ≤ α (pregunta del coordinador) [V].** Está en PRUEBA l. 109 ((b)) y se usa en PRUEBA_2 l. 29 y PRUEBA_4 l. 30. Vale **en todo punto**, no sólo en el límite:
1. P(Z > s) ~ s^{−α}/Γ(1−α) por Tauberiano (1 − e^{−t^α} ~ t^α), así que S̃(y) = P(log Z > y) ~ e^{−αy}/Γ(1−α) y −log S̃(y)/y → α.
2. f̃ log-cóncava implica S̃ log-cóncava, o sea h = −(log S̃)′ no decreciente. Entonces h tiene límite L ∈ (0, ∞] y −log S̃(y) = ∫ h ~ L y, de donde L = α.
3. h no decreciente con límite α da h ≤ α en todo ℝ.
Parte J lo muestra numéricamente con α = 0,3; 0,45; 0,5 (h creciente y < α en y_m − 2, y_m, y_m + 2, y_m + 6, y_m + 12).

**Certificados S(1,1/5) y S(1,1/2) (l. 69–71) [V].**
- V(θ;β) monótona: (log V)′ = β/φ + 2 tan θ + φ/(β cos²θ), con φ = π/2 + βθ > 0. Para θ ≥ 0 todos los términos son ≥ 0; para θ < 0, AM-GM da β/φ + φ/(β cos²θ) ≥ 2/|cos θ| > 2|tan θ|. Correcto.
- Mis valores de G (Nolan y Gil-Pelaez coinciden entre sí en ≤ 1,2·10⁻¹¹) caen dentro de los encierros del autor en los seis puntos. Cuerdas: 0,128944 (β = 1/2, dentro de [0,1268; 0,1311]) y 0,0228190 (β = 1/5, dentro de [0,02252; 0,02312]) (parte H).

**β* = 0 en PRUEBA_2**: rotulado [C] en l. 60 y 67. Correcto; luego lo prueba PRUEBA_3.

## 8. PRUEBA_3, Teorema 7 [V]

- **(H1), l. 23–24.** El exponente de (1−β)C + βY es −(1−β)|t| − β|t|(1 + i(2/π) sgn t log(β|t|)). Al desarrollar log(β|t|) = log β + log|t| sale −|t|(1 + iβ(2/π) sgn t log|t|) − i(2/π)β log β · t. Es la cf de X − s con s = (2/π)β log β, así que X =_d (1−β)C + βY + s. Lo verifiqué con sympy para sgn t = ±1 y numéricamente en la cdf con β = 1/2 (convolución contra Gil-Pelaez, parte I). La parametrización es la de Müller (Nolan 1, α = 1).
- **(H2), l. 26–29.** Samorodnitsky–Taqqu Prop. 1.2.12: para α = 1, β = 1, E e^{−γX} = exp(σ(2/π)γ log γ) [cita; además lo verifiqué por continuación analítica: en u = iγ el exponente −u − i(2/π)u log u da (2/π)γ log γ, y numéricamente con γ = 1/2 y 2 en la parte I]. Chernoff: P(Y ≤ −u) ≤ e^{−u} E e^{−Y} = e^{−u}. Correcto.
- **(H3), l. 30–33.** S–T Prop. 1.2.15: P(X > λ) ~ C_α (1+β)/2 σ^α λ^{−α} y P(X < −λ) ~ C_α (1−β)/2 σ^α λ^{−α}, con C_1 = 2/π. Da P(Y > t) t → 2/π y T(y) y → (1−β)/π. Correcto [cita].
- **Paso 1, l. 37–43.** Para K cóncava, la pendiente de la cuerda desde x₀ crece al bajar x; su límite es lim K(x)/x = 1/(1−β) (por K(−y) ~ −1/(πT(y)) ~ −y/(1−β)). Luego s(x) ≤ 1/(1−β), equivalente a D(x) ≥ D(x₀). Correcto.
- **Paso 2, l. 45–66.** T(y) = E F_C(−(y′+βY)/(1−β)) es correcto. arctan(1/v) ≤ 1/v da g(w) ≤ (1−β)/(πw). Las dos cotas de Y/(y′+βY) son correctas (en Y < 0 dentro de Aᶜ el denominador es ≥ y′/2 > 0). m(t) = ∫₀ᵗ (P(Y > u) − P(Y > t)) du ≥ (2/π − ε) log t − C. Signo: Δ ≥ c_ε log y/y² − C/y² con c_ε = β(1−β)(2/π − ε)/(π(1+β)) > 0. Correcto.
- **Paso 3, l. 68–77.** φ(u) = 1/u − cot u tiene coeficientes positivos y φ(1) = 0,358, así que cot u ≥ 1/u − u en (0,1]. 1/(1−z) ≥ 1 + z vale para todo z < 1. D(−y) ≤ −πΔy²/(1−β)² + πT → −∞, contra el Paso 1. Correcto.
- Comentario numérico (l. 84), β = 1/2, con T calculada por la convolución (H1) a partir de mi G de S(1,1): (lead − T)·y²/log y = 0,0403; 0,0456; 0,0475; 0,0483 en y = 10, 10², 10³, 10⁴ (sube hacia el 0,0507 que predice el autor), y D(−y) = −1,22; −2,67; −4,13; −5,59, con pendiente en log y de −0,628; −0,634; −0,637 contra −2β/(π(1−β)) = −0,6366. Es [N] y no entra en la prueba, como dice el autor; pero confirma que la no concavidad está en la cola izquierda, como dice el argumento.

**Relación con Paiva.** Paiva 3.6(b) usa la cola **derecha**; el Teorema 7 usa la **izquierda** y una descomposición exacta, sin expansiones de segundo orden citadas. Es una prueba alternativa limpia, pero el resultado no es nuevo.

## 9. PRUEBA_4, Teorema 8 [V dado Simon]

- **Lema 9 (l. 36–40) [V].** g = M·1{|y − c| ≤ r} con r = 1/(2M) es una densidad (masa 2rM = 1). En la banda f − g ≤ 0 y (y−c)² − r² ≤ 0; fuera, ambos ≥ 0. Entonces ∫(f − g)((y−c)² − r²) ≥ 0 y, como ∫(f − g) = 0, ∫(y−c)² f ≥ ∫(y−c)² g = 2Mr³/3 = 1/(12M²). Es el argumento de "bañera" estándar y está bien. Parte J lo comprueba en uniforme (igualdad), exponencial, normal, triangular y Gumbel.
- **Varianza (c) [V].** log E Z^u = log Γ(1 − u/α) − log Γ(1 − u); la segunda derivada en u = 0 es ψ′(1)(α⁻² − 1) = (π²/6)(α⁻² − 1). Parte E: coincide numéricamente con α = 0,3 (16,632).
- **Paso 1 (l. 42–45) [V].** M = sup f̃ = f̃(y_m) (unimodal por log-concavidad); M ≥ 1/(√12 σ); M = h(y_m) S̃(y_m) ≤ α S̃(y_m) con h ≤ α **en todo punto** (§7). Entonces S̃(y_m) ≥ 1/(α√12 σ) y 12α²σ² = 2π²(1 − α²), así que S̃(y_m) ≥ 1/(π√(2(1−α²))) ≥ 1/(π√2) = 0,225079. Correcto. Parte J (numérico, Kanter): S̃(y_m) = 0,654; 0,675; 0,683 para α = 0,3; 0,45; 0,5, contra cotas 0,236; 0,252; 0,260. La cota es floja pero correcta.
- **Paso 2 (l. 47–56) [V].** ℓ > 0 ⇒ y < y_m (ℓ no creciente y ℓ(y_m) = 0, f̃ suave), así que S̃(y) > S̃(y_m). Caso 4: S̃ ∈ [0,22507; 1/2) y f̃ w(F̃) − 1 ≤ αψ(S̃) − 1 con ψ(x) = S̃ w(1 − x) = x/(1−x) + 2πx cot(πx). La cota ψ(x) ≤ 2 + x − (2π²/3 − 2)x² ≤ 2 para x ≥ 1/(2π²/3 − 2) es correcta.
- **Margen, con intervalos propios (parte J).** 1/(π√2) = 0,225079079039… > 1/(2π²/3 − 2) = 0,218353184903…, con margen 6,73·10⁻³, a 40 dígitos con `mpmath.iv`. Independiente de eso, con 20 000 cajas en [0,2184; 1/2] (x/(1−x) creciente, 2πx cot(πx) decreciente; esta última monotonía la comprobé por derivada) obtengo sup ψ ≤ 1,95529 < 2. No hay problema con el margen.
- **Casos 1–3**: los del Teorema 6, válidos para todo α ≤ 1/2 [V].
- (M′) en el enunciado (l. 23): F̃(y_m) ≤ 1 − 1/(π√(2(1−α²))). Es exactamente el Paso 1. Correcto.

**Qué está verificado y qué se cita en el Teorema 8:**
- verificado por mí: Lema 9, varianza por Mellin, h ≤ α en todo punto (a partir de la log-concavidad), Lema 5, la cota de ψ y el margen con intervalos, el argumento de casos, la normalización Z_α vs S(α,1);
- citado, no re-probado: **Simon 2011** (log-concavidad de log Z_α para α ≤ 1/2), que es el único insumo externo. Sin él caen ℓ no creciente, ℓ ≤ f̃/F̃ y h no decreciente. Confirmé que el enunciado de Simon es exactamente ése.

**Veredicto:** Teorema 8 correcto, condicionado sólo a Simon 2011. Lo cubre todo α ∈ (0, 1/2]; con la Proposición 2 y el Teorema 6 como casos particulares, tal como dice PRUEBA_4 l. 69.

## 10. Novedad y antecedentes

- **Paiva**, G. C. de M., Zenodo 10.5281/zenodo.24467497, v2 (23/11/2026), Prop. 3.6. Lo leí.
  - (a) Lévy S_{1/2}(1,1,0) es super Cauchy, con criterio diferencial F ↦ f sin²(πF) y tres regiones. Equivale a la Proposición 2.
  - (b) Para todo α ∈ (0,2) y −1 < β₁ < β₂ ≤ 1, S(α,β₁,0) ≰_skew S(α,β₂,0). Para α = 1: si φ₁₂ = F₂⁻¹∘F₁ fuera convexa con pendiente asintótica L, g = φ₁₂ − Lx sería convexa con g(s)/s → 0, luego no creciente (el argumento es correcto); pero g(x) = (2(β₂−β₁)/π) log x + O(1) → +∞. La expansión de segundo orden de la cola derecha (vía X₁ + X₂ =_d 2X₁ + const y el término log y/y² de la cola de la suma) **se afirma sin prueba detallada**. Es consistente con PRUEBA_3 (coeficiente 4/π² en β = 1) y con la numérica de exp09, así que lo considero plausible y probablemente correcto, pero **no lo verifiqué en detalle**. Para α ≠ 1 cita la expansión de dos términos de Zolotarev; tampoco lo verifiqué.
  - **Paiva no dice nada sobre la Cauchy frente a Z_α con α < 1**: (b) compara siempre estables del mismo α. Así que el Teorema 1, el umbral α* y el Teorema 8 no están en Paiva.
- **Citantes de Müller** (OpenAlex, 18) más los que revisé a mano (arXiv 2502.17803, 2411.14926, 2408.15033, 2403.20171, 2404.18467, 2501.14075, 2511.00764, 2609.25452): ninguno resuelve la pregunta para estables. 2411.14926 tiene una sección sobre super Cauchy, sin estables.
- **Conclusión de novedad.** Nuevo hasta donde busqué: Teorema 1 (contraejemplo con α < 1), α* [N] y Teorema 8. Prioridad de Paiva: Proposición 2, Teorema 4 (salvo el certificado como prueba alternativa), certificados β = 1/5 y 1/2, Teorema 7. La nota de prioridad que el autor agregó al principio de PRUEBA.md es correcta y completa.

## 11. Recomendaciones

1. Sacar o corregir la cita de Bobkov–Chistyakov (PRUEBA l. 110); remitir al Lema 5.
2. En cualquier texto público, presentar el Teorema 8 como "dado Simon (2011)" y explicitar el argumento de h ≤ α en todo punto (los tres pasos de §7), que hoy está en una línea (PRUEBA l. 109).
3. Mantener α* y "super Cauchy ⇔ α ≤ α*" como conjetura numérica; el intervalo (1/2, α*) está abierto.
4. Citar a Paiva en la Proposición 2, el Teorema 4 y el Teorema 7, como ya hace la nota de prioridad.

## Reproducir

```
cd proyectos/30-estables-super-cauchy/experimentos
python revision.py            # todas las partes; o p. ej. "python revision.py B J"
```
Salida completa en `experimentos/revision_salida.txt`.
