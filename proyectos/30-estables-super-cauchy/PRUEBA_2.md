# Proyecto 30, segunda tanda: el rango positivo sin (M), el rango (1/2, α*) y S(1,β)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para facilitar la exploración, la verificación con intervalos y la redacción.

La notación es la de `PRUEBA.md`: Z = Z_α con E e^{−tZ} = e^{−t^α}, k = α/(1−α), Y = log Z con densidad f̃, cdf F̃, ℓ = (log f̃)′ y hazard h = f̃/(1 − F̃). La condición de super Cauchy en la variable y = log s es

(∗)  ℓ(y) − 1 ≤ 2π f̃(y) cot(πF̃(y)) para todo y.

Sea w(p) = 1/p − 2π cot(πp), que es creciente en (0,1).

## 1. La cita de Bobkov–Chistyakov y la hipótesis (M)

**La cita.** En PRUEBA.md, Proposición 3, paso (c), se citó "sup f ≤ 1/σ para densidades log-cóncavas (Bobkov–Chistyakov)". **No la pude verificar**: las búsquedas en arXiv no encontraron el texto. La Proposición 3 sólo usa esa cota para tener f̃ ≤ 1/2 en el caso 2, y abajo (Lema 5) se reemplaza por una cota directa. **Con eso la cita ya no hace falta.** Corresponde cambiar el paso (c) de PRUEBA.md por el Lema 5 cuando vuelva la revisión. Por la regla del coordinador no edito PRUEBA.md mientras está en revisión.

**Lema 5 [D].** Para α ≤ 1/2, f̃ ≤ k/e ≤ 1/e.

*Prueba.* Por la representación de Kanter (Ann. Probab. 3 (1975) 697–707), Z = (A(U)/E)^{1/k}, con U uniforme en (0,π) y E exponencial, independientes, y A(u) = (sin αu/sin u)^{1/(1−α)}·sin((1−α)u)/sin αu. Es la misma A que en la integral de Zolotarev–Kanter de `exp02`.

Entonces kY = log A(U) + Γ, con Γ = −log E, cuya densidad γ(z) = exp(−z − e^{−z}) tiene máximo 1/e. La densidad de una suma independiente está acotada por el supremo de la densidad de un sumando, así que la densidad de kY es ≤ 1/e, y f̃(y) = k·dens_{kY}(ky) ≤ k/e. Para α ≤ 1/2, k ≤ 1. ∎

**(M) ya no hace falta para α ≤ 0,4867** (Teorema 6). Sigue haciendo falta, o hace falta otra idea, en (0,4889; 1/2).

Intenté probar (M) directamente. Con X = t_m A(U), donde t_m = e^{−k y_m}, el modo cumple E[(X − X²)e^{−X}] = 0, y entonces F̃(y_m) = E e^{−X} = E[(1 − λX + λX²)e^{−X}] para todo λ. Con λ = 0,8 alcanzaría X ≥ 0,47 a.s., es decir t_m·A(0) ≥ 0,47. Con α = 1/2 vale t_m A(0) = 2·(1/4) = 0,5, con muy poco margen. No lo cerré para α general.

## 2. Teorema 6: Z_α es super Cauchy para todo α ≤ 0,4867 (y para α = 1/2) [D, sin revisión]

**Enunciado.** Si α ≤ 1/c, con c := sup_{x∈(0,1/2)} [x/(1−x) + 2πx cot(πx)], entonces Z_α es super Cauchy. Valen c ≤ 2,0546 (cota analítica) y c = 2,04532… (numérico). Por lo tanto vale para α ≤ 0,4867; el método da hasta 0,48892. Junto con la Proposición 2 (Lévy), queda probado para α ∈ (0; 0,4867] ∪ {1/2}.

*Prueba.* Usamos (a) de PRUEBA.md: f̃ es log-cóncava para α ≤ 1/2 (Simon 2011). De ahí salen ℓ no creciente, ℓ ≤ f̃/F̃ (F̃ log-cóncava) y h no decreciente. Por (b), h → α, así que h ≤ α. Repasamos (∗) por casos:

1. **F̃ ≤ 1/2 y ℓ ≤ 1.** El lado izquierdo es ≤ 0 ≤ el derecho.
2. **F̃ ≤ 1/2 y ℓ > 1.** Por ℓ ≤ f̃/F̃, alcanza f̃·w(F̃) ≤ 1. Vale porque w ≤ w(1/2) = 2 y f̃ ≤ 1/e (Lema 5): f̃·w(F̃) ≤ 2/e < 1.
3. **F̃ > 1/2 y ℓ ≤ 0.** El lado izquierdo es ≤ −1. Con p = F̃ y S̃ = 1 − p, y usando cot z ≤ 1/z, el derecho es −2πf̃ cot(πS̃) ≥ −2f̃/S̃ = −2h ≥ −2α ≥ −1.
4. **F̃ > 1/2 y ℓ > 0.** Por ℓ ≤ f̃/p y f̃ = hS̃ ≤ αS̃, el lado izquierdo de (∗) menos el derecho es ≤ f̃/p − 1 + 2πf̃ cot(πS̃) = f̃·w(p) − 1 ≤ α·S̃·w(p) − 1 = α[S̃/(1−S̃) + 2πS̃ cot(πS̃)] − 1 ≤ αc − 1 ≤ 0.

**Cota de c.** Para x ∈ (0, 1/2]:
- πx cot(πx) ≤ 1 − (πx)²/3, porque la serie de z cot z tiene todos sus términos no constantes negativos;
- x/(1−x) = x + x²/(1−x) ≤ x + 2x².

Entonces x/(1−x) + 2πx cot(πx) ≤ 2 + x − (2π²/3 − 2)x² ≤ 2 + 1/(4(2π²/3 − 2)) = 2,0546. ∎

**Observaciones.**
- Los casos 3 y 4 cubren todo F̃ > 1/2 sin usar (M): la cota del hazard reemplaza a la hipótesis sobre la moda.
- El único lugar donde α ≤ 1/2 es esencial es la log-concavidad de f̃ (Simon: MSU ⇔ α ≤ 1/2).
- Con α = 1/2 la cota del caso 4 da αc ≈ 1,0227 > 1: se pasa en 2,3 %, cerca de p ≈ 0,91. Para α = 1/2 alcanza la prueba directa de PRUEBA.md, Prop. 2.

**Queda abierto:** α ∈ (0,4889; 1/2) en forma rigurosa. La numérica no muestra problemas (`exp02`, mín Q = 0,5 con α = 0,5).

## 3. El rango (1/2, α*): ¿un α₀ > 1/2 explícito? [no logrado]

- Para α > 1/2, log Z no tiene densidad log-cóncava (Simon 2011, "sólo si"). Se pierden ℓ no creciente, h ≤ α y ℓ ≤ f̃/F̃, que son las tres herramientas del Teorema 6.
- Tampoco hay una relación ≤_skew entre Z_α y Z_β para α ≠ β que se pueda componer. La subordinación da Z_{αβ} = Z_α^{1/β} Z_β, que es un producto independiente y no una transformación.
- Lo que sí se puede hacer, y no hice por tiempo, es una prueba asistida por computadora para un α₀ concreto, por ejemplo α₀ = 0,9:
  - acotar Q(s) = s(log r)′ ≥ 0 con intervalos en cajas de s, usando la serie con cola acotada para s ≥ 1, que también da g y g′ con colas acotadas;
  - en s < 1, la integral de Zolotarev–Kanter con cotas de Riemann. A es creciente, así que exp(−tA) es monótona en u;
  - en los extremos, expansiones asintóticas: en la cola derecha Q → 1 − α; en la izquierda Q ~ (tamaño grande) > 0.
  
  Sería un trabajo de un día. Margen numérico: mín Q ≈ 0,098 con α = 0,9 (`exp02`).

## 4. ¿Qué S(1,β) son super Cauchy? Parece que sólo β = 0 [D para β ∈ {1/5, 1/2, 1}; C para todo β > 0]

> **Nota de prioridad (2026-12-03).** G. C. de M. Paiva, zenodo.24467497 v2 (23/11/2026), Prop. 3.6, punto (b), ya prueba que ninguna S(1,β), β ∈ (0,1], es super Cauchy. Los certificados de esta sección quedan como verificación independiente, no como resultado nuevo. Ver la nota de PRUEBA.md.

**Numérica [N]** (`exp07b`, scipy `levy_stable` S1, comparada con la fórmula de Nolan donde ésta converge). r = sin²(πG)/(πg) **no** es monótona para ningún β ∈ {0,02; 0,05; 0,1; 0,2; 0,3; 0,5; 0,7; 0,9}. Baja entre x = −12 y x ≈ −1,5, en la cola izquierda: la caída relativa va de 0,34 % (β = 0,02) a 55 % (β = 0,9). Con β = 1 la caída está en la cola derecha (PRUEBA, Teorema 4).

**Explicación [heurística, sin prueba].** Para −1 < β < 1, las dos colas son de tipo Pareto(1): G(x) ~ (1−β)/(π|x|) cuando x → −∞ y 1 − G ~ (1+β)/(πx) cuando x → +∞. Entonces K′ → 1/(1−β) en −∞ y K′ → 1/(1+β) en +∞. Si K es cóncava, K′ ≤ 1/(1−β) en todas partes, así que K(x) − x/(1−β) es no creciente.
- Con la descomposición X = ((1+β)/2)Y₁ − ((1−β)/2)Y₂ + const, Y_i iid S(1,1), la cola izquierda recibe una corrección de orden −(log|x|)/x² en G, que viene de la media infinita de Y₁.
- Eso da K(x) − x/(1−β) ≈ −C log|x| → −∞ cuando x → −∞, con C > 0 si β > 0.
- Esto contradice que la función sea no creciente. Si se formaliza con la expansión asintótica de Zolotarev para α = 1, sale que **ninguna S(1,β) con β > 0 es super Cauchy**, es decir β* = 0 [C].

**Certificados rigurosos** (`exp08_certificado_beta.py`, la misma técnica que `exp06`). Primero: V(θ;β) es creciente para todo β ∈ (0,1]. Con φ = π/2 + βθ vale (log V)′ = β/φ + 2 tan θ + φ/(β cos²θ). Si θ < 0, por AM-GM, β/φ + φ/(β cos²θ) ≥ 2/|cos θ| > 2|tan θ|.
- **β = 1/2:** puntos x = −4, −5/2, −1, n = 50 000. Encierros: G ∈ [0,036677; 0,036697], [0,059115; 0,059135], [0,165434; 0,165454]. Interpolación − K(−5/2) ∈ [0,1268; 0,1311] > 0. **S(1,1/2) no es super Cauchy [D].**
- **β = 1/5:** puntos x = −5, −3, −1, n = 200 000. Encierros: G ∈ [0,0489997; 0,0490047], [0,0805428; 0,0805478], [0,2154727; 0,2154777]. Interpolación − K(−3) ∈ [0,02252; 0,02312] > 0. **S(1,1/5) no es super Cauchy [D].** (`exp08_salida_b15.txt`)
- **β = 1:** PRUEBA, Teorema 4.

Consecuencia: la conjetura de monotonía en β de Müller falla ya entre β = 0 y cualquier β certificado.
