# R20: peor y mejor caso de RVaR bajo DFR con media dada

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y buscar literatura.
Fecha: 2026-12-03. Marcas: **[D]** demostrado en papel, **[N]** chequeo numérico, **[C]** conjetura o abierto.

**Alcance.** El Teorema 1 resuelve sólo la parte de **media** del primer ítem de la §6 de la fuente. El caso de media y segundo momento para β < 1 queda respondido en la §3: el sup es el Teorema 2, revisado (`revision_2.md`, 63fb513), y el inf es el Teorema 3 con la §3.6, revisado (`revision_3.md`, 7918034). La §3.4 extiende el sup a β = 1 (TVaR) y está revisada, con la restricción del régimen 1. DFRA con media dada (Teorema 4, §3.7) y con media y segundo momento (Teorema 5, §3.8) están revisados (`revision_4.md`, 033b840). NWUE, IMRL y DMRL con sólo la media son el Teorema 6 (§3.9), revisado (`revision_5.md`, f40dc81). NWU queda como conjetura, con un LP en la §3.9. El Teorema 1 fue revisado el 2026-12-03 (`revision.md`, commit bf19c57: correcto); esta versión incorpora sus precisiones de encuadre.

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
- Si κ > 1, el extremo es la mezcla (1−p)δ_0 + p·Exp(media 1/p), con p = e^{1−κ}. Que el sup se alcance depende de la convención sobre DFR:
  - **Lectura literal de la Def. 2.1 de la fuente** (se exige densidad): el sup **no se alcanza**, y se aproxima por leyes DFR con densidad.
  - **Convención de Barlow–Proschan** (F̄ log-convexa en (0,∞), con un posible átomo en 0): la mezcla es DFR y el sup es un **máximo**. Es la convención que la fuente usa de hecho para IFR, cuando cuenta δ₁ y las G_{t,w} con átomo como IFR. En esa convención, la clase es exactamente 𝒦 (ver `revision.md` (2)).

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

**Comparación con IFR.** Para IFR, g = Λ^{-1} es *cóncava*. El cono queda generado por min(y, c) y por y, es decir exponenciales truncadas: es la familia 𝓕* de los Thms 3.4 y 3.7 de la fuente. **Observación.** Leer 𝓕* como los rayos min(y,c) del cono de las g cóncavas (G_{t,w} tiene cuantil (1/w)·min(y, wt), y δ₁ es el límite) da otra prueba de la reducción del Thm 3.4 de la fuente: RVaR es lineal en g y la media también, así que el extremo está en un rayo. Esa prueba no da una forma cerrada, porque para IFR el sup sobre la familia queda como un problema unidimensional. Para DFR el cono es más simple (rayos (y−c)_+) y la respuesta sale cerrada.

**Corolario (distorsiones generales) [D].** Sea ρ(X) = ∫_{[0,1)} VaR_u(X) m(du), con m ≥ 0 una medida **finita** y tal que ∫ y_u m(du) < ∞, es decir, ρ(Exp(1)) < ∞ (en particular RVaR con β < 1 y combinaciones finitas de RVaR, sin pedir concavidad). Esta hipótesis de finitud es la que permite usar Fubini. Entonces:
sup_𝓖 ρ = sup_{c ≥ 0} e^{c} ρ((Y−c)_+) e inf_𝓖 ρ = inf_{c ≥ 0} e^{c} ρ((Y−c)_+).
La prueba es la misma, con Fubini.

**Otras nociones de envejecimiento.** ~~El esbozo de DFRA que estaba aquí quedó reemplazado.~~ Ver la §3.7 (DFRA con media, Teorema 4), la §3.8 (DFRA con segundo momento, Teorema 5) y la §3.9 (NWUE, IMRL, DMRL y NWU).

## 3. Media y varianza: Teorema 2 [D, N] revisado (revisión 2, `revision_2.md`, 63fb513)

Marco: 0 ≤ α < β < 1 y m₂ ≥ 2. Se pide sup RVaR_{α,β}(X) sobre las leyes DFR con E X = 1 y E X² = m₂ (fijar la varianza es fijar m₂).

**Hechos previos [D].**
- **K.** Sea K(c,d) := E[(Y−c)_+(Y−d)_+] = e^{−max(c,d)}(2 + |c−d|). Es un núcleo de Gram (semidefinido positivo), y E g(Y)² = ∬K dν dν.
- **m₂ ≥ 2.** Como max(c,d) ≤ c+d, K(c,d) ≥ 2e^{−c}e^{−d}. Entonces E g² ≥ 2(∫e^{−c}dν)² = 2, con igualdad sólo si ν es un átomo en 0, es decir g = y (Exp(1)).
- **"= m₂" contra "≤ m₂"** (β < 1). Se agrega ε·e^{C}(y−C)_+ con C → ∞ y se reescala la media. Esto aumenta E g² en una cantidad que se puede elegir, y cambia RVaR en O(ε). Así los dos sups coinciden.
  - V(m₂) := sup{RVaR(g) : g ∈ 𝒦, E g² ≤ m₂} es no decreciente y cóncava en m₂, y vale el Teorema 1 cuando la cota no se activa.
- **Familia de dos parámetros.** Con u ∈ [0,1] y c ≥ 0, sea g_{c,u}(y) := (1−u)y + u·e^{c}(y−c)_+. Tiene media 1. Para c ≤ y_α:
  - RVaR(g_{c,u}) = κ + u·D(c), con D(c) := e^{c}(κ−c) − κ = r(c) − r(0);
  - E g_{c,u}² = 2 + 2cu + 2u²(e^{c}−1−c) =: Q(c,u), que es estrictamente creciente en u.
  - Si 0 < u < 1, g_{c,u}(Y) tiene densidad y tasa de falla escalonada decreciente: 1/(1−u) en [0, (1−u)c) y 1/(1−u+ue^{c}) después. Es DFR aun en la lectura literal de la Def. 2.1.
  - Si u = 1, g_{c,1}(Y) es la ley del Teorema 1: átomo 1−e^{−c} en 0 más una exponencial. Es DFR sólo en la convención de Barlow–Proschan.

**Teorema 2.** Sean 0 ≤ α < β < 1, κ = RVaR_{α,β}(Exp(1)) y m₂ > 2.

**(a) Estructura.** El sup V(m₂) se alcanza en 𝒦 ∩ {E g² ≤ m₂}, y todo maximizador es de la forma g_{c,u} con u ∈ [0,1] y 0 < c < y_α (o bien g = y). Si la cota de varianza se activa (multiplicador η > 0), además κ−2 ≤ c ≤ κ−1. En particular, nunca hay un quiebre en [y_α, ∞).
*Con la restricción de la fuente (E X² = m₂ con igualdad):* el sup es el mismo, pero en el régimen 1 con m₂ > 2e^{κ−1} **no se alcanza**, porque el maximizador tiene E g² = 2e^{κ−1} < m₂ (o 2, si κ ≤ 1). En los regímenes 2 y 3 la cota se activa, y el sup se alcanza con igualdad.

**(b) Reducción unidimensional.** V(m₂) = κ + max_{0 ≤ c ≤ y_α} u_{m₂}(c)·D(c)^+, donde u_{m₂}(c) := min{1, u : Q(c,u) = m₂} es explícito (raíz de una cuadrática).

**(c) Forma cerrada por regímenes.**
1. Si κ ≤ 1, o si m₂ ≥ 2e^{κ−1}: la cota de varianza no se activa y V = max(κ, e^{κ−1}) (Teorema 1). Con "= m₂" este valor es un sup que no se alcanza cuando m₂ > 2e^{κ−1} (o m₂ > 2, si κ ≤ 1).
2. Si κ > 1 y max(2, 2e^{κ−2}) ≤ m₂ ≤ 2e^{κ−1}:
   **V(m₂) = (m₂/2)·(κ − ln(m₂/2)).**
   El extremo es g_{c,1} con c = ln(m₂/2), es decir la mezcla (1−p)δ₀ + p·Exp(media 1/p) con p = 2/m₂.
3. Si κ > 2 y 2 < m₂ < 2e^{κ−2} (régimen mixto): V(m₂) = κ + ū(c)D(c), donde c ∈ (κ−2, κ−1) resuelve M(c) = m₂, con
   - ū(c) := (cD'(c) − D(c)) / (D(c)(e^{c}−1) − 2D'(c)(e^{c}−1−c)) ∈ (0,1),
   - M(c) := Q(c, ū(c)),
   - D'(c) = e^{c}(κ−c−1).

   El extremo g_{c,ū(c)} es una ley DFR con densidad (tasa escalonada), así que el sup es un máximo en las dos convenciones. La curva m₂ ↦ (c, V) queda parametrizada explícitamente por c: de c = κ−2 (ū = 1, m₂ = 2e^{κ−2}) hasta c = c₀ (ū = 0, m₂ = 2), donde c₀ ∈ (κ−2, κ−1) es la raíz de cD'(c) = D(c). El valor V sale exacto de (b) sin usar la monotonía de M, y (c) 3 vale como "V = máximo sobre las raíces" [D]. En la versión revisada sólo la unicidad de la raíz era [N]. **Después de la revisión 2** se probó que M es estrictamente decreciente en (κ−2, c₀), y por lo tanto que la raíz es única (paso 10, [D], revisado en la revisión 3). Aquí c₀ es la primera raíz de cD' = D a la derecha de κ−2.

*Prueba.*

**Paso 1 (existencia) [D].** Sea g_n una sucesión maximizante.
- De g_n(y)² e^{−y} ≤ E[g_n(Y)² 1{Y ≥ y}] ≤ m₂ sale g_n(y) ≤ √m₂·e^{y/2}.
- Como g_n es convexa y no decreciente, en [0,K] tiene pendiente ≤ g_n(K+1) ≤ √m₂·e^{(K+1)/2}. Así la sucesión es equi-Lipschitz en cada compacto.
- Por Arzelà–Ascoli y un argumento diagonal, una subsucesión converge localmente uniforme a una g convexa, no decreciente, con g(0) = 0.
- {g_n(Y)} está acotada en L², así que es uniformemente integrable: E g = 1. Por Fatou, E g² ≤ m₂.
- RVaR(g_n) → RVaR(g), porque la convergencia es uniforme en [y_α, y_β].

**Paso 2 (multiplicadores) [D].** Sea C el cono de las g convexas, no decrecientes, con g(0) = 0 y E g² < ∞. Sea V = V(m₂), y considérense
A := {(a,b,τ) : ∃ g ∈ C, a = E g − 1, b ≥ E g² − m₂, τ ≤ RVaR(g) − V}
y B := {(0,b,τ) : b < 0, τ > 0}.
- A es convexo (E g² es convexa) y no corta a B.
- Separando en ℝ³ hay (p,q,r) ≠ 0 con q, r ≥ 0 y r(RVaR(g) − V) − q(E g² − m₂) − p(E g − 1) ≤ 0 para toda g ∈ C.
- Si r = 0: con g = (1+δ)y y |δ| chico (E g² = 2(1+δ)² < m₂) sale q = 0, y después p = 0. Absurdo.
- Con λ := p/r y η := q/r ≥ 0 queda, para toda g ∈ C,
  RVaR(g) − λ(E g − 1) − η(E g² − m₂) ≤ V.
- En el maximizador g* esto da η(E g*² − m₂) = 0, y g* maximiza L(g) := RVaR(g) − λE g − ηE g² sobre todo C.

**Paso 3 (condiciones de primer orden) [D].** Sea ν* la medida de g*. Para c ≥ 0, g* + t(y−c)_+ ∈ C si t ≥ 0, y (1+t)g* ∈ C si |t| < 1. Derivando L en t = 0:
- ψ(c) := R(c) − λe^{−c} − 2η h(c) ≤ 0 para todo c ≥ 0, con h(c) := E[(Y−c)_+ g*(Y)];
- ∫ψ dν* = RVaR(g*) − λE g* − 2ηE g*² = 0 (Fubini).

Por lo tanto ψ = 0 en sop ν*, porque ψ es continua.

Regularidad de ψ:
- ψ es C¹, tiende a 0 en ∞ (Y·g*(Y) es integrable) y es C² fuera de {y_α, y_β}.
- Su segunda derivada es ψ''(c) = e^{−c}φ(c), con φ(c) := 1_{(y_α,y_β)}(c)/(β−α) − λ − 2η g*(c).
  - Se usan h'' = g*(c)e^{−c} y R'' = e^{−c}1_{(y_α,y_β)}/(β−α).
- φ es continua y no creciente en cada tramo [0,y_α), (y_α,y_β), (y_β,∞). En y_α salta +1/(β−α) y en y_β salta −1/(β−α).

**Paso 4 (η = 0) [D].** Si η = 0, para toda g ∈ C con E g = 1 vale RVaR(g) ≤ V. Entonces V es el sup del Teorema 1.
- Su maximizador es único: r(c) < r(c*) para c ≠ c*, y RVaR es el promedio de r bajo la probabilidad e^{−c}ν(dc).
- Ese maximizador es y si κ ≤ 1, o g_{c*,1} con c* = κ−1 < y_α si κ > 1.
- Así g* es ese maximizador, y es factible. Esto da (c) 1. Recíprocamente, si m₂ < 2e^{κ−1} y κ > 1, entonces η > 0.

**Paso 5 (soporte, η > 0) [D].** Llamamos *contacto* a un punto con ψ = 0, que es un máximo de ψ.

*(i) No hay contactos en [y_β, ∞).*
- En (y_β, ∞), φ = −λ − 2ηg* es no creciente y tiende a −∞ (g* → ∞).
- Si φ(y_β+) ≤ 0, ψ es cóncava en [y_β,∞) y tiende a 0. Entonces ψ' ≥ 0 allí, y un contacto c₀ ≥ y_β forzaría ψ ≡ 0 en [c₀,∞). Eso contradice φ < 0.
- Si φ(y_β+) > 0, entonces φ(y_β−) > 0. Así ψ es estrictamente convexa cerca de y_β y en su parte convexa a la derecha, y no puede tener un máximo interior ahí. En la parte cóncava vale lo anterior.

*(ii) No hay contactos en [y_α, y_β).*
- Un contacto c₀ ∈ (y_α, y_β) es un máximo interior, así que φ(c₀) ≤ 0. Por monotonía, φ ≤ 0 en [c₀, y_β), y φ ≤ −1/(β−α) < 0 en (y_β, ∞).
- Como ψ es C¹, ψ es cóncava en [c₀, ∞), con ψ(c₀) = 0 = máx y ψ'(c₀) = 0. Entonces ψ es no creciente y tiende a 0, así que ψ ≡ 0 en [c₀,∞). Esto contradice φ < 0 en (y_β,∞).
- Para c₀ = y_α: si φ(y_α+) ≤ 0 vale el mismo argumento. Si φ(y_α+) > 0, ψ es estrictamente convexa a la derecha de y_α con ψ'(y_α) = 0, así que ψ > 0 ahí. Absurdo.

*(iii) A lo sumo un contacto en (0, y_α).*
- Sean c₀ < c₀' dos contactos. Como φ(c₀) ≤ 0, φ ≤ 0 en [c₀, y_α) y ψ es cóncava ahí. Con ψ(c₀) = ψ(c₀') = 0 = máx, sale ψ ≡ 0 en [c₀,c₀'].
- Entonces φ ≡ 0, y g* es constante en (c₀,c₀') (η > 0).
- Pero g*'(c+) = ν*([0,c]), así que ν*([0,c₀']) = 0. Esto contradice c₀ ∈ sop ν*.

Por lo tanto sop ν* ⊂ {0, c₁} con 0 < c₁ < y_α, es decir g* = θ₀y + θ₁(y−c₁)_+ = g_{c₁,u} con u = θ₁e^{−c₁}. Esto prueba (a), salvo la cota sobre c₁.

**Paso 6 (κ−2 ≤ c₁ ≤ κ−1) [D].** Sea Ψ := e^{c}ψ. Para c ≥ c₁, K(c,0) = e^{−c}(2+c) y K(c,c₁) = e^{−c}(2+c−c₁), así que
Ψ(c) = r(c) − A − Bc, con B = 2η(θ₀+θ₁) > 0.
- Con Ψ(c₁) = Ψ'(c₁) = 0 (contacto interior), la recta A + Bc es tangente a r en c₁ y Ψ ≤ 0 a la derecha.
- Eso exige r'(c₁) = B ≥ 0, es decir c₁ ≤ κ−1, y r''(c₁) ≤ 0, es decir e^{c₁}(κ−c₁−2) ≤ 0, o sea c₁ ≥ κ−2.

**Paso 7 (reducción) [D].** Por (a), V(m₂) = max{κ + uD(c) : 0 ≤ c ≤ y_α, 0 ≤ u ≤ 1, Q(c,u) ≤ m₂}. Como Q es creciente en u, se toma el mayor u admisible si D(c) > 0, y u = 0 si no. Esto es (b).

**Paso 8 (régimen u = 1: certificado KKT) [D].** Sea κ > 1, y sea c₁ := ln(m₂/2) ∈ [max(0,κ−2), κ−1]. Tomamos g* := g_{c₁,1}, que tiene E g*² = 2e^{c₁} = m₂, 2η := κ−c₁−1 ≥ 0, y λ tal que Ψ(c₁) = 0.
- En [0, c₁]: Ψ(c) = e^{c}(a − bc) − λ, con a = κ − 2η(2+c₁) y b = 1 − 2η = 2+c₁−κ ≥ 0.
  - Una cuenta da a − b = bc₁, así que Ψ'(c) = b e^{c}(c₁−c) ≥ 0. Por lo tanto Ψ ≤ Ψ(c₁) = 0.
- En [c₁, y_α]: Ψ = r − (recta tangente en c₁). Como r'' = e^{c}(κ−c−2) ≤ 0 para c ≥ c₁ ≥ κ−2, Ψ ≤ 0.
- En [y_α, ∞): r es no creciente y la recta es creciente (pendiente r'(c₁) ≥ 0). Entonces r(c) ≤ r(y_α) ≤ recta(y_α) ≤ recta(c).
- **Suficiencia.** Para g factible con medida ν:
  RVaR(g) = ∫R dν ≤ ∫(λe^{−c} + 2ηh*(c))dν = λ + 2ηE[g g*] ≤ λ + 2η√(E g²·E g*²) ≤ λ + 2ηm₂.
  Además, ∫ψ dν* = 0 da RVaR(g*) = λ + 2ηm₂.
- Valor: r(c₁) = (m₂/2)(κ − ln(m₂/2)). Esto prueba (c) 2, con una prueba autocontenida que no usa los pasos 1 a 6.

**Paso 9 (régimen mixto) [D salvo unicidad].** Sea κ > 2 y 2 < m₂ < 2e^{κ−2}.
- Por el paso 4, η > 0, y la cota se activa: Q(c₁,u) = m₂.
- u = 1 daría c₁ = ln(m₂/2) < κ−2, lo que contradice el paso 6. u = 0 daría E g*² = 2 < m₂. Entonces 0 < u < 1 y 0 < c₁ < y_α, y (c₁, u) es un máximo interior de κ + uD(c) sujeto a Q(c,u) = m₂.
- Como ∂_uQ = 2c + 4u(e^{c}−1−c) > 0, valen los multiplicadores de Lagrange. La condición D·∂_cQ = u·D'·∂_uQ es lineal en u y da u = ū(c₁).
- Además, c₁ ∈ [κ−2, κ−1] por el paso 6. Esto da (c) 3.
- En c = κ−2, numerador y denominador de ū coinciden (ambos valen ce^{c} − 2e^{c} + c + 2), así que ū = 1 y el régimen empalma con (c) 2. □

**Chequeos numéricos [N].**
- `experimentos/exp03_reduccion_1d.py` (salida `exp03_salida.txt`): la reducción 1-D coincide con el SLSQP de 241 rayos (exp02) en los 15 casos. La diferencia es ≤ 5,5·10⁻⁴, siempre a favor de la 1-D, que es lo que se espera porque SLSQP usa una grilla de c.
- `experimentos/exp04_regimenes.py` (salida `exp04_salida.txt`): 6 pares (α,β), entre ellos (0,99; 0,999), y m₂ ∈ {2,05, …, 20}.
  - Las fórmulas de (c) coinciden con la 1-D a ≤ 10⁻⁸.
  - El certificado KKT armado con el óptimo da max ψ ≤ 10⁻⁵ en [0,30]. Los únicos valores positivos son de redondeo, en el contacto c = 0 del régimen mixto.
  - M es estrictamente decreciente en (κ−2, c₀) en los 4 casos con κ > 2.

**Paso 10 (unicidad de la raíz: M estrictamente decreciente) [D] revisado (revisión 3).** Usamos s := κ − c, E := e^{c} y N := cD' − D. Sympy da:
- N = Ecs − Ec − Es + c + s;
- Den − N = E(2 − s)(E − 1 − c), donde Den es el denominador de ū.

En c = κ−2 (s = 2), N = E(c−2) + c + 2 > 0 para c > 0. En c = κ−1 (s = 1), N = c + 1 − E < 0. Sea c₀ la primera raíz de N en (κ−2, κ−1).

En (κ−2, c₀) vale N > 0 y Den − N > 0, porque s < 2. Así Den > N > 0, y ū ∈ (0,1) es continua.

*Certificado para cada punto de la rama.* Sean c ∈ (κ−2, c₀) y u = ū(c), con θ₀ = 1−u, θ₁ = ue^{c}, 2η := r'(c)/(θ₀+θ₁) > 0 y λ tal que Ψ(c) = 0.
- En [c, ∞), Ψ ≤ 0, como en el paso 8 (c ≥ κ−2 y c < κ−1 ≤ y_α).
- Sympy: con esos multiplicadores, **Ψ(0) = 0 ⟺ u = ū(c)**. La condición de contacto en 0 es exactamente la de Lagrange; esto vale para r general.
- En [0, c], ψ'' = e^{−x}φ con φ no creciente, así que ψ es convexa y después cóncava. Además ψ''(c) = e^{−c}r''(c) = (κ−c−2) < 0 (Ψ'' es continua en c).
  - Si ψ fuera cóncava en todo [0,c], tendríamos ψ(0) = ψ(c) = 0 = ψ'(c) con ψ estrictamente cóncava cerca de c, lo que es imposible.
  - Por lo tanto ψ es convexa en [0,t] y cóncava en [t,c]. En [t,c], ψ' ≥ ψ'(c) = 0, así que ψ ≤ ψ(c) = 0. En [0,t], ψ ≤ max(ψ(0), ψ(t)) ≤ 0.
- La suficiencia sigue como en el paso 8, ahora con **unicidad**. Si g es factible con RVaR(g) = V, la cadena RVaR(g) ≤ λ + 2ηE[gg*] ≤ λ + 2η√(E g²·m₂) ≤ λ + 2ηm₂ es una igualdad. Como η > 0, hay igualdad en Cauchy–Schwarz con E g² = m₂, así que g ∝ g*, y por la media g = g*.

*Conclusión.* Para cada c ∈ (κ−2, c₀), g_{c,ū(c)} es el **único** maximizador con m₂ = M(c).
- Si M(c) = M(c') con c ≠ c', habría dos maximizadores distintos para el mismo m₂. Por lo tanto M es inyectiva y continua en (κ−2, c₀), es decir estrictamente monótona.
- Con M(κ−2) = 2e^{κ−2} y M(c₀−) = 2, M es decreciente y cubre (2, 2e^{κ−2}).
- Esto da además una prueba de (c) 3 que no depende de los pasos 1 a 6.

**Lectura.**
- Con varianza moderada, el peor caso **no** es la mezcla átomo + exponencial del Teorema 1. Es una ley con tasa de falla de dos escalones (régimen mixto), o, si κ ≤ 2 + ln(m₂/2), la mezcla átomo + exponencial con p = 2/m₂.
- La varianza sólo deja de importar a partir de m₂ = 2e^{κ−1}.
- Como en el caso IFR de la fuente (§4), con media y varianza el extremo queda en una familia de dimensión finita. Para DFR, además, la familia es explícita y el valor sale en forma cerrada en dos de los tres regímenes.

## 3.3 Teorema 3: el inf con media y segundo momento (β < 1) [D, N] revisado (revisión 3, `revision_3.md`, 7918034; (c) probado en la §3.6)

La conjetura "el inf con varianza sigue siendo 0" es **falsa**. El inf es 0 sólo si m₂ ≥ 2/(1−β).

Sea W(m₂) := inf{RVaR(g) : g ∈ 𝒦, E g = 1, E g² = m₂}, con 0 ≤ α < β < 1 y m₂ > 2.

**(a) [D]** W(m₂) = 0 ⟺ m₂ ≥ 2/(1−β). En ese caso el inf se alcanza en la convención de Barlow–Proschan, por leyes con átomo ≥ β en 0.
- (⇐) e^{y_β}(Y−y_β)_+ tiene RVaR 0 y E X² = 2e^{y_β} = 2/(1−β). Para m₂ mayor, se mezclan rayos en y_β y en un C grande, todos con R = 0, y la continuidad de Q da cualquier m₂.
- (⇒) Sea W_≤ el inf con "≤ m₂", que cumple W_≤ ≤ W. Con el argumento del paso 1 aplicado a una sucesión minimizante, W_≤ se alcanza en una g con E g² ≤ m₂. Si W = 0, entonces W_≤ = 0, y RVaR(g) = 0 obliga a VaR_u = 0 para u < β, es decir a un átomo q ≥ β en 0. Por la falta de memoria, X | X > 0 = g(c_q + Y') con g(c_q + ·) ∈ 𝒦 de media 1/(1−q). Entonces m₂ ≥ E X² ≥ (1−q)·2/(1−q)² = 2/(1−q) ≥ 2/(1−β).

**Observación (revisión 3).** El inf con "=" coincide con el inf con "≤", W = W_≤. Para verlo, se mezcla g con εe^{C}(Y−C)_+ (C ≥ y_β) y se reescala la media: RVaR queda multiplicado por 1/(1+ε), y E g² sube a cualquier valor mayor. Además, en (a)(⇐) basta un solo rayo e^{C}(Y−C)_+ con C = ln(m₂/2) ≥ y_β.

**(b) Certificado [D].** Sean c ∈ (y_α, y_β) con c ≥ y_β − 1 y u ∈ (0,1] con Q(c,u) = m₂. Supongamos que vale una de estas dos condiciones:
- (i) u = ū₋(c) < 1, con ū₋ la fórmula de ū usando D₋ := κ − r(c) en lugar de D y **D₋′ = (D₋)′ = −r′(c)** en lugar de D′. Con +r′ la fórmula da otra cosa. Es lo mismo que usar D = r − κ con su derivada, porque la fórmula no cambia si se invierte el signo de D y de D′ a la vez;
- (ii) u = 1 (c = ln(m₂/2)) y Γ(c) := e^{c}(κ − r(c)) + r'(c)(2e^{c} − 2 − c) ≥ 0.

Entonces g_{c,u} es el **único** minimizador, y W(m₂) = κ − u(κ − r(c)).

*Prueba.* Es el espejo del paso 10. Para el mínimo, ψ₋ := R − λe^{−c} + 2ηh ≥ 0, con φ₋ = 1_{(y_α,y_β)}/(β−α) − λ + 2ηg* no decreciente en [0, c] (el salto en y_α es hacia arriba). Así ψ₋ es cóncava y después convexa en [0, c]. Elegimos 2η = −r'(c)/(θ₀+θ₁) > 0 (r' < 0 en (y_α, y_β)) y λ tal que Ψ(c) = 0.
- En [c, ∞), Ψ = r + (recta con pendiente −r'(c) > 0) y Ψ'(c) = 0. r es convexa en [c, y_β] porque c ≥ y_β − 1, y la recta tangente es ≤ 0 en y_β y decreciente después, donde r = 0. Por lo tanto Ψ ≥ 0.
- En [0, c] (sympy, r general): Ψ(0) = 0 ⟺ u = ū₋(c). Con u = 1, Ψ(0) = Γ(c)·e^{−c}·(factor positivo), así que (ii) da Ψ(0) ≥ 0. En la parte convexa [t, c], ψ₋' ≤ ψ₋'(c) = 0, así que ψ₋ ≥ 0. En la parte cóncava, ψ₋ ≥ min(ψ₋(0), ψ₋(t)) ≥ 0.
- **Suficiencia con unicidad.** RVaR(g) ≥ λ − 2ηE[gg*] ≥ λ − 2η√(E g²·m₂) = λ − 2ηm₂ = RVaR(g*), con igualdad sólo si g = g*. □

**(c) Regímenes.** Si existe c₁⁻ con ū₋(c₁⁻) = 1 y la rama mixta {c : ū₋(c) ∈ (0,1)} = (c₁⁻, c₀⁻) cumple las condiciones de (b):
1. Si 2 < m₂ ≤ 2e^{c₁⁻}: **mixto.** W = κ − ū₋(c)(κ − r(c)), con c ∈ (c₁⁻, c₀⁻) la única raíz de M₋(c) = m₂. Que la raíz sea única es [D] por la unicidad de (b), igual que en el paso 10. El extremo tiene tasa de falla de dos escalones y densidad.
2. Si 2e^{c₁⁻} ≤ m₂ < 2/(1−β): **W = r(ln(m₂/2))**, con r(c) = [1 − (1−β)(y_β−c+1)e^{c}]/(β−α), alcanzado por la mezcla átomo + exponencial con p = 2/m₂ (sólo en la convención de Barlow–Proschan).
3. Si m₂ ≥ 2/(1−β): W = 0, por (a).

Que esas condiciones se cumplan está verificado numéricamente, no demostrado [N]:
- `experimentos/exp07_rama_inf.py` (salida `exp07_salida.txt`): 2000 pares (α, β) en una grilla de [0; 0,98] × (α; 0,999).
  - La rama es contigua, M₋ es monótona, c₁⁻ ≥ y_β − 1, Den − N cambia de signo en c₁⁻ (ū₋ = 1), y Γ ≥ 0 en [c₁⁻, y_β) (mínimo 1,5·10⁻⁸ en la escala e^{−c₁}).
  - Fallan los 25 pares con α = 0 y 5 con α = 0,02, que son pares con rama más corta que la grilla.
- ~~α = 0 queda abierto~~ **Corregido (revisión 3).** Lo que decía antes era inexacto. Con α = 0, Γ < 0 sólo en (0, y_β − 1), fuera del rango que usa el certificado. Si β > 1 − 1/e **hay** rama mixta, con c₁⁻ = y_β − 1, y si β ≤ 1 − 1/e no la hay. El chequeo `alfa0()` de exp07 evaluaba Γ en todo (0, y_β). La §3.6 prueba (c) para todo α ≥ 0.
- `exp05_inf_varianza.py` (SLSQP, 161 rayos) y `exp06_inf_y_tvar.py`: la 1-D del inf coincide con SLSQP a ≤ 2,4·10⁻⁴. El certificado numérico da min ψ₋ ≥ −3·10⁻⁷ (redondeo) en 4 pares × 8 valores de m₂, y el soporte de SLSQP es {0, c} con c ∈ (y_α, y_β).

**Lectura.** El mejor caso es el espejo del peor:
- el peor caso pone el quiebre en κ−2 ≤ c ≤ κ−1 < y_α, antes del tramo del RVaR, para cargar masa en la cola relevante;
- el mejor caso lo pone en y_β − 1 ≤ c < y_β, dentro del tramo, para vaciar los cuantiles bajos con un átomo en 0 sin pasarse de varianza.

## 3.4 β = 1 (TVaR) con segundo momento [D, N] revisado (revisión 3), con las restricciones de abajo

**Corolario.** Sea β = 1 (κ = 1 + y_α). Entonces:
- El sup tiene **los mismos valores y regímenes** que el Teorema 2. El sup con "=" coincide con el sup con "≤": agregar masa en un rayo lejano no baja TVaR, porque r = 1/(1−α) ≥ TVaR en [y_α, ∞).
  - **Excepción en el régimen 1** (m₂ ≥ 2/(1−α)), señalada por la revisión 3. Ahí fallan el Teorema 2(a) y la no alcanzabilidad de (c) 1. Toda ν sobre [y_α, ∞) con Q ≤ m₂ es maximizadora, así que el maximizador no es único. Y el sup **sí se alcanza** con "=", por el rayo e^{C}(Y−C)_+ con C = ln(m₂/2) ≥ y_α, que tiene E X² = m₂ y TVaR = 1/(1−α).
  - En los regímenes 2 y 3 valen el enunciado y la prueba del Teorema 2, con los cambios de abajo.
  - Regímenes: e^{y_α} = 1/(1−α) si m₂ ≥ 2/(1−α); (m₂/2)(1 + y_α − ln(m₂/2)) si max(2, 2e^{y_α−1}) ≤ m₂ ≤ 2/(1−α); y el mixto si y_α > 1 (α > 1 − 1/e) y m₂ < 2e^{y_α−1}.
- inf TVaR con "= m₂" = 1 + y_α = TVaR_α(Exp(1)). Si **α > 0**, no se alcanza para m₂ > 2: se aproxima con (1−ε)Y más una cola lejana de peso ε → 0 que lleva el segundo momento a m₂. Si α = 0, TVaR₀ es la media, igual a 1, y se alcanza siempre.

*Cambios en la prueba del Teorema 2 con y_β = ∞.*
- Existencia: RVaR(g_n) → RVaR(g) por integrabilidad uniforme, en lugar de convergencia uniforme en un compacto.
- Paso 4: el maximizador de sólo media no es único (r es constante en [y_α, ∞)). Pero toda ν sobre [y_α, ∞) tiene Q ≥ 2e^{y_α}, porque e^{−max(c,d)} ≥ e^{−c−d}e^{y_α} cuando min(c,d) ≥ y_α. Así que η = 0 obliga a m₂ ≥ 2/(1−α), que es el régimen 1.
- Paso 5(i) es vacío. El paso 5(ii) se aplica a (y_α, ∞) porque φ → −∞.
- Pasos 6, 8 y 10: en [y_α, ∞), r es constante = e^{y_α} ≤ recta tangente.

*Numérico* (`exp06`, parte (iv)): α ∈ {0,5; 0,8; 0,95} y m₂ ∈ {2,5; 4; 8; 30}, cubriendo los tres regímenes. La fórmula supera al SLSQP de 101 rayos en [0,10] por ≤ 4·10⁻³, por la grilla, y nunca queda por debajo.

**Chequeo espejo con la §4 de la fuente (IFR, media y segundo momento).**
- La fuente reduce sup e inf a 𝒢₁ ∪ 𝒢₂ (Thms 4.5 y 4.6):
  - 𝒢₂: tasa de falla de **dos escalones** constantes, k₁ en [0,T) y k₂ después;
  - 𝒢₁: exponencial **demorada** (y truncada).
- Nuestros extremos DFR son los espejos:
  - el régimen mixto es una tasa de dos escalones (decreciente en lugar de creciente);
  - la mezcla átomo + exponencial cumple el papel de la demora: un átomo en 0 en lugar de una masa nula en [0, Δ).
- Para el **sup** de TVaR, la fuente usa sólo 𝒢₁ (el Thm 4.4 trata sólo el sup). En DFR, el sup de TVaR usa la mezcla átomo + exponencial salvo cuando α > 1 − 1/e y m₂ < 2e^{y_α−1}, donde aparece la tasa de dos escalones. El espejo no es exacto en ese punto.
- La fuente deja sus familias como problemas de una variable sin forma cerrada. Para DFR, dos de los tres regímenes salen cerrados, y el tercero queda como una ecuación escalar con raíz única.

## 3.5 Pendiente [C]
- ~~Revisión de paso 10, Teorema 3 y §3.4~~: hecha (revisión 3). Falta la revisión de la §3.7 (DFRA).
- ~~En el Teorema 3(c), probar las condiciones de la rama y el caso α = 0~~: hecho en la §3.6 y revisado (revisión 3).
- El inf con β = 1 y "≤ m₂" es trivial (Exp(1)); el caso con "=" ya está hecho.
- DFRA y otras nociones de envejecimiento.

## 3.6 Prueba de las condiciones de régimen del Teorema 3(c), para todo α ≥ 0 [D] revisado (revisión 3, 7918034)

Esta sección se agregó después de enviar la §3.3 a revisión, y no modifica la §3.3. Pasa el Teorema 3(c) de [N] a [D] e incluye α = 0. La enunciamos así:

**Teorema 3(c′).** Sean 0 ≤ α < β < 1, ρ := β−α, b := 1−β y T := min(1, y_β − y_α). Para t ∈ [0, T] sea
F(t) := ρκ − 1 + (1−t)e^{−t} + b·t·(2 + y_β − t).
Sean t₁ el primer cero de F en (0, T] y c₁⁻ := y_β − t₁. Cuando α > 0, t₁ < T. Si α = 0, c₁⁻ = (y_β − 1)_+.
1. Si 2 < m₂ ≤ 2e^{c₁⁻} (régimen vacío si c₁⁻ = 0): W = κ − ū₋(c)(κ − r(c)), con c ∈ (c₁⁻, c₀⁻) la única raíz de M₋(c) = m₂. Aquí c₀⁻ es el primer cero de N₋ := cD₋' − D₋ a la derecha de c₁⁻.
2. Si max(2, 2e^{c₁⁻}) ≤ m₂ < 2/(1−β): W = r(ln(m₂/2)).
3. Si m₂ ≥ 2/(1−β): W = 0.

En los regímenes 1 y 2 el minimizador es único.

*Prueba.*

**(i) F en forma cerrada (sympy).** Con t := y_β − c, para c ∈ (y_α, y_β) vale ρΓ(c)/e^{c} = F(t), con Γ como en el Teorema 3(b). Se usan r = [1 − (1+t)e^{−t}]/ρ y r' = −te^{−t}/ρ.

**(ii) Signos en los extremos.**
- F(0) = ρκ > 0.
- F(1) = e^{−y_α}(1 + y_α − e^{y_α}), que es < 0 si α > 0 (sympy).
- En t = y_β − y_α, es decir c = y_α: F = ρ(d−2)(e^{y_α} − 1 − y_α), con d := κ − y_α ∈ [0,1]. Esto es < 0 si α > 0 (sympy; la cuenta a mano usa que r es C¹ en y_α).

Así, si α > 0, F(T) < 0, y existe un primer cero t₁ ∈ (0, T). Por lo tanto c₁⁻ ∈ (max(y_α, y_β−1), y_β), y Γ > 0 en (c₁⁻, y_β).

- **α = 0 (sympy):** F(t) = (1−t)·b·(e^{c} − 1 − c). Así Γ > 0 exactamente cuando c > y_β − 1, y entonces c₁⁻ = (y_β−1)_+. Si y_β ≤ 1 (β ≤ 1 − 1/e), Γ > 0 en todo (0, y_β) y no hay régimen mixto.

**(iii) Régimen 2.** Para c = ln(m₂/2) ∈ [c₁⁻, y_β), valen c > y_α (o c > 0 si α = 0), c ≥ y_β − 1 y Γ(c) ≥ 0. Es decir, se cumple (b)(ii).

**(iv) Régimen 1.**
- Para un D general, Den − N = E·D − D'(2E − 2 − c). Con D = D₋ = κ − r, esto es exactamente Γ.
- En c₁⁻, Γ = 0, así que D₋ = D₋'(2E−2−c)/E y N₋ = D₋'·(E(c−2) + c + 2)/E > 0, porque D₋' = −r' > 0 y E(c−2) + c + 2 > 0 para c > 0. Además ū₋(c₁⁻) = 1.
- Cuando c → y_β, N₋ → −κ < 0, así que c₀⁻ existe.
- En (c₁⁻, c₀⁻), N₋ > 0 y Γ > 0, así que Den = N₋ + Γ > 0 y ū₋ = N₋/Den ∈ (0,1) es continua. Cada c de ese intervalo cumple (b)(i), con c > y_α y c ≥ y_β−1.
- Por la unicidad del minimizador en (b), M₋ es inyectiva en (c₁⁻, c₀⁻), y por lo tanto estrictamente monótona. Como M₋(c₁⁻) = Q(c₁⁻, 1) = 2e^{c₁⁻} y M₋(c₀⁻) = Q(c₀⁻, 0) = 2, M₋ cubre (2, 2e^{c₁⁻}).

**(v) Régimen 3.** Es el Teorema 3(a). □

**Chequeo [N].** `experimentos/exp08_inf_alfa0.py` (salida `exp08_salida.txt`) compara las fórmulas de (c′) con la reducción 1-D del inf. Hay 9 pares (α,β), cuatro de ellos con α = 0, y 7 valores de m₂ entre 2,05 y 1000. La diferencia máxima es 1,1·10⁻⁷.

En `exp07`, los 25 "sin rama" con α = 0 son exactamente los β con y_β ≤ 1, para los que (c′) dice que no hay régimen mixto. Las fallas con α = 0,02 vienen de la resolución de la grilla.

## 3.7 DFRA con media dada: Teorema 4 [D, N] revisado (revisión 4, `revision_4.md`, 033b840)

Esta sección reemplaza el esbozo de DFRA de la §2, que la revisión 1 marcó por el problema de los rayos con átomo y hueco.

**Convención.** F (en ℝ₊) es **DFRA** si Λ(x)/x es no creciente en x > 0, con Λ := −ln F̄. Se admite un átomo en 0 (Λ(0+) > 0). También se admiten tramos planos de Λ, es decir huecos en el soporte, porque DFRA no los prohíbe. Lo que sí prohíbe son los saltos hacia arriba de Λ en x > 0. Si se exige densidad, los extremos de abajo no se alcanzan, pero se aproximan.

**Lema A (representación) [D].** Sean g(y) := F^{-1}(1−e^{−y}) (cuantil izquierdo, continua por izquierda y no decreciente) e Y ~ Exp(1). Entonces X =_d g(Y), y

F es DFRA ⟺ g(y)/y es no decreciente en y > 0.

*Prueba.* Como g es continua por izquierda, {y : g(y) ≤ x} = [0, Y_x], así que F(x) = 1 − e^{−Y_x} y Λ(x) = Y_x = sup{y : g(y) ≤ x}.

(⇒) Sean 0 < y₁ < y₂ y x_i := g(y_i). Si x₁ = 0 no hay nada que probar. Si x₁ > 0:
- Para x' < x₁ vale Λ(x') < y₁. Por DFRA, Λ(x) ≤ xΛ(x')/x' < xy₁/x' para x ≥ x', y haciendo x' ↑ x₁ queda Λ(x) ≤ xy₁/x₁ para x > x₁.
- Entonces Λ(x) < y₂ para todo x < z := x₁y₂/y₁: si x ≥ x₁ por lo anterior, y si x < x₁ porque Λ(x) < y₁.
- Por lo tanto g(y₂) ≥ z, es decir g(y₂)/y₂ ≥ g(y₁)/y₁.

(⇐) Sean 0 < x₁ < x₂ e Y₂ := Λ(x₂) < ∞. Se puede suponer que X no es ≡ 0, y entonces g → ∞.
- Sea y < x₁Y₂/x₂. Como el conjunto {g ≤ x₂} es [0, Y₂], para y'' ∈ (y, Y₂] con g(y'') ≤ x₂ vale g(y) ≤ y·g(y'')/y'' ≤ yx₂/y''.
- Eligiendo y'' cerca de Y₂, eso es ≤ x₁. Así Λ(x₁) ≥ y.
- Tomando sup sobre y queda Λ(x₁) ≥ x₁Λ(x₂)/x₂. □

**Cono.** Sea h := g/y, que es no decreciente, continua por izquierda y ≥ 0, así que h(y) = μ([0, y)) con μ ≥ 0. Entonces g = ∫ k_c μ(dc), con los **rayos** k_c(y) := y·1{y > c}.
- La ley de k_c(Y) es un átomo 1−e^{−c} en 0 más c + Exp(1) con probabilidad e^{−c}: un átomo y un hueco (0, c). Es DFRA por el Lema A, y además se ve directamente: Λ = c en (0,c] y Λ(x) = x después.
- E k_c(Y) = (1+c)e^{−c}.
- RVaR(k_c) =: S(c), con S(c) = κ si c ≤ y_α, S(c) = [(1+c)e^{−c} − (1−β)(1+y_β)]/(β−α) si y_α ≤ c < y_β, y S(c) = 0 si c ≥ y_β.
- Por Fubini, RVaR(g) = ∫ s(c) π(dc), con π := (1+c)e^{−c}μ(dc), que es una probabilidad cuando la media es 1, y s(c) := e^{c}S(c)/(1+c).

**Teorema 4.** Sea 0 ≤ α < β ≤ 1. Sobre las leyes DFRA con media 1:
- **(a)** **sup RVaR_{α,β} = κ / ((1−α)(1+y_α)) = s(y_α).** Si β < 1 y α > 0, lo alcanza **sólo** la ley αδ₀ + (1−α)·ley de (y_α + E)/((1−α)(1+y_α)), con E ~ Exp(1): todo el α inferior va a 0, y la cola es una exponencial corrida. Con densidad no se alcanza, pero se aproxima. Si α = 0, el sup es κ, alcanzado por Exp(1).
- **(b)** inf RVaR_{α,β} = 0 si β < 1, y = 1 + y_α (Exp(1)) si β = 1.

*Prueba.*
- En [0, y_α], s(c) = κe^{c}/(1+c), que es estrictamente creciente para c > 0.
- En [y_α, y_β), s(c) = [1 − (1−β)(1+y_β)e^{c}/(1+c)]/(β−α), que es estrictamente decreciente y tiende a 0 en y_β.
- s = 0 en [y_β, ∞).
- Así max s = s(y_α), y el máximo es único si α > 0. Para (b), si β = 1 vale s ≥ 1 + y_α, con igualdad sólo en c = 0, porque s = e^{y_α} = 1/(1−α) ≥ 1 + y_α en [y_α, ∞).
- Una ley con densidad tiene g continua, mientras que k_{y_α} salta en y_α. Por lo tanto π ≠ δ_{y_α}, y la desigualdad es estricta.
- **Aproximación.** g_ε(y) := y·h_ε(y), con h_ε suave, estrictamente creciente, ≥ ε, y que converge a 1{y > y_α}. Así g_ε(Y) tiene densidad, es DFRA por el Lema A, y RVaR(g_ε) → s(y_α) por convergencia dominada, después de normalizar la media. □

**Corolario.** Para ρ = ∫VaR_u m(du), con m ≥ 0 finita y ρ(Exp(1)) < ∞: sup_DFRA ρ = sup_c e^{c}ρ(k_c(Y))/(1+c), y lo mismo para el inf.

**Controles.**
- DFR ⊂ DFRA, así que el sup DFRA es ≥ max(κ, e^{κ−1}). En (0,9; 0,99) da 9,2253, contra 7,7426 para DFR.
- β = 1: el sup es 1/(1−α), la cota trivial.
- β ↓ α: sup VaR_α = y_α e^{y_α}/(1+y_α) = y_α/((1−α)(1+y_α)). Este valor no se alcanza, porque el rayo óptimo deja un átomo α exacto en 0 y el VaR izquierdo da 0; se aproxima con c ↑ y_α. **Es exactamente la inversa de la cota DFRA de Sengupta** (1994, Tabla 2, DFRA con r = 1): F̄(x) ≤ δ_x con δ(1 − 1/ln δ) = μ/x. Con δ = 1−α se obtiene ese x. Lo verificó la revisión 4 leyendo el artículo completo (repositorio del ISI, handle 10263/4361). El extremo de Sengupta es el mismo rayo con átomo y hueco.

**Numérico [N]** (`experimentos/exp09_dfra_media.py`, salida `exp09_salida.txt`):
- **(1)** Un LP propio sobre g lineal a trozos con la restricción g_j/y_j no decreciente, sin usar rayos, da el sup a ≤ 5·10⁻³ en 6 pares (α,β), siempre por debajo. La diferencia viene de la grilla: el óptimo salta en y_α. El inf da 0.
- **(2)** Leyes DFRA concretas: Weibull y Gamma con k < 1, y 8 mezclas al azar de rayos átomo + hueco, con cuantiles calculados desde la supervivencia. No hay violaciones, y max RVaR/sup = 0,95.

**Novedad.**
- **El caso VaR es clásico:** es la cota DFRA de Sengupta (1994, Tabla 2, r = 1) invertida, verificado en la revisión 4. Sengupta trata un solo momento por vez y sólo cotas de F̄: no trata RVaR con 0 < α < β < 1 ni dos momentos a la vez. También la técnica (rayos extremos de la clase de tasas acumuladas) es la suya. Lo nuevo son sólo las formas cerradas de RVaR (Teorema 4 con 0 < α < β < 1, y Teorema 5).
- La forma cerrada del sup de RVaR con 0 < α < β < 1 bajo DFRA no apareció en la búsqueda del 2026-12-03 (web y arXiv): sólo aparecen la fuente IFR y trabajos de estadísticos de orden para DFR/DFRA (arXiv:2002.03660).
- La técnica es la misma que para DFR.

## 3.8 DFRA con media y segundo momento: Teorema 5 [D, N] revisado (revisión 4, 033b840)

**Notación.** Sean k̃_c := k_c/E k_c, con k_c(y) = y·1{y > c}, y T(m) := (m²+2m+2)e^{−m}. Para Y ~ Exp(1):
- E[Y k̃_c] = (c²+2c+2)/(1+c);
- E k̃_c² = q(c) := (c²+2c+2)e^{c}/(1+c)².

La familia (1−u)Y + u·k̃_c(Y) tiene media 1 y segundo momento
Q_c(u) = 2 + u·2c²/(1+c) + u²·E(k̃_c − Y)².
Q_c es convexa, con Q_c'(0) ≥ 0, Q_c(0) = 2 y Q_c(1) = q(c), así que es estrictamente creciente en [0,1]. Sea u_c(m₂) ∈ [0,1] la solución de Q_c(u) = m₂ para 2 ≤ m₂ ≤ q(c), que sale de una cuadrática.

Sean s_α := κ/((1−α)(1+y_α)) (el sup del Teorema 4), q_α := q(y_α) y q_β := q(y_β).

**Teorema 5.** Sean 0 < α < β < 1 y m₂ > 2. Sobre las leyes DFRA con media 1 y E X² = m₂:

*(Caso α = 0.)* Con α = 0, s_α = κ y el sup es κ para todo m₂, alcanzado por Exp(1). El inf es el de (b), que no usa α > 0.

- **(a) Sup.**
  - Si m₂ ≤ q_α: **V = κ + u_{y_α}(m₂)·(s_α − κ)**. Lo alcanza sólo la mezcla (1−u)Y + u·k̃_{y_α}(Y): Exp(1) con una cola exponencial corrida desde y_α.
  - Si m₂ ≥ q_α: V = s_α (Teorema 4). Con "=" no se alcanza si m₂ > q_α.
- **(b) Inf.**
  - Si m₂ ≤ q_β: **W = (1 − u_{y_β}(m₂))·κ**. Lo alcanza sólo (1−u)Y + u·k̃_{y_β}(Y).
  - Si m₂ ≥ q_β: W = 0. Se alcanza con un solo rayo k̃_C, con C ≥ y_β tal que q(C) = m₂.

El umbral de anulación es q_β = (y_β²+2y_β+2)/((1−β)(1+y_β)²), menor que el umbral DFR 2/(1−β), como debe ser, porque DFR ⊂ DFRA.

*Prueba (certificado KKT).* Abreviamos a := y_α y b' := y_β. Los extremos dicen cuánto vale RVaR para g = ∫k_c μ(dc). Se tiene
- E k_c = (1+c)e^{−c};
- E[k_c g*] = ∫_c^∞ y g*(y)e^{−y}dy, con derivada −c·g*(c)e^{−c};
- S'(c) = −c e^{−c}/(β−α) en (a, b'), y 0 en el resto.

*Sup.* Sea g* = θ₀y + θ₁k_a, con θ₀ = 1−u > 0 y θ₁ = u/E k_a, y sea ψ(c) := S(c) − λ(1+c)e^{−c} − 2ηE[k_c g*]. Entonces ψ'(c) = c e^{−c}·B(c), con
B(c) = λ + 2ηg*(c) − 1_{(a,b')}(c)/(β−α).

Con η ≥ 0, B es no decreciente en [0, a) y también en [a, ∞), porque en b' salta hacia arriba. Así ψ es cuasi-convexa en [0, a] y en [a, ∞). Si ψ(0) = ψ(a) = 0, entonces ψ ≤ 0 en [0, a], y en [a, ∞) vale ψ ≤ max(ψ(a), lim_{∞} ψ) = 0.

Las dos ecuaciones de contacto son S(0) = S(a) = κ. Con e₁ := 1 − (1+a)e^{−a} > 0 y 2 − T(a) > 0 (porque e^{a} > 1 + a + a²/2), dan:
- λe₁ = −2ηθ₀(2 − T(a));
- κ = 2η[θ₀·a²e^{−a}/e₁ + θ₁T(a)].

El corchete es > 0, así que η > 0.

La suficiencia con unicidad es la de los pasos 8 y 10: RVaR(g) ≤ λ + 2ηE[gg*] ≤ λ + 2ηm₂ = RVaR(g*), con igualdad sólo si g = g*. Además RVaR(g*) = (1−u)κ + u·s_α.

*Inf.* Sea g* = θ₀y + θ₁k_{b'}, y sea ψ₋ := S − λ(1+c)e^{−c} + 2ηE[k_c g*]. Entonces ψ₋' = c e^{−c}B₋, con B₋ = λ − 2ηg* − 1_{(a,b')}/(β−α).

B₋ es no creciente en [0, b'] (en a salta hacia abajo) y en [b', ∞). Así ψ₋ es cuasi-cóncava en cada uno de esos intervalos, y con ψ₋(0) = ψ₋(b') = 0 y límite 0 en ∞ queda ψ₋ ≥ 0.

Los contactos dan:
- λ = 2ηT(b')(θ₀+θ₁)/e₁', con e₁' := (1+b')e^{−b'} < 1;
- κ = 2η[θ₀(T(b')/e₁' − 2) + θ₁T(b')(1/e₁' − 1)].

Como T(b')/e₁' = (b'²+2b'+2)/(1+b') > 2, η > 0. La cadena RVaR(g) ≥ λ − 2ηE[gg*] ≥ λ − 2ηm₂ = RVaR(g*) = (1−u)κ, porque S(b') = 0, termina la prueba.

*Umbrales.*
- Si m₂ ≥ q_α, el maximizador del Teorema 4 es factible.
- Si m₂ ≥ q_β, el rayo k̃_C con q(C) = m₂ tiene RVaR 0. Ese C ≥ y_β existe porque q es continua y estrictamente creciente, con q(c) → ∞. En efecto, (ln q)′ = 1 + (2c+2)/(c²+2c+2) − 2/(1+c) = (c³+3c²+4c)/((c²+2c+2)(1+c)) > 0 para c > 0.
- Si m₂ < q_β, el certificado da W = (1−u)κ > 0. □

**Numérico [N].**
- `experimentos/exp12_dfra_certificado.py` (salida `exp12_salida.txt`) arma el certificado en 1260 casos de sup y 2116 de inf con la cota activa: 25 valores de α × 15 de β × 10 de m₂ entre 2,01 y 200. No hay fallas (η ≥ 0 y el signo en el tercer punto), y en una grilla fina la violación máxima de ψ es 4·10⁻¹⁵.
- exp11 (reducción 1-D) y exp10 (SLSQP sobre 201 rayos) coinciden con estos valores. Por ejemplo, en (0,9; 0,99) con m₂ = 4: sup 5,35839 e inf 2,70784. SLSQP queda a ≤ 4·10⁻³, por la grilla.

**Lectura.** Bajo DFRA, los extremos con varianza son explícitos:
- el peor caso agrega a Exp(1) una cola que arranca justo en VaR_α;
- el mejor caso agrega una que arranca justo en VaR_β.

Los dos regímenes de cada lado tienen forma cerrada, a diferencia de DFR, donde el régimen mixto queda como una ecuación escalar. La razón es que los rayos DFRA tienen salto, y ψ resulta cuasi-convexa en lugar de convexa-cóncava.

## 3.9 Sólo media bajo NWUE, IMRL y DMRL: Teorema 6 [D] revisado (revisión 5, `revision_5.md`, f40dc81); NWU [N, C], refutada en la §3.10

**Notación.** Sean a := y_α, b := y_β y δ := (1−β)(b−a)/(β−α), con δ := 0 si β = 1. Con esto κ = 1 + a − δ.

Sea g el cuantil de la §3.7 (continuo por izquierda, con X =_d g(Y)). Definimos

τ(y) := e^{y} ∫_y^∞ g(z) e^{−z} dz = TVaR_{1−e^{−y}}(X).

- τ(0) = 1, porque la media es 1.
- τ es absolutamente continua, y M(y) := τ(y) − g(y) es su derivada izquierda. Su derivada derecha es τ(y) − g(y+).
- M ≥ 0 (TVaR ≥ VaR), así que τ es no decreciente.
- τ(y) ≤ e^{y}, porque TVaR_u ≤ 1/(1−u) cuando X ≥ 0 y la media es 1.
- **RVaR es lineal en τ y sólo la mira en dos puntos:**

  (β−α) RVaR_{α,β} = e^{−a}τ(a) − e^{−b}τ(b), con e^{−b}τ(b) := 0 si β = 1.

**Lema B (MRL en coordenadas y) [D].** Sean m(t) := E[X−t | X>t] para t ≥ 0 con F̄(t) > 0, y Λ(t) := sup{y : g(y) ≤ t}. Entonces:
- m(t) = τ(Λ(t)) − t, porque {X > t} = {Y > Λ(t)};
- g(Λ(t)) ≤ t ≤ g(Λ(t)+).

En consecuencia:
- **(i) NWUE** (m ≥ 1 = μ en todo t ≥ 0, con átomo en 0 admitido) ⟺ M(s) ≥ 1 para todo s > 0 ⟺ τ(y) − y es no decreciente.
  - (⇒) Sea s > 0. Si g(s) = 0, entonces M(s) = τ(s) ≥ τ(0) = 1. Si g(s) > 0, para t ↑ g(s) vale Λ(t) ↑ y* ≤ s, y m(t) → τ(y*) − g(s) ≤ τ(s) − g(s) = M(s).
  - (⇐) Sea y = Λ(t). Para s > y vale g(s) > t, así que m(t) = τ(y) − t ← τ(s) − t > M(s) ≥ 1 cuando s ↓ y.
- **(ii) DMRL** (m no creciente, con P(X > 0) = 1, la convención de las leyes de vida) ⟺ M es no creciente en (0,∞) ⟺ τ es cóncava.
  - (⇐) Sean t₁ < t₂ e y_i = Λ(t_i). Si y₁ = y₂, m baja con pendiente −1. Si y₁ < y₂, entonces m(t₁) ≥ τ(y₁) − g(y₁+) ≥ M(y₂) ≥ m(t₂).
  - (⇒) Un átomo en x₀ ∈ (0, sup supp) haría saltar a m hacia arriba en x₀, en τ(y₂) − τ(y₁) > 0, donde [y₁, y₂] es el intervalo donde g = x₀. Por lo tanto g no tiene tramos planos salvo en el tope, donde M = 0. Fuera de eso, M(s) = m(g(s)−), que es no creciente.
  - Un átomo en 0 da τ = e^{y} cerca de 0, que no es cóncava. Por eso la convención P(X>0) = 1 queda codificada en la concavidad.
- **(iii) IMRL** (m no decreciente) ⟹ g es continua en (0,∞) con g(0+) = 0, y M es no decreciente.
  - Un hueco del soporte, incluido [0, ess inf), hace bajar a m con pendiente −1.
  - Sin huecos, m(g(y)) = M(y) en los puntos de la imagen de Λ, y en los tramos planos M = τ − x₀ es creciente.
  - En particular M(0+) = 1.

Sobre la convención:
- En DMRL no se admite átomo en 0. Si se admitiera, la clase contendría las leyes {0, 1/p}, y el sup sería la cota trivial 1/(1−α). Por eso la convención importa.
- En NWUE y en IMRL sí se admite átomo en 0, con m(0) = E[X | X > 0]. Es la convención de variable no negativa de Shaked–Shanthikumar, y es la que usan las leyes extremas.
- **(Revisión 5, O3.)** Si en IMRL se exige P(X > 0) = 1, los valores no cambian, pero el sup con κ > 1 y el inf 0 se aproximan sin alcanzarse, igual que para DFR en el Teorema 1.

**Teorema 6.** Sea 0 ≤ α < β ≤ 1, con media 1.

**(a) NWUE.** sup RVaR_{α,β} = 1/(1−α) − δ = κ + (e^{a} − 1 − a).
- Lo alcanza αδ₀ + (1−α)·ley(α/(1−α) + E), con E ~ Exp(1): átomo α en 0, un hueco, y después una exponencial corrida. En esa ley m vale 1 a la derecha del hueco y 1/(1−α) − t ≥ 1 dentro del hueco.
- Con β < 1 y α > 0 no es la única ley óptima: más allá de y_β, cualquier continuación con M ≥ 1 y g no decreciente sirve.
- inf = 0 si β < 1, por la misma ley con β en lugar de α. inf = 1 + a si β = 1 (Exp(1)).
- *Prueba.* τ(b) − τ(a) ≥ b − a por (i), y τ(a) ≤ e^{a}. Entonces

  (β−α)RVaR = (e^{−a} − e^{−b})τ(a) − e^{−b}(τ(b) − τ(a)) ≤ (β−α)e^{a} − (1−β)(b−a).

  Hay igualdad si y sólo si g = 0 en (0, a] y M = 1 en (a, b).
  - Si se exige densidad, el sup se aproxima pero no se alcanza: el átomo en 0 se reemplaza por F̄(t) = 1 − αt/ε en [0, ε], que cumple m ≥ 1.
  - Para el inf con β = 1: τ(a) ≥ 1 + a. Es la conocida NWUE ⇒ X ≥_cx Exp(1). □

**(b) IMRL.** sup RVaR_{α,β} = κ si κ ≤ 1, y = e^{κ−1} si κ ≥ 1. **Es el mismo valor que para DFR (Teorema 1), con la misma ley extrema**, que es DFR ⊂ IMRL. Esa ley tiene un átomo en 0, y con ese átomo m es constante. inf = 0 si β < 1, e inf = 1 + a si β = 1. Con P(X>0) = 1, el sup con κ > 1 y el inf 0 no se alcanzan (ver la convención arriba).
- *Prueba.* Sea W := M(a) ∈ [1, e^{a}]. Por (iii), M es no decreciente con M(0+) = 1, y además M ≤ τ ≤ e^{y}. Entonces:
  - ∫_0^a M ≤ ∫_0^a min(W, e^{y}) dy = W(1 + a − ln W) − 1;
  - ∫_a^b M ≥ (b−a)W.
- Por lo tanto RVaR ≤ 1 + [W(1 + a − ln W) − 1] − δW = W(κ − ln W).
- El máximo en W ∈ [1, e^{a}] está en W = max(1, e^{κ−1}), porque κ − 1 ≤ a. Es exactamente la función e^{c}(κ − c) del Teorema 1 con W = e^{c}. □

**(c) DMRL** (con P(X>0) = 1). Por (ii), la clase es {τ cóncava, no decreciente, τ(0) = 1, τ'(0+) ≤ 1}.
- **Cono.** τ' = ∫ 1{y < c} ν(dc), con ν una probabilidad en [0, ∞] y ν({0}) = 1 − τ'(0+) = g(0+). Entonces τ = ∫ τ_c ν(dc), con **rayos τ_c = 1 + min(y, c)**. Los extremos son τ₀ ≡ 1, que es δ₁, y c = ∞, que da τ = 1 + y, o sea Exp(1).
- **Ley del rayo L_c:** g_c(y) = y si y < c, y g_c(y) = 1 + c si y > c. Es decir, la exponencial truncada en c, con la masa e^{−c} restante puesta en c + 1. En L_c, m ≡ 1 en [0, c) y m = c + 1 − t después.
- **Valores:** RVaR(L_c) = 1 + c si c ≤ a. Si a ≤ c ≤ b, vale [e^{−a}(1+a) − e^{−b}(1+c)]/(β−α), que es estrictamente decreciente si β < 1. Si c ≥ b, vale κ.
- Por lo tanto:
  - **sup RVaR_{α,β} = 1 + y_α = TVaR_α(Exp(1)).** Si β < 1, lo alcanza **sólo** L_{y_α}. Esa ley tiene cuantil constante 1 + y_α en (α, 1).
  - **inf RVaR_{α,β} = min(1, κ)**, alcanzado por δ₁ o por Exp(1).
  - Con β = 1, el sup es 1 + a y el inf es 1.
- Recíprocamente, τ cóncava con esas condiciones da g = τ − τ'₋, que es no decreciente, ≥ 0 y tiene e^{−y}τ → 0. Por lo tanto es una ley DMRL con media 1. □

**Observación (NBUE).** NBUE ⟺ M ≤ 1, con la misma prueba que (i). Entonces RVaR ≤ TVaR_α = τ(a) ≤ 1 + a, y el sup sobre NBUE es el mismo que sobre DMRL. El inf NBUE no está hecho.

**NWU (Λ subaditiva).** Si g es superaditiva, la ley es NWU [D]: si y > Λ(x₁) + Λ(x₂), se parte y = y₁ + y₂ con g(y_i) > x_i. **Recíproca [D]** (revisión 5, O1): si Λ es subaditiva, g(y) = inf{x : Λ(x) ≥ y} es superaditiva.
  - Sea x < g(y₁) + g(y₂). Se parte x = x₁ + x₂ con x_i < g(y_i), y entonces Λ(x_i) < y_i.
  - Por subaditividad, Λ(x) ≤ Λ(x₁) + Λ(x₂) < y₁ + y₂, así que x < g(y₁+y₂). Esto usa que Λ es continua por derecha, de modo que Λ(g(y)) ≥ y.
  - Por lo tanto **NWU ⟺ g superaditiva**, y el LP recorre la clase correcta, salvo por la grilla.

Las g superaditivas no forman un cono con rayos simples: los rayos DFRA y·1{y>c} y los DFR sí están adentro, pero el extremo NWUE no, porque viola NWU. Por las inclusiones, sup_DFRA ≤ sup_NWU ≤ sup_NWUE. Los LP sobre g superaditiva están en `exp13` (salida en `exp13_salida.txt`); ver abajo.

**Controles numéricos [N]** (`experimentos/exp13_nwue_dmrl.py`, `exp13_salida.txt`; `exp13b_imrl_continuo.py`, `exp13b_salida.txt`):
- **NWUE.** Un LP independiente en el dominio t usa leyes en una grilla de paso 0,05 más una cola xmax + Exp(1), sin la cola ninguna ley de soporte acotado es NWUE. La restricción es π(x_{k+1}) ≥ F̄(x_k), y el RVaR se calcula como H(α) − H(β), con un barrido en t. En 6 pares da entre 0,6 y 1,8·10⁻² por debajo de la forma cerrada, por la grilla. **La estructura óptima es la predicha:** un átomo de masa exactamente α en 0 y la cola arrancando en α/(1−α).
- **IMRL.** Las leyes continuas generadas desde M (ln M con pendiente en [0,1] por tramos), con el RVaR integrado directamente desde g, nunca superan la cota. El exceso máximo es −2,8·10⁻⁴, es decir, casi alcanzada.
  - La parte (2) de exp13 usaba leyes discretas equiprobables. Esas leyes tienen huecos y átomos, así que no son DMRL ni IMRL, y las "violaciones" que reporta son artefactos de ese diseño. Las cotas DMRL igual se cumplieron allí, con exceso ≤ −3,6·10⁻³.
- **NWU [N, C].** Un LP sobre g superaditiva, con g lineal a trozos en una grilla de paso 0,06 hasta y = 12 y cola lineal, en 4 pares:
  - en (0,5; 0,9), (0,3; 0,7) y (0,1; 0,5), el óptimo es **el rayo DFRA k_{y_α}** (g = 0 hasta ≈ y_α, después g/y constante), con valor a ≤ 10⁻² por debajo de sup_DFRA, por la grilla;
  - en (0,9; 0,99), el LP da 9,2300, contra 9,2253 de DFRA, con un g en escalera. Ese valor está **por encima** de sup_DFRA. No es un contraejemplo: el LP en la grilla relaja la superaditividad (la interpolación lineal de una g superaditiva en la grilla no es superaditiva), y la diferencia (5·10⁻³) es del orden de ese error. **Pero en ese par el LP tampoco apoya la conjetura.**
  - **Conjetura [C]: sup_NWU RVaR = sup_DFRA RVaR = κ/((1−α)(1+y_α)).** No está probada, y el caso (0,9; 0,99) necesita un LP más fino.
  - **Actualización (2026-12-03, §3.10): la conjetura es falsa.** La ley geométrica la refuta en forma exacta cuando δ > (1−α)(1+y_α) (lo que fuerza b < 2a), y una familia rampa–meseta la refuta en (0,9; 0,99), con 9,2646 > 9,2253.

## 3.10 NWU con sólo la media: la conjetura sup_NWU = sup_DFRA es falsa [D] revisado (revisión 6), sup exacto abierto [N, C] (2026-12-03)

Notación de la §3.9: X = g(Y), Y ~ Exp(1), a = y_α, b = y_β, q = e^{−a} = 1 − α, y NWU ⟺ g superaditiva (no decreciente, g(0) = 0). Como en DFRA y NWUE, se admite átomo en 0 (la ley extrema de DFRA ya lo tiene).

**Proposición 7 (la ley geométrica) [D].** Sea K con P(K ≥ k) = q^k, k = 0, 1, 2, … (geométrica en {0, 1, …}), y X = K(1−q)/q, de media 1.
- X es NWU: F̄(x) = P(K > x) = q^{⌊x⌋+1} en la escala de K, y ⌊x+y⌋ + 1 ≤ ⌊x⌋ + ⌊y⌋ + 2, así que F̄(x+y) ≥ F̄(x)F̄(y). (Equivale a g(y) = (α/(1−α))⌊y/a⌋, que es superaditiva; la escala no cambia nada.) No es DFRA: Λ salta hacia arriba en x = s = α/(1−α), de a a 2a, y la §3.7 prohíbe saltos de Λ en x > 0 (equivalentemente, por el Lema A, g(y)/y = s/y decrece en [a, 2a)). (La versión anterior daba como motivo Λ(x)/x → ∞ en 0⁺, que no distingue nada: la ley extrema de DFRA también lo cumple. Corregido en la revisión 6, O1.)
- Si β ≤ 1 − (1−α)², o sea b ≤ 2a, el cuantil de K vale 1 en todo u ∈ (α, β), así que **RVaR_{α,β}(X) = α/(1−α)**.
- Comparado con sup_DFRA = κ/((1−α)(1+a)), con κ = 1 + a − δ: **α/(1−α) > sup_DFRA ⟺ δ > (1−α)(1+y_α)**. Esta condición ya fuerza b < 2a: en b = 2a vale δ = (1−α)a/α < (1−α)(1+a), porque a < α/(1−α), y δ decrece en β (revisión 6, O2). Por ejemplo:

| (α, β) | sup_DFRA | geométrica α/(1−α) | sup_NWUE = 1/(1−α) − δ |
|---|---|---|---|
| (0,8; 0,9) | 3,6718 | 4 | 4,3069 |
| (0,9; 0,95) | 7,9012 | 9 | 9,3069 |
| (0,95; 0,99) | 17,9861 | 19 | 19,5976 |
| (0,99; 0,999) | 95,4356 | 99 | 99,7442 |

Así que **sup_NWU > sup_DFRA** en esos pares, y la Conjetura [C] de la §3.9 es falsa. La conclusión no depende de la convención del átomo en 0: el valor también se aproxima con leyes NWU con densidad y P(X > 0) = 1. Por ejemplo, g_ε = s⌊y/a⌋ + εy es superaditiva (suma de una superaditiva y una lineal) y con ε = 10⁻⁴ da 8,99936 en (0,9; 0,95); la familia de abajo con c = 0 más εy también tiende a 9 (revisión 6, chequeos G8 y G8′). Lo único que cambia es que el valor ya no se alcanza.

El LP viejo de exp13 no lo veía sobre todo porque ninguno de sus 4 pares, (0,5; 0,9), (0,9; 0,99), (0,3; 0,7) y (0,1; 0,5), tiene b < 2a, así que en ninguno la geométrica supera a DFRA. Además, su g lineal a trozos con paso 0,06 sólo aproxima escalones con rampas empinadas (revisión 6, O3).

**Familia rampa–meseta [D para la cota inferior].** Hay pares con δ ≤ (1−α)(1+y_α) donde la geométrica no alcanza pero igual se supera a DFRA (la tabla incluye (0,7; 0,9), con b/a = 1,91). El LP de exp14 sugirió esta familia (λ = 1 por homogeneidad): ψ(y) = min(c + y − a, c + t) para y ≥ a, y g(y) = max_{1≤j≤y/a} j ψ(y/j), con g = 0 en [0, a).
- g es superaditiva. ψ es cóncava y no decreciente en [a, ∞), así que por Jensen jψ(y/j) es el máximo de Σψ(y_i) sobre las particiones de y en j trozos ≥ a: los trozos iguales son óptimos. Entonces g es el sup de Σψ(y_i) sobre las particiones de y en trozos ≥ a (los trozos < a no aportan, porque conviene fundirlos). Si y₁ se parte en j₁ trozos ≥ a y y₂ en j₂ trozos, y₁+y₂ queda partido en j₁+j₂ trozos, y eso da g(y₁+y₂) ≥ g(y₁) + g(y₂). Es no decreciente.
- t → 0 da la geométrica, y c = a con t → ∞ da el rayo DFRA k_a (control en exp14b: reproduce sup_DFRA con 8 cifras).
- `exp14b` optimiza (c, t) e integra en forma exacta por tramos (g es lineal entre los quiebres ja, j(a+t) y los cruces jV = i(c−a) + y), con mpmath a 30 dígitos y con una cota rigurosa de la cola (g(y) ≤ (y/a)V). `exp14c` lo controla con scipy.quad directo, con superaditividad en 2·10⁵ pares al azar (mínimo −7·10⁻¹⁵) y con Monte Carlo.

| (α, β) | b/a | sup_DFRA | familia (cota inferior) | óptimo (c/a, t/a) |
|---|---|---|---|---|
| (0,9; 0,99) | 2 | 9,225326 | **9,264640** | (0,4611; 0,5732) |
| (0,8; 0,96) | 2 | 4,229030 | **4,244341** | (0,6105; 0,7228) |
| (0,7; 0,9) | 1,91 | 2,502552 | **2,512385** | (0,6612; 0,7044) |
| (0,5; 0,75) | 2 | 1,181232 | 1,181232 (= DFRA) | rayo DFRA |
| (0,5; 0,9) | 3,32 | 1,524720 | 1,524720 (= DFRA) | rayo DFRA |
| (0,3; 0,7) | 3,38 | 0,759421 | 0,759421 (= DFRA) | rayo DFRA |
| (0,9; 0,999) | 3 | 9,859150 | 9,859150 (= DFRA) | rayo DFRA |

En (0,9; 0,99), el par que había quedado dudoso en la §3.9, **NWU supera a DFRA**: la ley de la familia con c = 1,06177103 y t = 1,31986643 tiene RVaR = 9,264640 > 9,225326. Esa ley es NWU por construcción, y el valor es un cálculo exacto por tramos (cota inferior rigurosa, salvo el redondeo de mpmath a 30 dígitos). El exceso de 5·10⁻³ que daba exp13 era real, y el verdadero es de al menos 3,9·10⁻².

**Cotas superiores por LP [N]** (`exp14`). Dos LP en la grilla h = a/N:
- (U) relajación válida: con L_i = g(ih), L es superaditiva en la grilla, g ≤ L_{i+1} en la celda i para el RVaR y g ≥ L_i para la media. Da una cota superior de sup_NWU (salvo la tolerancia de HiGHS).
- (F) funciones escalonadas G_i en [ih, (i+1)h). Son superaditivas si y sólo si G es superaditiva en la grilla y no decreciente. Se extienden con la envolvente superaditiva mínima, con la cola acotada por G_n ≤ s·n. Da leyes NWU concretas, o sea, cotas inferiores.

| (α, β) | N | inferior (F) | superior (U) |
|---|---|---|---|
| (0,9; 0,99) | 20 / 40 / 60 | 9,2443 / 9,2544 / 9,2577 | 10,421 / 9,825 / 9,635 |
| (0,9; 0,95) | 20 / 40 / 60 | 9,0000 / 9,0000 / 9,0000 | 10,221 / 9,593 / 9,392 |
| (0,5; 0,9) | 10 / 20 | 1,5150 / 1,5199 | 1,645 / 1,584 |

La cota superior baja como O(h) y no cierra todavía. Lo que muestra:
- en (0,9; 0,99) el sup está en [9,2646; 9,635] (y por debajo de sup_NWUE = 9,7442);
- en (0,9; 0,95) está en [9; 9,307], porque sup_NWUE = 9,3069 es mejor cota que el LP;
- en (0,5; 0,9) el LP es compatible con sup_NWU = sup_DFRA.
El óptimo del LP (F) en (0,9; 0,99) tiene exactamente la forma rampa–meseta (exp14_G_*.npy): 0 hasta a, rampa de pendiente constante, meseta hasta 2a + h y la envolvente después.

**Conjeturas [C] (sin probar):**
- (C1) Si δ ≥ (1−α)(1+y_α), sup_NWU = α/(1−α), alcanzado por la geométrica. (La versión original agregaba "b ≤ 2a", que sobra: la condición sobre δ ya lo fuerza, O2.) **Actualización: C1 es falsa tal como está enunciada; la condición correcta es β ≤ β* (Teorema 8, §3.11, sin revisión).** Apoyo: el óptimo de la familia es t → 0 en los 4 pares de ese tipo, y en (0,9; 0,95) el LP superior baja hacia 9.
- (C2) En general, sup_NWU es el máximo sobre la familia rampa–meseta, y vale sup_DFRA cuando b/a es grande (por ejemplo, b ≥ 3a en los pares probados).
Ninguna de las dos está probada. Una prueba necesita una cota superior que use la superaditividad entre bloques [ka, (k+1)a), algo que la relajación por grilla sólo ve en el límite.

## 3.11 NWU: el régimen de la geométrica, Teorema 8 [D] revisado (revisión 7) (2026-12-03)

Notación de la §3.10: q = 1 − α, r = 1 − β, a = y_α, b = y_β, X = g(Y) con g no decreciente y superaditiva, g(0) = 0, E g(Y) = 1, y se admite átomo en 0. Se quiere el sup de N(g)/M(g), con N(g) = ∫_a^b g e^{−y} dy/(β−α) y M(g) = ∫_0^∞ g e^{−y} dy.

**Teorema 8.** Sea β* = α + α²(1−α)/(2−α).
- (a) Si β ≤ β*, entonces sup_NWU RVaR_{α,β} = α/(1−α), y lo alcanza la ley geométrica X = K(1−q)/q, con P(K ≥ k) = q^k.
- (b) Si β > β*, entonces sup_NWU RVaR_{α,β} > α/(1−α).

Equivalencias: β ≤ β* ⟺ (q − r)(1+q) ≤ q(1−q)². Además 1 − β* = q²(2+α)/(2−α) > q², así que en (a) vale b < 2a y la geométrica da α/(1−α) (Proposición 7).

**La conjetura C1 de la §3.10 es falsa tal como estaba enunciada.** La condición correcta es β ≤ β*, y no δ ≥ (1−α)(1+y_α). Por ejemplo, en (0,9; 0,98) vale δ > (1−α)(1+y_α), pero β = 0,98 > β* = 0,97364, y la familia rampa–meseta da 9,0306 > 9 (`exp17b` y exp14b). En (0,75; 0,9) da 3,0544 > 3.

### Prueba de (a): un certificado dual explícito

*Paso 1 (dualidad elemental).* Si g ≥ 0 es no decreciente con g(0) = 0, también vale g(0+) = 0: con L = g(0+), la superaditividad g(2y) ≥ 2g(y) da L ≥ 2L, así que L = 0 (revisión 7, R1). Entonces g(y) = ∫_{(0,∞)} 1{y ≥ t} dg(t) (versión continua por derecha; con la otra versión se usa 1{y > t} y todo sigue igual, porque C tiene límites laterales y se controla por los dos lados). Sea ν ≥ 0 una medida finita sobre pares (k, s), con k ≥ 2 entero y s > 0. La superaditividad iterada da g(ks) ≥ k g(s). Por Fubini:
- V·M(g) − N(g) = ∫ (V e^{−t} − W(t)) dg(t), con W(t) = ∫_t^∞ e^{−y} 1[a,b)(y) dy/(β−α);
- ∫ Φ(t) dg(t) = ∫ν [k g(s) − g(ks)] ≤ 0, con Φ(t) = ∫ν(dk,ds) [k·1{s ≥ t} − 1{ks ≥ t}].
Entonces V·M(g) − N(g) = ∫ C dg − ∫ Φ dg ≥ ∫ C dg, con C(t) = V e^{−t} − W(t) + Φ(t). Si C ≥ 0 en (0, ∞), N ≤ V·M. (La integrabilidad vale: en el Paso 2, ∫ν g(ks) = Σ_k w_k E[g(ka+Z)] ≤ const·M(g).)

*Paso 2 (la medida).* V = (1−q)/q. ν pone masa w_k = (1−q)² q^{k−1} en k-tuplas iguales de s_k = a + Z/k, con Z ~ Exp(1) condicionada a Z < a, para k ≥ 2. Es decir: el k-ésimo término usa g(ka + Z) ≥ k·g(a + Z/k). La masa total es (1−q)q.

*Paso 3 (C en cada tramo).* Con P_Z(z) := P(Z ≥ z) = (e^{−z} − q)_+/(1−q) para z ≥ 0, y P_Z = 1 para z ≤ 0:
- t ≤ a: Φ(t) = Σ_k w_k (k − 1) = q, W(t) = 1, y C(t) = V e^{−t} − 1 + q ≥ Vq − 1 + q = 0.
- t = a + x, 0 < x ≤ a: todas las tuplas tienen ks ≥ 2a ≥ t, así que
  Φ = (1−q) Σ_{k≥2} k q^{k−1} (e^{−kx} − q)_+ − (1−q)q,  y  C(a+x) = H(x),
  H(x) = (1−q) Σ_{k≥2} k q^{k−1}(e^{−kx} − q)_+ − (1−q)q − (q e^{−x} − r)_+/(q−r) + (1−q)e^{−x}.
- t = ja + z, j ≥ 2, 0 < z ≤ a: s_k < 2a < t, y ks_k ≥ t ⟺ (k ≥ j+1, o k = j y Z ≥ z). Entonces
  C = V q^j e^{−z} − (1−q)q^j − (1−q)² q^{j−1} (e^{−z} − q)/(1−q) = 0, **exactamente**.

*Paso 4 (H ≥ 0).*
- En x ∈ (b−a, a], el término con W es 0. La suma es ≥ 0, así que H ≥ (1−q)(e^{−x} − q) ≥ 0.
- En x ∈ (0, b−a], como (v)_+ ≥ v, H(x) ≥ H_F(x), donde H_F se obtiene sumando sin la parte positiva. Con u = e^{−x} ∈ [r/q, 1), y usando Σ_{k≥1} k q^{k−1} u^k = u/(1−qu)²:
  H_F(u) = (1−q) u/(1−qu)² − q/(1−q) − (qu − r)/(q − r).
- u ↦ u/(1−qu)² es convexa en [0,1] (su derivada es (1+qu)/(1−qu)³, creciente), y lo demás es afín, así que H_F es convexa. Además H_F(1) = (1−q)/(1−q)² − q/(1−q) − 1 = 1/(1−q) − q/(1−q) − 1 = 0.
- Una función convexa que se anula en 1 es ≥ 0 en [r/q, 1] si H_F′(1) ≤ 0, y
  H_F′(1) = (1+q)/(1−q)² − q/(q−r) ≤ 0 ⟺ (q − r)(1+q) ≤ q(1−q)² ⟺ β ≤ β*.
- Entonces C ≥ 0 en todo (0, ∞), y N(g) ≤ V M(g). Como la geométrica da RVaR = V (Proposición 7, b < 2a), el sup es V = α/(1−α). □

*Observaciones.*
- (i) C = 0 en todo t ≥ 2a y en t = a: es la holgura complementaria con la escalera g = ⌊y/a⌋.
- (ii) La medida ν es la descomposición del bloque: la k-tupla suma ka + Z, con ka + Z ~ Y | {K = k}. Las tuplas son aditivas para la escalera: k(a + Z/k) = ka + Z < (k+1)a.
- (iii) Si se exige P(X > 0) = 1, el sup es el mismo (se acerca con ε·Y + (1−ε)·geométrica, que sigue siendo NWU porque la suma de superaditivas lo es), pero no se alcanza. La aproximación sin átomo y con densidad está verificada en la revisión 6 (chequeos G8 y G8′).
- (iv) La prueba sólo usa g(ks) ≥ k·g(s) en tuplas iguales. Por eso la cota N ≤ V·M vale en la clase más grande de las g no decrecientes, con g(0+) = 0, que cumplen g(kx) ≥ k·g(x) para todo k ≥ 2 entero; la geométrica sigue dando la igualdad (revisión 7, R2).

### Prueba de (b): una perturbación de la escalera

Si b > 2a, la geométrica ya da más que α/(1−α): con probabilidad q² vale K ≥ 2, así que su VaR vale 2(1−q)/q en (1 − q², β). Queda el caso b ≤ 2a, y ahí sirve t ≤ b − a. Con c = 1 en la familia rampa–meseta de la §3.10 (pendiente 1, meseta en 1 + t), el miembro g_t es superaditivo, y en los bloques k ≤ 1/t + 1 vale g_t(ka + z) = k + min(z, kt): el término j = k del máximo es ése, y los j < k valen a lo sumo (k−1)(1+t) ≤ k. Los bloques con k > 1/t pesan O(q^{1/t}/t). Con N₀ = q − r y M₀ = q/(1−q), si t ≤ b − a:
- N(g_t)(β−α) = (q − r) + q[(1 − e^{−t}) − t r/q] = (q − r) + t(q − r) − q t²/2 + O(t³);
- M(g_t) = Σ_k q^k [k(1−q) + (1 − e^{−kt}) − kt q] + O(q^{1/t}) = M₀ + t q/(1−q) − (t²/2) q(1+q)/(1−q)³ + O(t³).
Normalizados, N(g_t)(β−α)/(q−r) = 1 + t − A t² + O(t³) y M(g_t)/M₀ = 1 + t − B t² + O(t³), con A = q/(2(q−r)) y B = (1+q)/(2(1−q)²). Tienen el mismo término lineal 1 + t, así que el cociente es 1 + (B − A)t² + O(t³) (revisión 7, R3), y queda
  RVaR(g_t) − α/(1−α) = (t²/2)·[(q − r)(1+q)/(1−q)² − q] / ((q − r)M₀) + O(t³),
que es > 0 para t chico exactamente cuando β > β*. □

### Controles [N]
- `exp16_dual_tuplas.py`: LP dual con k-tuplas iguales en una grilla de u. Da cotas superiores rigurosas para (0,9; 0,95): 9,0324, 9,0131 y 9,0044 con U = 40, 100 y 300. Tiende a 9 y sugirió la medida del Paso 2.
- `exp17_certificado_C1.py`: min H en una red. Vale (≥ 0) en los pares con β ≤ β* y falla en los otros.
- `exp17b_umbral.py` (salida `exp17b_salida.txt`): bisección en β, con α = 0,9, 0,8 y 0,95. El certificado deja de valer y la familia empieza a superar a la geométrica en el mismo β, que coincide con β* con 5 cifras: 0,973641 frente a 0,9736364 (α = 0,9), 0,906676 frente a 0,9066667 (α = 0,8) y 0,992978 frente a 0,9929762 (α = 0,95).
- `exp18_teorema_nwu.py` (40 dígitos; salidas `exp18_salida.txt` y `exp18b_salida.txt`): en 14 pares, min H y min H_F son ≥ 0 si y sólo si β ≤ β* (por ejemplo, 2,6·10⁻⁷ en (0,9; 0,9736) y −1,2·10⁻⁶ en (0,9; 0,9737)); H − H_F ≥ 0; C(t), calculado directamente desde ν en (0, 6a], es ≥ −5·10⁻³⁴ cuando vale la condición, y |C| ≤ 10⁻³⁵ en t ≥ 2a. El desarrollo de (b) coincide con el cociente exacto: con t = 0,001, en (0,9; 0,98) da 4,846·10⁻⁷ frente a 4,861·10⁻⁷ predicho.

### Lo que queda abierto en NWU
- El Teorema 8 cierra el intervalo de la §3.10 en (0,9; 0,95): ahí β = 0,95 ≤ β* = 0,97364, así que el sup es exactamente 9 (antes [9; 9,307]).
- Para β > β*, el sup exacto. La conjetura C2 de la §3.10 (máximo de la familia rampa–meseta) sigue en pie, sin prueba.
- En el límite β → β*⁺ el óptimo de la familia tiende a la escalera (t → 0).

## 3.12 NWUE y DMRL con media y segundo momento: Teorema 9 [D, N] sin revisión (2026-12-03)

**Notación.** Como en la §3.9: a = y_α, b = y_β, δ = (1−β)(b−a)/(β−α), κ = 1 + a − δ, y además c_b := e^{−b}/(β−α) = (1−β)/(β−α) (c_b := 0 si β = 1) y s := m₂ − 1. Usamos τ(y) = TVaR_{1−e^{−y}}(X) y M = τ′ (derivada izquierda; M(y) = τ(y) − g(y)).

**Lema C (RVaR y segundo momento en M) [D].** Para X ≥ 0 con media 1 y E X² < ∞:
- RVaR_{α,β} = 1 + ∫ w M dy, con w = 1 en [0,a), w = −c_b en [a,b) y w = 0 en [b,∞). (De la §3.9: (β−α)RVaR = e^{−a}τ(a) − e^{−b}τ(b), τ = 1 + ∫M, y e^{−a} − e^{−b} = β − α.)
- **E X² = 1 + ∫₀^∞ M(y)² e^{−y} dy.** Prueba: g = τ − M en casi todo punto y d(τ²e^{−y}) = (2τM − τ²)e^{−y}dy, así que ∫₀^Y g²e^{−y} = 1 − τ(Y)²e^{−Y} + ∫₀^Y M²e^{−y}. Además τ(Y)²e^{−Y} = P(X > q)·E[X | X > q]² ≤ E[X²; X > q] → 0 (Cauchy–Schwarz). □

**Las clases en M** (Lema B de la §3.9 y g = τ − M):
- g no decreciente ⟺ dM ≤ M dy como medidas ⟺ φ := M e^{−y} no creciente (M es BV, diferencia de monótonas). g(0+) ≥ 0 ⟺ M(0+) ≤ 1.
- **NWUE** ⟺ M ≥ 1. En φ: φ no creciente, e^{−y} ≤ φ ≤ 1. (Átomo en 0 admitido, como en el Teorema 6.)
- **DMRL** ⟺ M no creciente con 0 ≤ M ≤ 1 (con P(X>0) = 1, como en el Teorema 6).
- Recíprocamente, toda M así con ∫M²e^{−y} < ∞ da una ley de la clase con media 1: τ = 1 + ∫M cumple τ(y) ≤ 1 + C e^{y/2}, así que e^{−y}τ → 0.
- En particular NWUE ⇒ m₂ ≥ 2 y DMRL ⇒ m₂ ≤ 2 (M ≥ 1, resp. M ≤ 1), con igualdad sólo en Exp(1).

En las dos clases el problema es: optimizar una funcional lineal en M sobre un convexo, con la restricción cuadrática ∫M²e^{−y} = s.

**Teorema 9.** Sean 0 < α < β ≤ 1 y media 1.

**(a) NWUE, sup** (m₂ ≥ 2). Sea r := √(e^{a}(m₂ − 2)).
- Si m₂ ≤ e^{a} + e^{−a}: **sup RVaR = κ + r − ln(1 + r)**, alcanzado sólo por M* = 1 en [0,c), e^{y−c} en [c,a), 1 después, con c = a − ln(1+r). La ley: X = E si E < c; X = c si c ≤ E < a; X = E + r − ln(1+r) si E ≥ a (E ~ Exp(1)). Es decir, Exp(1) truncada, un átomo en c de masa e^{−a}r, y una exponencial corrida.
- Si m₂ ≥ e^{a} + e^{−a}: sup = 1/(1−α) − δ (el del Teorema 6(a), r = e^{a} − 1, c = 0). Con "= m₂" se alcanza subiendo M después de b (después de a si β = 1), lo que no cambia RVaR.

**(b) NWUE, inf** (m₂ ≥ 2, β < 1). Sea r_b := √(e^{b}(m₂ − 2)) y c := b − ln(1 + r_b).
- Si m₂ ≥ e^{b} + e^{−b}: inf = 0 (el del Teorema 6(a)).
- Si no, y c ≤ a (es decir r_b ≥ e^{b−a} − 1): **inf RVaR = c = b − ln(1 + r_b)**.
- Si no (c ≥ a): **inf RVaR = κ − c_b (r_b − ln(1 + r_b))**.
- El minimizador es único: la misma forma que en (a) con b en lugar de a (M* = 1 en [0,c), e^{y−c} en [c,b), 1 después).
- Con β = 1: inf = κ = 1 + a para todo m₂ ≥ 2 (NWUE ⇒ X ≥_cx Exp(1)).

**(c) DMRL, sup** (1 ≤ m₂ ≤ 2).
- Si m₂ ≤ 1 + α: **sup RVaR = 1 + a√((m₂ − 1)/α)**, alcanzado sólo por M = K·1{y<a}, K = √((m₂−1)/α): X = (1 − K) + K·L_a, con L_a el rayo DMRL de la §3.9 (en el sentido de los cuantiles).
- Si 1 + α ≤ m₂ ≤ 2 y β < 1: con L := b − a y ε := e^{a}(2 − m₂) ∈ [0, 1],
  **sup RVaR = 1 + a − c_b · min_{0 ≤ d ≤ D} [d + (L − d)√(1 − εe^{d})]**, D := min(L, ln(1/ε)).
  Lo alcanza M = 1 en [0, a+d*), n = √(1 − εe^{d*}) después: X = E si E < a + d*, X = a + d* + (1 − n) + n(E − a − d*) si no. El mínimo puede estar en el interior (exp20), así que es una ecuación escalar, como el régimen mixto del Teorema 2.
- Con β = 1: sup = 1 + a para m₂ ≥ 1 + α.

**(d) DMRL, inf** (1 ≤ m₂ ≤ 2, β < 1).
- Si κ ≤ 1: **inf RVaR = 1 − √(s/β)(1 − κ)** si s ≤ β, y **= κ** si s ≥ β. El minimizador para s ≤ β es M = K·1{y<b}, K = √(s/β): X = (1 − K) + K·L_b.
- Si κ ≥ 1, con k := κ − 1 ∈ [0, a]:
  **inf RVaR = 1 + min_{0 ≤ t ≤ T} [t + (k − t)√(1 − (1 − s)e^{t})]**, T := min(k, −ln(1 − s)) (T := k si s = 1).
  Lo alcanza M = 1 en [0,t*), μ = √(1 − (1−s)e^{t*}) después: X = E si E < t*, X = t* + (1 − μ) + μ(E − t*) si no. Casos extremos: t* = 0 da X = (1 − √s) + √s·E, con valor 1 + k√s; μ = 0 da la exponencial truncada en t* = −ln(1−s), con valor 1 + t*.
- Es la misma función que en (c), con (ε, L) ↦ (1 − s, k).

### Pruebas

*Convexidad.* En (a), (b) y en (d) con κ ≤ 1, el conjunto factible en φ (o en M) es convexo y la funcional es lineal, así que basta un certificado de Lagrange: si φ* es factible con Q(φ*) = s y minimiza L(φ) = ±∫w e^{y}φ + (μ/2)∫φ²e^{y} (μ > 0) sobre el convexo sin la restricción cuadrática, entonces es óptimo para "Q ≤ s", y por lo tanto para "Q = s". La condición de primer orden es ∫G(φ − φ*) ≥ 0 para todo φ factible, con G la derivada de L. L es estrictamente convexa, así que el óptimo es único.

*Bloques.* Para un tramo [u,v) donde φ* es constante, las perturbaciones h = φ − φ* son no crecientes en [u,v). Escribiendo h(y) = h(v−) + ℓ((y,v)) con ℓ ≥ 0, ∫_u^v G h = h(v−)∫_u^v G + ∫ℓ(dt)∫_u^t G. Alcanza entonces ∫_u^v G = 0 y ∫_u^t G ≥ 0 para t ∈ [u,v]. Donde φ* está en la cota inferior (h ≥ 0) alcanza G ≥ 0.

*(a).* Minimizamos −∫we^{y}φ + (μ/2)∫φ²e^{y}, con μ = e^{c}. Entonces G = e^{y}(−w + μφ*):
- [0,c): φ* = e^{−y} (cota), G = e^{c} − e^{y} ≥ 0;
- [c,a): G = e^{y}(−1 + e^{c}e^{−c}) = 0;
- [a,b): φ* = e^{−y}, G = c_b e^{y} + e^{c} > 0; [b,∞): G = e^{c} > 0.
Valor: 1 + ∫_0^a M* − c_b(b−a) = c + e^{a−c} − δ. Segundo momento: 1 + (1 − e^{−c}) + e^{−2c}(e^{a} − e^{c}) + e^{−a} = 2 + e^{−a}r² con e^{a−c} = 1 + r. □

*(b).* Minimizamos ∫we^{y}φ + (μ/2)∫φ²e^{y}; φ* = e^{−min(y,c)} en [0,b), e^{−y} después. G = e^{y}(w + μφ*).
- c ≤ a: en [0,c), G = e^{y} + μ > 0 (cota). Bloque [c,b): μ se elige con ∫_c^b G = 0, es decir μe^{−c}(e^{b} − e^{c}) = c_b(e^{b} − e^{a}) − (e^{a} − e^{c}) = e^{c} > 0 (usando c_b(e^{b} − e^{a}) = e^{a}). G > 0 en [c,a) y G < 0 en [a,b) (porque μe^{−c} < c_b), así que las integrales parciales son ≥ 0. En [b,∞), G = μ > 0 (cota).
- c ≥ a: μ = c_b e^{c}. En [0,a), G = e^{y} + μ > 0; en [a,c), G = c_b(e^{c} − e^{y}) > 0 (cota); en [c,b), G = 0; en [b,∞), G = μ > 0.
- Valores: con c ≤ a, 1 + (c + e^{a−c} − 1) − c_b(e^{b−c} − e^{a−c}) = c, porque c_b(e^{b} − e^{a}) = e^{a}. Con c ≥ a, 1 + a − c_b(c − a + e^{b−c} − 1) = κ − c_b(r_b − ln(1+r_b)). El segundo momento es 2 + e^{−b}r_b², como en (a). □

*(c), primer régimen.* Minimizamos −∫wM + (μ/2)∫M²e^{−y} sobre M no creciente en [0,1]; M* = K en [0,a), 0 después. G = −w + μM*e^{−y}. Bloque [0,a): G = −1 + μKe^{−y} es decreciente; μ se elige con ∫_0^a G = 0, y entonces las integrales parciales son ≥ 0. En [a,∞), M* = 0 está en la cota inferior (h ≥ 0) y G ≥ 0 (G = c_b en [a,b), 0 después). La cota superior M ≤ 1 no se activa (K ≤ 1). □

*(c), segundo régimen (no convexo).* La restricción activa es "Q ≥ s".
1. sup sobre {Q = s} = sup sobre {Q ≥ s}: dada M con Q(M) > s, escalar M en [a,∞) hacia 0 sube RVaR (w ≤ 0 ahí) y baja Q continuamente hasta Q(M·1_{[0,a)}) ≤ α ≤ s.
2. Se puede tomar M = 1 en [0,a): sube RVaR y Q y conserva la monotonía.
3. Queda: minimizar ∫_0^L N(z)dz sobre N no creciente en [0,1] con ∫_0^∞ N²e^{−z} ≥ θ := e^{a}(s − α) = 1 − ε (N(z) = M(a+z)).
4. Para cada costo C, el máximo de Q (convexa y continua) sobre la rebanada {∫_0^L N = C} (convexa y compacta en L¹(e^{−z})) se alcanza en un punto extremo (Bauer). Como N(z) = ρ((z,∞]) con ρ una probabilidad en [0,∞] (masa en 0 = déficit), los puntos extremos tienen ρ con a lo sumo dos átomos: N = λ1{z<d₁} + (1−λ)1{z<d₂}, d₁ ≤ d₂.
5. Si d₂ ≥ L, se pasa d₂ a ∞ (mismo costo, Q mayor): N = 1 en [0,d), n después.
6. Si d₂ < L: N = 1 en [0,d₁), v en [d₁,d₂), 0 después. Con costo fijo c = v(d₂ − d₁), la contribución a Q es c²(e^{−d₁} − e^{−d₂})/(d₂ − d₁)², que decrece en la longitud ℓ = d₂ − d₁ ≥ c (porque (1 − e^{−ℓ})/ℓ² decrece). El mejor es ℓ = c, v = 1: el caso n = 0 de 5.
7. En la familia de 5, Q ≥ θ ⟺ n² ≥ 1 − εe^{d}, y el costo es d + n(L − d). □

*(d), κ ≤ 1.* Minimizamos ∫wM + (μ/2)∫M²e^{−y}; M* = K·1{y<b}. G = w + μKe^{−y} en el bloque [0,b), con μ tal que ∫_0^b G = 0, es decir μKβ = 1 − κ (porque ∫_0^b w = a − δ = κ − 1). Las integrales parciales son ≥ 0: en [0,a] crecen, y en [a,b] la función t ↦ ∫_0^t G es cóncava y vale ≥ 0 en los dos extremos. En [b,∞), G = 0 y M* = 0. Con s ≥ β, el valor κ (mínimo de sólo media) se alcanza con M = 1 en [0,b) y una cola no creciente después que lleve Q a s (w = 0 ahí). Con κ = 1 el inf es 1 para todo m₂. □

*(d), κ ≥ 1 (no convexo).* Escribimos M = ∫1{y<t}ρ(dt), con ρ una probabilidad en [0,∞] (masa en 0 = déficit). Entonces RVaR = 1 + ∫W dρ con W(t) = ∫_0^t w, y Q = ∬φ(t∧t′)ρρ con φ(t) = 1 − e^{−t}.
1. W(t) = t en [0,a], decrece linealmente de a a k en [a,b], y vale k después. Entonces W(t) ≥ min(t,k), con igualdad en [0,k] ∪ [b,∞]. Mover la masa de (k,∞) a ∞ no sube min(t,k) y sube Q. Así el inf es el mismo restringido a ρ en [0,k] ∪ {∞}, con W = min(t,k) ahí.
2. "= s" contra "≥ s": como W ≥ 0, escalar ρ hacia el déficit baja RVaR y Q. Las dos versiones dan el mismo inf.
3. Puntos extremos de las rebanadas {∫W dρ = v}: ρ con a lo sumo dos átomos.
4. Dos átomos finitos t₁ < t₂ ≤ k con pesos λ, 1−λ: Q = (1 − (1−λ)²)φ(t₁) + (1−λ)²φ(t₂) es una combinación convexa. Con ψ = φ^{−1} convexa, el rayo t* = ψ(Q) cumple t* ≤ (1 − (1−λ)²)t₁ + (1−λ)²t₂ ≤ λt₁ + (1−λ)t₂, y tiene el mismo Q. Queda dominado por un rayo.
5. Quedan ρ = (1−μ)δ_t + μδ_∞ (t = 0 es el déficit): RVaR = 1 + (1−μ)t + μk, Q = φ(t) + μ²(1−φ(t)) = s, es decir μ = √(1 − (1−s)e^{t}). □

### Controles [N]
- `experimentos/exp19_segundo_momento.py` (salida `exp19_salida.txt`): SLSQP sobre M constante a trozos (paso 0,1) y leyes al azar de cada clase, en (α,β) ∈ {(0,5; 0,9), (0,3; 0,7), (0,9; 0,99), (0,1; 0,5)}.
  - NWUE sup: SLSQP queda por debajo de la fórmula (error de grilla, ≤ 5·10⁻² cerca de y = 0 donde M = e^{y}); las leyes al azar nunca la superan.
  - NWUE inf: SLSQP queda por encima, a ≤ 6·10⁻³ salvo donde el inf es 0 (5·10⁻², grilla).
  - DMRL sup: SLSQP queda por debajo, a ≤ 4·10⁻²; las leyes al azar nunca la superan (exceso máximo −2,7·10⁻⁴).
  - En (0,9; 0,99) SLSQP no converge en varios casos de NWUE (nan); quedan las leyes al azar.
- `exp20_dmrl_reduccion.py`: la función d + (L − d)√(1 − εe^{d}) tiene mínimos interiores (por ejemplo L = 2, ε = 0,1: d* ≈ 1,09), así que el segundo régimen de (c) no es siempre un extremo.
- `exp21_dmrl_inf.py` (salida `exp21_salida.txt`): DMRL inf en 6 pares (tres con κ > 1, dos con κ < 1, y (0,95; 0,99)). En 20000 leyes al azar por par (M constante a trozos, integrales exactas), RVaR − fórmula ≥ 0 siempre (mínimo entre 1·10⁻⁶ y 2·10⁻³). SLSQP (paso 0,05) queda por encima de la fórmula, a ≤ 1,4·10⁻².

## 4. Novedad
- arXiv (2026-12-03): no hay nada posterior sobre DFR combinado con RVaR, peor caso o distorsión. Los trabajos posteriores de Zou (2604.10657, 2609.*, 2610.37025) no tratan DFR.
- OpenAlex y Crossref: no hay versión publicada ni citas. La charla de SUSTech del 27/10/2025 trata sólo IFR.
- **Qué es clásico.** Las piezas extremas son conocidas:
  - la cota de F̄ bajo DFR con media dada, y por lo tanto el caso VaR (Barlow–Marshall 1964);
  - el caso TVaR, sup = 1/(1−α) (trivial para X ≥ 0 con media 1);
  - el inf coherente (orden convexo: DFR ⇒ X ≥_cx Exp(1));
  - la representación por la tasa acumulada.
  La técnica (cuantil vía la exponencial más los rayos extremos del cono) es la de Barlow–Marshall, y un experto la vería como esperable.
- **Qué es nuevo.** No es una técnica nueva. Lo nuevo es la **forma cerrada** del sup de RVaR_{α,β} con 0 < α < β < 1 bajo DFR con media dada (κ o e^{κ−1}) y el vínculo con la pregunta de Su–Hu–Zou. La fuente sólo plantea la pregunta, y ni la revisión ni la búsqueda (2026-12-03) encontraron otro trabajo que la responda.

## Referencias
- Y. Su, T. Hu, Z. Zou, *Extreme-case Range Value-at-Risk under Increasing Failure Rate*, arXiv:2506.23073 (2025).
- R. E. Barlow, A. W. Marshall, Bounds for distributions with monotone hazard rate, I y II, *Ann. Math. Statist.* 35 (1964), doi:10.1214/aoms/1177703281 y doi:10.1214/aoms/1177703282.
- D. Sengupta, Another look at the moment bounds on reliability, *J. Appl. Probab.* 31 (1994) 777–787, doi:10.2307/3215155 (leído completo en la revisión 4).
