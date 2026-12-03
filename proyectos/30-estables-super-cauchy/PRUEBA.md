# Proyecto 30: estables positivas y la clase super Cauchy

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para facilitar la búsqueda, la exploración numérica, la verificación con aritmética de intervalos y la redacción.

> **Nota de prioridad (2026-12-03, agregada después de escribir este archivo; no cambia la matemática en revisión).** Hay un antecedente: G. C. de M. Paiva, zenodo.24467497 v2 (23/11/2026), Prop. 3.6. Cita a Müller, Sec. 4, y usa la parametrización 0, S(α,β,0). Para α = 1 difiere de la parametrización 1 sólo en una traslación, y ≤_skew es invariante por traslaciones.
> - (a) Prueba analíticamente que la Lévy S_{1/2}(1,1,0) es super Cauchy.
> - (b) Prueba que S(α,β₁,0) ≰_skew S(α,β₂,0) para todo α ∈ (0,2) y todo −1 < β₁ < β₂ ≤ 1. La prueba es asintótica y usa la cola derecha. Con α = 1 y β₁ = 0 sale que ninguna S(1,β), β ∈ (0,1], es super Cauchy.
>
> Por eso, **ya no son nuevos**: la Proposición 2 (Lévy), el Teorema 4 (S(1,1)), los certificados de S(1,1/5) y S(1,1/2) de PRUEBA_2 §4 y el Teorema 7 de PRUEBA_3. Quedan como **pruebas alternativas**:
> - el Teorema 4, con un certificado por intervalos en tres puntos;
> - el Teorema 7, con la cola izquierda y una descomposición exacta;
> - la Proposición 2, por el criterio (6) con la forma cerrada.
>
> Hay que citar a Paiva. También es suya la refutación de la conjetura de que S(1,β) crece en ≤_skew con β.
>
> **Sin antecedente encontrado** (a re-chequear antes de cualquier envío):
> - el Teorema 1 (Z_{24/25} y Z_{97/100} no son super Cauchy, dentro de la familia positiva α < 1);
> - el umbral α* ≈ 0,95534 [N];
> - el Teorema 8 de PRUEBA_4 (super Cauchy para todo α ≤ 1/2).
>
> El punto (b) de Paiva compara estables del **mismo** α, así que no dice nada sobre la Cauchy (α = 1) frente a Z_α con α < 1. Lo leí en el PDF de la v2. Ver `proyectos/relevamientos/prior_art_zenodo.md`.

## 0. Enunciado y verificación de la fuente

Fuente: A. Müller, "Some remarks on the effect of risk sharing and diversification for infinite mean risks", ASTIN Bulletin (2025), doi:10.1017/asb.2025.10054; arXiv:2411.10139v2. Leímos el texto.

- **Def. 2.7.** F ≤_skew G si φ = G⁻¹∘F es convexa.
- **Def. 2.9.** S(F) = {G : F ≤_skew G}. La clase super Cauchy es SC = S(F_C), con F_C(x) = arctan(x)/π + 1/2.
- **Criterio (6).** Con densidades, F ≤_skew G si y sólo si f(F⁻¹(u))/g(G⁻¹(u)) es no decreciente en u ∈ (0,1). Para F = F_C vale f_C(F_C⁻¹(u)) = sin²(πu)/π, así que C ≤_skew G si y sólo si r(s) = sin²(πG(s))/(π g(s)) es no decreciente en el soporte de G.
- **Teorema 2.5.** Las estables de D⁻ son S(α,1) con α < 1, y S(1,β) con β ≥ 0. Usa la parametrización 1 de Nolan.
- **Sección 4, textual.** "It also seems to be an open problem whether all stable distributions in D⁻ are super Cauchy distributions. For stable distributions with parameter α < 1 and β = 1 some numerical experiments seem to support this conjecture but we have no idea how to prove it […]". La misma sección conjetura que, con α = 1, S(1,β) crece en ≤_skew con β.

**Parametrización.** Usamos Z = Z_α con E e^{−tZ} = e^{−t^α}. Para α < 1, S(α,1) de Nolan (parametrización 1) es aZ + b con a > 0. ≤_skew es invariante por afines crecientes de cualquiera de las dos leyes, así que la normalización no importa.

**Forma equivalente.** C ≤_skew Z ⇔ φ = G⁻¹∘F_C es convexa ⇔ su inversa K = F_C⁻¹∘G = −cot(πG) es cóncava en (0,∞). K′ = πg/sin²(πG), así que r = 1/K′ y vuelve el criterio (6).

**Controles del criterio [D/N].**
- Con la Fréchet(1), que Müller prueba super Cauchy (Teorema 2.10), r es no decreciente en una grilla de 301 puntos [N].
- Con la normal, r → 0 en las colas, así que no es super Cauchy, como era de esperar.
- Con α = 1/2 vale la Proposición 2 de abajo.

## 1. Resultado negativo: la conjetura de Müller es falsa [D, asistido por computadora]

**Teorema 1.** Para α = 24/25 la estable positiva Z_α no es super Cauchy: φ = G⁻¹∘F_C no es convexa. Lo mismo vale para α = 97/100.

*Certificado.* Basta ver que K = −cot(πG) no es cóncava en tres puntos s₁ < s₂ < s₃:

K(s₂) < [(s₃ − s₂)K(s₁) + (s₂ − s₁)K(s₃)]/(s₃ − s₁).

- **Serie de G.** G se acota con la serie convergente de la estable positiva (Feller II, §XVII.6; Zolotarev, Teorema 2.4.2): 1 − G(s) = (1/π) Σ_{n≥1} (−1)^{n+1} Γ(nα)/n! · sin(nπα) · s^{−nα}.
- **Truncación.** Se trunca en N = 400 términos, evaluados con aritmética de intervalos (`mpmath.iv`, 40 dígitos).
- **Cola.** Para nα ≥ 1,4617 vale Γ(nα) ≤ Γ(n), así que |término_n| ≤ x^n/(πn) con x = s^{−α} < 1, y la cola es ≤ x^{N+1}/(π(N+1)(1−x)).
- **Control cruzado [N].** La serie coincide con la integral de Zolotarev–Kanter en 10 o más dígitos en los puntos usados (`margen`/`exp02`).

| α | (s₁, s₂, s₃) | G(s₁), G(s₂), G(s₃) | interpolación − K(s₂) |
|---|---|---|---|
| 24/25 | (5/4, 7/5, 31/20) | 0,879818…, 0,913822…, 0,933076… | [8,16182·10⁻⁴] (ancho < 10⁻³⁰) |
| 97/100 | (6/5, 3/2, 2) | 0,888030…, 0,944340…, 0,970012… | [1,11193·10⁻²] |

Control negativo: con α = 1/2 y los puntos (2, 3, 4), la diferencia es −0,0322, que es lo que corresponde a una K cóncava.

Salida en `experimentos/exp01_certificado.py` y `exp01_salida.txt`. ∎

**Corolario.** "Toda estable de D⁻ es super Cauchy" es falso. Para Z_{24/25} la diversificación igual empeora (Z ∈ D⁻, Teorema 2.5), pero no por la vía super Cauchy. Por lo tanto la clase SC no contiene a todas las estables de D⁻.

## 2. Umbral numérico [N]

Sea Q(s) = s(2πg cot(πG) − g′/g). Como (log r)′ = 2πg cot(πG) − g′/g, vale Q = s·(log r)′, así que r es no decreciente ⇔ Q ≥ 0.

- **Barrido global** (`exp02_salida_global.txt`, s ∈ [10⁻³, 10⁶]). El mínimo de Q da:

  | α | 0,1 | 0,3 | 0,5 | 0,7 | 0,9 | 0,95 |
  |---|---|---|---|---|---|---|
  | mín Q | 0,93 | 0,70 | 0,50 | 0,30 | 0,098 | 0,0167 |

  Con α ≤ 0,7 el mínimo está en el borde s = 10⁶ y se acerca al límite de cola 1 − α. Con α = 0,1 la grilla sólo llega a G = 0,79.
- **Umbral** (`exp03`, sección áurea en s ∈ [1,2; 1,7] y bisección en α). Q cambia de signo en α* ∈ [0,9553441; 0,9553442], con minimizador s ≈ 1,425 (G ≈ 0,908). Coincide con el radar (entre 0,954 y 0,956).
- **Conjetura [C].** Z_α es super Cauchy si y sólo si α ≤ α* ≈ 0,95534.

## 3. Resultados positivos

### Proposición 2 (Lévy, α = 1/2) [D]
La Lévy es super Cauchy.

*Prueba.* Tomamos la versión Z = 1/N², con N normal estándar (cambia la escala, no importa). Con x = s^{−1/2}:
- G(s) = 2Φ̄(x) y g(s) = x³φ(x).
- r es no decreciente en s ⇔ R(x) = sin²(2πΦ̄(x))/(x³φ(x)) es no creciente en x > 0.
- (log R)′(x) = −4πφ(x) cot(2πΦ̄(x)) − 3/x + x. Hay que ver que **x − 3/x ≤ 4πφ(x) cot(2πΦ̄(x))** para todo x > 0.

Sea x_q la raíz de Φ̄(x_q) = 1/4 (x_q ≈ 0,674).

- **x ≥ √3.** Usamos cot y ≥ 1/y − y/2 en (0, π/2]. Vale porque 1/y − cot y = Σ_{n≥1} 2y/(n²π² − y²) ≤ (2y/π²) Σ 1/(n² − 1/4) = 4y/π² ≤ y/2. Con y = 2πΦ̄ ∈ (0, π/2] y la cota de Mills Φ̄ ≤ φ/x:
  4πφ cot(2πΦ̄) ≥ 2φ/Φ̄ − 4π²φΦ̄ ≥ 2x − 4π²φ²/x = 2x − 2πe^{−x²}/x.
  Esto es ≥ x − 3/x porque x² + 3 ≥ 6 > 2πe^{−3} ≥ 2πe^{−x²}.
- **x_q ≤ x ≤ √3.** El lado izquierdo es ≤ 0 y el derecho ≥ 0, porque 2πΦ̄ ≤ π/2.
- **0 < x < x_q.** Sea D(x) = Φ(x) − 1/2 = ∫₀^x φ ≥ xφ(x). Entonces cot(2πΦ̄) = −cot(2πD), con 2πD ∈ (0, π/2). Hay que ver 4πφ cot(2πD) ≤ 3/x − x. Con cot z ≤ 1/z: 4πφ cot(2πD) ≤ 2φ/D ≤ 2/x ≤ 3/x − x, porque x² ≤ 1. ∎

### Proposición 3 (reducción para α ≤ 1/2) [D salvo una hipótesis (M) verificada numéricamente]
Sea α ≤ 1/2, Y = log Z_α con densidad f̃, cdf F̃, ℓ = (log f̃)′ y moda y_m. Si **(M)** F̃(y_m) ≤ 1/2, entonces Z_α es super Cauchy. (Alcanza con F̃(y_m) ≤ 0,5136.)

*Prueba.*

**Cambio de variable.** Con y = log s, K(s) es cóncava ⇔ K̃″ ≤ K̃′, donde K̃ = Ψ∘F̃ y Ψ(p) = −cot(πp). Como −Ψ″/Ψ′ = 2π cot(πp), la condición es

**ℓ(y) − 1 ≤ 2π f̃(y) cot(πF̃(y))**   (∗)

**Hechos que se usan.**
- (a) f̃ es log-cóncava (Simon, PAMS 139 (2011) 2587–2595: Z_α es multiplicativamente fuertemente unimodal ⇔ α ≤ 1/2). Entonces ℓ es no creciente, F̃ es log-cóncava (ℓ ≤ f̃/F̃), y el hazard h = f̃/(1 − F̃) es no decreciente.
- (b) 1 − F̃(y) ~ e^{−αy}/Γ(1−α), así que h → α. Con h no decreciente, h ≤ α ≤ 1/2.
- (c) Var Y = (π²/6)(α⁻² − 1) ≥ π²/2, por la transformada de Mellin E Z^u = Γ(1 − u/α)/Γ(1 − u). ~~Para una densidad log-cóncava, sup f̃ ≤ 1/σ (Bobkov–Chistyakov). Entonces f̃ ≤ √2/π ≈ 0,450.~~ **[Corrección 2026-12-03, tras la revisión (revision.md §5):** esa cota no se pudo confirmar; la publicada (Bobkov–Madiman) da sólo sup f̃ < √2/σ, que no alcanza. Se reemplaza por el **Lema 5 de PRUEBA_2**: f̃ ≤ k/e ≤ 1/e con k = α/(1−α), que basta en el caso 2 (f̃·w ≤ 2/e < 1). La matemática del resto no cambia.**]**
- w(p) := 1/p − 2π cot(πp) es creciente en (0,1), con w(1/2) = 2, porque w′ ≥ −1/p² + 2/p² > 0.

**Casos.**
1. F̃ ≤ 1/2 y ℓ ≤ 1: el lado izquierdo de (∗) es ≤ 0 ≤ el derecho.
2. F̃ ≤ 1/2 y ℓ > 1: con ℓ ≤ f̃/F̃, alcanza f̃·w(F̃) ≤ 1, y vale porque w ≤ 2 y ~~f̃ ≤ 0,45~~. **[Corrección 2026-12-03, tras la auditoría (auditoria_nota.md, A5):** la cota 0,45 venía de la cita no confirmada de (c); se usa el **Lema 5 de PRUEBA_2**: f̃ ≤ k/e ≤ 1/e, así que f̃·w ≤ 2/e < 1.**]**
3. F̃ > 1/2 y ℓ ≤ 0: el lado izquierdo es ≤ −1. Como cot z ≤ 1/z, el derecho es ≥ −2f̃/(1 − F̃) = −2h ≥ −2α ≥ −1.
4. F̃ > 1/2 y ℓ > 0, es decir y < y_m: por (M), F̃ < F̃(y_m) ≤ 1/2, así que este caso no ocurre. Con la versión 0,5136 se usa f̃·w(F̃) ≤ 1 como en el caso 2. ∎

**(M) numérica [N]** (`exp05b`, scipy en doble precisión; `exp05` con mpmath para α = 0,05 y 0,1 coincide en 6 dígitos):
- F̃(y_m) = G(argmax s g(s)) decrece de 0,367 (α = 0,05) a 0,317 (α = 1/2) en la grilla α ∈ {0,05; 0,10; …; 0,50}. Siempre queda ≤ 1/2, con margen ≥ 0,13.
- f̃max ≤ 0,242 < 1/σ en todos los casos.
- Con α = 1/2 hay forma cerrada: s·g(s) = xφ(x) con x = s^{−1/2} (versión 1/N²), así que la moda de log Z está en x = 1 y F̃(y_m) = 2Φ̄(1) = 0,3173, que coincide.
- En el límite α → 0, αY → −log E (Gumbel) y F̃(y_m) → 1/e ≈ 0,368.

**Estado de la Proposición 3.** La reducción está probada. Falta una prueba de (M) para α ∈ (0, 1/2) en general. Con α = 1/2 la Proposición 2 ya da el resultado.

## 4. α = 1, β = 1: también falla la otra conjetura de Müller [D, asistido por computadora]

**Teorema 4.** S(1,1) (Nolan, parametrización 1) no es super Cauchy. Como S(1,0) es la Cauchy, eso dice que Cauchy = S(1,0) ≰_skew S(1,1). Por lo tanto **es falsa** la conjetura de la Sección 4 de que S(1,β) crece en ≤_skew con β, y también es falso, por otro camino, que toda estable de D⁻ sea super Cauchy.

*Certificado* (`experimentos/exp06_certificado_landau.py`).

1. **Fórmula integral** (Nolan 2020, Teorema 3.3 con β = 1): G(x) = (1/π)∫_{−π/2}^{π/2} exp(−e^{−πx/2}V(θ)) dθ, con V(θ) = (2/π)(π/2+θ)/cos θ · exp((π/2+θ) tan θ). Coincide con `scipy.stats.levy_stable` (S1) en 15 dígitos en x ∈ {−1, 0, 2, 8}, y g coincide con dG/dx [N, `exp04`].
2. **V es creciente.** Con φ = π/2+θ: (log V)′ = [(φ − sin φ cos φ)² + sin⁴φ]/(φ sin²φ) > 0.
3. **Cotas de Riemann.** El integrando es decreciente en θ y toma valores en (0,1]. Las sumas de Riemann izquierda y derecha en una grilla uniforme de n = 20000 puntos encierran G: el ancho es ≤ 1/n.
4. **Evaluación.** Las sumas se calculan con `mpmath.iv` en x = 3, 8, 20:
   - G(3) ∈ [0,779272; 0,779322], G(8) ∈ [0,910928; 0,910978], G(20) ∈ [0,965503; 0,965553];
   - [(20−8)K(3) + (8−3)K(20)]/17 − K(8) ∈ [0,0706; 0,0769] > 0.
5. Entonces K = −cot(πG) no es cóncava. ∎

**Numérica [N]** (`exp04`). r = sin²(πG)/(πg) crece hasta x ≈ 3,6 (G ≈ 0,81), con máximo r ≈ 2,224, y después baja: r(12) ≈ 2,109. La caída es de alrededor de 5 %, no un efecto de redondeo.

## 5. Qué queda abierto
- Probar α* (o al menos un intervalo α ∈ (1/2, α₀] con α₀ > 1/2).
- Probar (M) para todo α ≤ 1/2.
- El caso α = 1, con β ∈ (0,1].
