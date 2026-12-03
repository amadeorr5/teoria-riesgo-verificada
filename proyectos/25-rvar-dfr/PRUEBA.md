# R20: peor y mejor caso de RVaR bajo DFR con media dada

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y buscar literatura.
Fecha: 2026-12-03. Marcas: **[D]** demostrado en papel, **[N]** chequeo numérico, **[C]** conjetura o abierto.

**Alcance.** El Teorema 1 resuelve sólo la parte de **media** del primer ítem de la §6 de la fuente. El caso de media y varianza tiene en la §3 una propuesta (Teorema 2), que está **sin revisión** y por eso cuenta como abierta [C] hasta que se revise. Las otras nociones de envejecimiento siguen abiertas. El Teorema 1 fue revisado el 2026-12-03 (`revision.md`, commit bf19c57: correcto); esta versión incorpora sus precisiones de encuadre.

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

**Otras nociones de envejecimiento (esbozo, sin verificar; no es [D]).** DFRA (Λ(x)/x decreciente) equivale a g(y)/y creciente. El cono de esas g, crecientes con g(0) = 0, estaría generado por y·1{y ≥ c}, con E = (1+c)e^{−c}. Esos rayos son g con salto, es decir, leyes con átomo en 0 y un hueco (0, c): sólo valen en una convención amplia, que habría que fijar. Por lo tanto sup_DFRA ρ = sup_c ρ(Y·1{Y≥c})·e^{c}/(1+c). Falta la cuenta explícita para RVaR [C]. NWU y NWUE no dan conos de rayos simples: no están hechos.

## 3. Media y varianza: Teorema 2 [D, N] (sin revisión)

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

**(b) Reducción unidimensional.** V(m₂) = κ + max_{0 ≤ c ≤ y_α} u_{m₂}(c)·D(c)^+, donde u_{m₂}(c) := min{1, u : Q(c,u) = m₂} es explícito (raíz de una cuadrática).

**(c) Forma cerrada por regímenes.**
1. Si κ ≤ 1, o si m₂ ≥ 2e^{κ−1}: la cota de varianza no se activa y V = max(κ, e^{κ−1}) (Teorema 1).
2. Si κ > 1 y max(2, 2e^{κ−2}) ≤ m₂ ≤ 2e^{κ−1}:
   **V(m₂) = (m₂/2)·(κ − ln(m₂/2)).**
   El extremo es g_{c,1} con c = ln(m₂/2), es decir la mezcla (1−p)δ₀ + p·Exp(media 1/p) con p = 2/m₂.
3. Si κ > 2 y 2 < m₂ < 2e^{κ−2} (régimen mixto): V(m₂) = κ + ū(c)D(c), donde c ∈ (κ−2, κ−1) resuelve M(c) = m₂, con
   - ū(c) := (cD'(c) − D(c)) / (D(c)(e^{c}−1) − 2D'(c)(e^{c}−1−c)) ∈ (0,1),
   - M(c) := Q(c, ū(c)),
   - D'(c) = e^{c}(κ−c−1).

   El extremo g_{c,ū(c)} es una ley DFR con densidad (tasa escalonada), así que el sup es un máximo en las dos convenciones. La curva m₂ ↦ (c, V) queda parametrizada explícitamente por c: de c = κ−2 (ū = 1, m₂ = 2e^{κ−2}) hasta c = c₀ (ū = 0, m₂ = 2), donde c₀ ∈ (κ−2, κ−1) es la raíz de cD'(c) = D(c). Que M sea monótona en (κ−2, c₀), y por lo tanto que la raíz sea única, está chequeado numéricamente [N] y no demostrado. Sin eso, (c) 3 vale con "V = máximo sobre las raíces".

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

**Lectura.**
- Con varianza moderada, el peor caso **no** es la mezcla átomo + exponencial del Teorema 1. Es una ley con tasa de falla de dos escalones (régimen mixto), o, si κ ≤ 2 + ln(m₂/2), la mezcla átomo + exponencial con p = 2/m₂.
- La varianza sólo deja de importar a partir de m₂ = 2e^{κ−1}.
- Como en el caso IFR de la fuente (§4), con media y varianza el extremo queda en una familia de dimensión finita. Para DFR, además, la familia es explícita y el valor sale en forma cerrada en dos de los tres regímenes.

**Pendiente [C].**
- Probar que M es monótona en (κ−2, c₀).
- Revisión independiente.
- El inf con varianza: para β < 1 sigue siendo 0, agregando el átomo como en el Teorema 1; falta chequearlo con la cota de varianza.
- Otras nociones de envejecimiento.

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
