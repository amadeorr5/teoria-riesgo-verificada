# R20: peor y mejor caso de RVaR bajo DFR con media dada

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y buscar literatura.
Fecha: 2026-12-03. Marcas: **[D]** demostrado en papel, **[N]** chequeo numérico, **[C]** conjetura o abierto.

## 0. Fuente y enunciado

Su, Hu & Zou, *Extreme-case Range Value-at-Risk under Increasing Failure Rate*, arXiv:2506.23073 v1 (29/06/2025). Leí la fuente TeX. En la §6 (Conclusions), primera pregunta: "How to find the extreme-case RVaR under the mean/variance ambiguity sets of distributions with DFR property or other ageing notions?"

Marco de la fuente (§2):
- 𝓜 son las leyes en ℝ₊.
- VaR_u(F) = F^{-1}(u) (cuantil izquierdo) y RVaR_{α,β}(F) = (β−α)^{-1}∫_α^β VaR_u(F) du.
- F es DFR si tiene densidad y su tasa de falla λ_F = f/F̄ es decreciente (Def. 2.1).
- Para IFR con media 1 resuelven el caso de la media (Thms 3.4 y 3.7, que reducen a la familia 𝓕* de exponenciales truncadas) y el de media y varianza (§4).

Acá: 𝓖 := {F ∈ 𝓜 : F es DFR, μ(F) = 1}. La media 1 no pierde generalidad, porque RVaR es positivamente homogéneo.

## 1. Representación por la exponencial [D]

Sea F ∈ 𝓖, y sea Λ := −ln F̄.
- DFR con densidad implica que Λ es cóncava, continua, con Λ(0) = 0 y estrictamente creciente hasta ∞. Si λ_F se anulara en un punto, se anularía desde ahí en adelante y F̄ no tendería a 0.
- Sea g := Λ^{-1} : [0,∞) → [0,∞). Es convexa, estrictamente creciente y g(0) = 0. Además X =_d g(Y) con Y ~ Exp(1), porque Λ(X) ~ Exp(1) si F es continua.
- Por lo tanto VaR_u(F) = g(y_u), con y_u := −ln(1−u), y
  RVaR_{α,β}(F) = (β−α)^{-1} ∫_{y_α}^{y_β} g(y) e^{−y} dy,  μ(F) = E g(Y) = ∫_0^∞ g(y) e^{−y} dy.

Recíprocamente, sea 𝒦 := {g : [0,∞) → [0,∞) convexa, no decreciente, g(0) = 0, E g(Y) = 1}. Para g ∈ 𝒦, la ley de g(Y) está en la clausura de 𝓖: es DFR en sentido amplio, con un átomo en 0 si g se anula en un intervalo [0,c].
- g_ε := (1−ε)g + ε·id es estrictamente creciente y convexa, con g_ε(0) = 0, g_ε'(0+) ≥ ε y media 1.
- Λ_ε := g_ε^{-1} es cóncava, con Λ_ε'(0+) ≤ 1/ε, así que F̄_ε = e^{−Λ_ε} tiene densidad y tasa Λ_ε' decreciente. Es decir, ley(g_ε(Y)) ∈ 𝓖.
- Como RVaR es lineal en g, RVaR(g_ε) = (1−ε)RVaR(g) + ε·RVaR(Exp(1)) → RVaR(g).

En consecuencia, sup_𝓖 RVaR = sup_𝒦 RVaR, y lo mismo para el inf.

**Cono.** Toda g convexa no decreciente con g(0) = 0 se escribe g(y) = ∫_{[0,∞)} (y−c)_+ ν(dc), con ν ≥ 0: ν({0}) = g'(0+) y ν = dg' en (0,∞). Llamamos g_c(y) := (y−c)_+. Entonces E g_c(Y) = e^{−c}, y por Fubini (todo es no negativo):
- E g(Y) = ∫ e^{−c} ν(dc) = 1,
- RVaR(g) = ∫ R(c) ν(dc), con R(c) := (β−α)^{-1}∫_{y_α}^{y_β} (y−c)_+ e^{−y} dy.

## 2. Teorema 1 (sólo media) [D]

Sean 0 ≤ α < β ≤ 1 y κ := RVaR_{α,β}(Exp(1)) = [(1−α)(1+y_α) − (1−β)(1+y_β)]/(β−α), con la convención (1−β)y_β = 0 si β = 1. Entonces:

**(a)** sup_{F ∈ 𝓖} RVaR_{α,β}(F) = κ si κ ≤ 1, y = e^{κ−1} si κ ≥ 1.
- Si κ ≤ 1 lo alcanza Exp(1), que está en 𝓖.
- Si κ > 1 no se alcanza en 𝓖. Se alcanza en la clausura con la mezcla (1−p)δ_0 + p·Exp(media 1/p), p = e^{1−κ}, y se aproxima por leyes DFR con densidad.

**(b)** inf_{F ∈ 𝓖} RVaR_{α,β}(F) = 0 si β < 1, y = κ = 1 + y_α = TVaR_α(Exp(1)) si β = 1.

*Prueba.*
1. Por la §1, RVaR(g) = ∫ r(c) e^{−c} ν(dc), donde r(c) := e^{c} R(c) y e^{−c}ν(dc) es una probabilidad. Por lo tanto sup_𝒦 RVaR = sup_{c≥0} r(c) e inf_𝒦 RVaR = inf_{c≥0} r(c). Los dos se aproximan con un único g = e^{c}g_c, porque ν puede ser un átomo.
2. Con la primitiva de (y−c)e^{−y}, que es −(y−c+1)e^{−y}, y e^{−y_u} = 1−u:
   - Para c ≤ y_α: R(c) = [(1−α)(y_α−c+1) − (1−β)(y_β−c+1)]/(β−α) = κ − c, así que r(c) = e^{c}(κ−c) y r'(c) = e^{c}(κ−1−c).
   - Para y_α ≤ c < y_β: r(c) = [1 − (1−β)(y_β−c+1)e^{c}]/(β−α), con r'(c) = −(1−β)e^{c}(y_β−c)/(β−α) ≤ 0.
   - Para c ≥ y_β: r(c) = 0.
3. Así, r es creciente en [0, min(κ−1, y_α)] y decreciente después.
   - Como κ ≤ TVaR_α(Exp(1)) = 1 + y_α, vale κ − 1 ≤ y_α.
   - Si κ ≥ 1, el máximo está en c* = κ−1 y vale e^{κ−1}. Si κ < 1, el máximo está en c* = 0 y vale κ. Esto prueba (a).
   - Para (b) con β < 1: r(c) = 0 para c ≥ y_β, y r ≥ 0.
   - Para (b) con β = 1: en [0, y_α], r(c) = e^{c}(1+y_α−c) es creciente, con mínimo κ en c = 0. En [y_α, ∞), r(c) = 1/(1−α) ≥ 1 + y_α. Por lo tanto el ínfimo es κ.
4. Sobre la alcanzabilidad cuando κ > 1:
   - Por el paso 3, r es estrictamente creciente en [0, c*] y estrictamente decreciente en [c*, y_α]. En [y_α, y_β) es no creciente, con r(y_α) < r(c*), y vale 0 en [y_β, ∞). Por lo tanto r(c) < r(c*) para todo c ≠ c*.
   - Si F ∈ 𝓖, su g es estrictamente creciente, así que ν((0, ε)) > 0 para todo ε > 0 (si λ_F(0) = ∞, ν({0}) = 0 pero g' > 0 cerca de 0). En particular, e^{−c}ν(dc) no es el átomo en c* > 0.
   - Entonces RVaR(F) = ∫ r(c) e^{−c}ν(dc) < r(c*). □

**Controles.**
- β = 1: sup TVaR_α = e^{y_α} = 1/(1−α), la cota trivial de leyes ≥ 0 con media 1. inf TVaR = TVaR(Exp(1)), que coincide con el orden convexo (DFR ⇒ X ≥_cx Exp(1)).
- β ↓ α: κ → y_α, y el sup del VaR queda y_α = −ln(1−α) si y_α ≤ 1, y e^{y_α−1} = 1/(e(1−α)) si y_α ≥ 1. Es la inversa de la cota de Barlow–Marshall sup F̄(t) = e^{−t} (t ≤ 1), 1/(et) (t ≥ 1) para DFR con media 1.

**Comparación con IFR.** Para IFR, g = Λ^{-1} es *cóncava*. El cono queda generado por min(y, c) y por y, es decir exponenciales truncadas: es la familia 𝓕* de los Thms 3.4 y 3.7 de la fuente. El argumento de la §1 da otra prueba corta de su Thm 3.4. Para DFR el cono es más simple (rayos (y−c)_+) y la respuesta es cerrada.

**Corolario (distorsiones generales) [D].** Para toda medida de distorsión de la forma ρ(X) = ∫_{[0,1)} VaR_u(X) m(du), con m ≥ 0 (en particular RVaR y combinaciones de RVaR, sin pedir concavidad):
sup_𝓖 ρ = sup_{c ≥ 0} e^{c} ρ((Y−c)_+) e inf_𝓖 ρ = inf_{c ≥ 0} e^{c} ρ((Y−c)_+).
La prueba es la misma, con Fubini.

**Otras nociones de envejecimiento (esbozo) [D en lo que sigue].** DFRA (Λ(x)/x decreciente) equivale a g(y)/y creciente. El cono de esas g, crecientes con g(0) = 0, está generado por y·1{y ≥ c}, con E = (1+c)e^{−c}. Por lo tanto sup_DFRA ρ = sup_c ρ(Y·1{Y≥c})·e^{c}/(1+c). Falta la cuenta explícita para RVaR [C]. NWU y NWUE no dan conos de rayos simples: no están hechos.

## 3. Media y varianza [C] (en exploración)

Con E X² = m₂ ≥ 2 (DFR con media 1 implica CV ≥ 1), la restricción E g(Y)² = m₂ ya no es lineal.
- Para β < 1, el sup con "= m₂" coincide con el sup con "≤ m₂": se puede agregar varianza sin costo con ε(y−C)_+ y C → ∞. Así el problema es convexo: maximizar un funcional lineal sobre 𝒦 ∩ {E g² ≤ m₂}.
- **Conjetura (por KKT, sin rigor).** El óptimo tiene a lo sumo dos quiebres, c₁ ∈ [0, y_α] y c₂ ∈ [y_α, y_β). El motivo: con ψ(c) = R(c) − λe^{−c} − 2η E[(Y−c)_+ g(Y)] se tiene ψ''(c)e^{c} = 1_{(y_α,y_β)}(c)/(β−α) − λ − 2η g(c), que es no creciente en cada uno de los tres tramos. Por eso cada tramo admite a lo sumo un punto de contacto, y el tramo (y_β, ∞) no conviene.
- Exploración numérica [N] (`experimentos/exp02_media_varianza_dfr.py`, SLSQP sobre 241 rayos en [0,12]; salida en `exp02_salida.txt`). Casos: (α,β) ∈ {(0.5,0.9), (0.9,0.99), (0.8,0.95)} y m₂ ∈ {2, 2.5, 3, 5, 10}.
  - m₂ = 2 sólo admite Exp(1).
  - Si m₂ ≥ 2e^{c*} (el E X² del extremo del Teorema 1), la cota de varianza no se activa y el sup coincide con el del Teorema 1.
  - Si la cota se activa, el óptimo numérico tiene **un quiebre interior** c ∈ (0, y_α) (en la grilla aparece repartido entre dos nodos vecinos), a veces junto con una pendiente en 0: g = θ₀y + θ₁(y−c)_+. **No** apareció un quiebre en [y_α, y_β).
  - El contacto en c = 0 es de borde (ψ'(0) ≤ 0), así que no contradice el conteo de arriba. Pero la conjetura de dos quiebres a ambos lados de y_α estaba mal planteada.
- **Conjetura revisada [C].** Para β < 1 y m₂ en el rango activo, el sup se alcanza (en la clausura) en la familia {θ₀y + θ₁(y−c)_+ : θ₀, θ₁ ≥ 0, 0 < c ≤ y_α}, que tiene un parámetro libre después de las dos restricciones. Falta: (a) probarlo (KKT en dimensión infinita, o reducción por intercambio en el tramo [0, y_α]); (b) contrastar la búsqueda unidimensional con SLSQP.

## 4. Novedad
- arXiv (2026-12-03): no hay nada posterior sobre DFR combinado con RVaR, peor caso o distorsión. Los trabajos posteriores de Zou (2604.10657, 2609.*, 2610.37025) no tratan DFR.
- OpenAlex y Crossref: no hay versión publicada ni citas. La charla de SUSTech del 27/10/2025 trata sólo IFR.
- La técnica de la §1 (cuantil vía la exponencial más los rayos extremos del cono) es estándar en el espíritu de Barlow–Marshall. La respuesta cerrada del Teorema 1 para DFR no aparece en la fuente, que la deja abierta.

## Referencias
- Y. Su, T. Hu, Z. Zou, *Extreme-case Range Value-at-Risk under Increasing Failure Rate*, arXiv:2506.23073 (2025).
- R. E. Barlow, A. W. Marshall, Bounds for distributions with monotone hazard rate, I y II, *Ann. Math. Statist.* 35 (1964), doi:10.1214/aoms/1177703281 y doi:10.1214/aoms/1177703282.
