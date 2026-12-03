# Revisión independiente — Proyecto 25 (RVaR bajo DFR con media dada)

Fecha: 2026-12-03. Revisión del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605) en `PRUEBA.md`. Las líneas citadas son las de ese archivo.

Script propio: `experimentos/revision.py`, con salida en `experimentos/revision_salida.txt` ("RESULTADO: TODO OK"). El script **no** usa la fórmula de rayos de `exp01`; contrasta con leyes DFR concretas, cuantiles calculados desde la supervivencia y un LP sobre g convexas discretizadas.

## Resumen

**El Teorema 1 es correcto.** Para resumir:
- (a) El sup y su forma cerrada están bien.
- (b) El inf está bien.
- La no alcanzabilidad en la clase con densidad está bien, y la ley límite es la correcta.

Hay dos precisiones que hacer:
1. **Qué resuelve.** La pregunta abierta de la fuente es "under the **mean/variance** ambiguity sets … with DFR property **or other ageing notions**". El Teorema 1 resuelve el caso de **sólo media**. Media y varianza siguen abiertos ([C] en §3), y lo mismo otras nociones de envejecimiento. Hay que decir "resuelve la parte de sólo media del primer ítem", no "el ítem".
2. **Alcanzabilidad.** Si DFR se lee literalmente como en la Def. 2.1 de la fuente (con densidad), el sup no se alcanza. Pero la fuente usa la definición con laxitud: cuenta a δ₁ y a las exponenciales truncadas con átomo como IFR. Y en la convención clásica de Barlow–Proschan (supervivencia log-convexa en (0,∞), con un posible átomo en 0), la ley (1−p)δ₀ + p·Exp(media 1/p) **es DFR** y el sup es un máximo. Conviene enunciar las dos lecturas.

Sobre la novedad: las cotas de VaR (Barlow–Marshall), la de TVaR (1/(1−α), trivial) y el inf coherente (orden convexo, DFR ⇒ X ≥_cx Exp) son clásicas. Lo nuevo es la forma cerrada del sup de RVaR con α > 0 y β < 1, y el método de rayos. No encontré ningún trabajo que lo haga.

## Veredictos

### (1) Fuente — **confirmado, con la precisión sobre el alcance**

Bajé la fuente TeX de arXiv:2506.23073 v1 (`RvaR-IFR-0628.tex`). Es la única versión (la API de arXiv, el 2026-12-03, da v1 del 29/06/2025).
- **§6, primer ítem, textual:** "How to find the extreme-case RVaR under the mean/variance ambiguity sets of distributions with DFR property or other ageing notions? A promising direction … may refer to [BM64]". La pregunta incluye la media sola (como el 𝓕_μ de la §3 para IFR) y la media con varianza (§4). El proyecto cubre la primera.
- **RVaR:** RVaR_{α,β}(F) = (β−α)^{-1}∫_α^β VaR_u(F) du con 0 ≤ α < β ≤ 1, donde VaR_u = F^{-1}(u) es el cuantil izquierdo y 𝓜 son las leyes en ℝ₊. Coincide con la l. 10 de PRUEBA.
- **DFR (Def. 2.1):** "Given F ∈ 𝓜 **with density function** f … λ_F(x) = f/F̄ … λ_F = +∞ whenever F̄(x) = 0. … DFR if λ_F(x) is decreasing in x ∈ ℝ₊", con "decreasing" en sentido débil. Literalmente excluye átomos. Pero la misma fuente trata a δ₁ y a G_{t,w} (que tiene átomo en t) como IFR (§3.1 y la definición de 𝓕*), es decir, en la convención de Barlow–Marshall. Para DFR, la convención análoga (Barlow–Proschan) admite un átomo en 0.
- **Lo que la fuente ya tiene:** IFR con media (Thm 3.1 VaR, Thm 3.3 coherentes, Thms 3.4 y 3.7 RVaR vía 𝓕*) e IFR con media y varianza (§4). **Nada** de DFR, salvo la definición y la pregunta.

### (2) Representación X = g(Y) — **correcta; 𝒦 es exactamente la clase DFR de Barlow–Proschan**

- **DFR con densidad ⇒ g ∈ 𝒦 estrictamente creciente** (l. 20–24). Λ = −ln F̄ es cóncava y continua, con Λ(0) = 0. No puede tener tramos planos, porque entonces sería constante desde ahí por concavidad y F̄ no tendería a 0. El soporte es [0,∞): si F̄ se anulara en un punto finito, λ sería +∞ ahí y, por ser decreciente, en todo punto anterior. Entonces g = Λ^{-1} es convexa con g(0) = 0, y X =_d g(Y).
- **𝒦 ⇒ DFR amplio.** Si g se anula en [0,c], la ley tiene un átomo 1−e^{−c} en 0, y en (0,∞) su F̄ = e^{−Λ} con Λ cóncava. Recíprocamente, toda ley con átomo q en 0 y F̄ log-convexa en (0,∞) da g = 0 en [0, −ln(1−q)] y convexa después; la convexidad en el empalme vale porque la pendiente es ≥ 0.
- **Saltos de g.** Una g convexa en [0,∞) con g(0) = 0 y no decreciente no puede saltar: la convexidad sólo admite g(0) ≥ g(0+), y la monotonía da g(0+) ≥ g(0). Así que no hay saltos.
- **Conclusión.** 𝒦 es **exactamente** la clase DFR de Barlow–Proschan (con un posible átomo en 0) con media 1. 𝓖 (con densidad) son las g ∈ 𝒦 estrictamente crecientes.
- **Aproximación g_ε** (l. 27–30): es correcta. Verifiqué numéricamente que la media es 1, que la tasa de falla 1/g_ε'(Λ) es decreciente, y que RVaR(g_ε) → sup desde abajo (6,334; 7,273; 7,696; 7,738 → 7,7426 en (0,9; 0,99)).
- **VaR_u(g(Y)) = g(y_u).** Vale porque g es continua y no decreciente, también con el tramo plano (el cuantil izquierdo da 0).

### (3) Linealidad, rayos y sup — **correcto**

- **Linealidad y cono.** RVaR es lineal en g. El cono es g = g'(0+)·y + ∫_{(0,∞)} (y−c)_+ dg'(c), con E(Y−c)_+ = e^{−c}. Por Fubini (todo es ≥ 0) se tiene RVaR = ∫ r(c) π(dc) con π = e^{−c}ν, que es una probabilidad. Por lo tanto el sup es sup_c r(c) y el inf es inf_c r(c). Correcto.
- **Tramos de r** (sympy):
  - R(c) = κ − c si c ≤ y_α;
  - r(c) = [1 − (1−β)(y_β−c+1)e^c]/(β−α), con r' = −(1−β)e^c(y_β−c)/(β−α) ≤ 0, en [y_α, y_β);
  - r = 0 si c ≥ y_β;
  - si β = 1, r = 1/(1−α) en [y_α, ∞).
- **Ubicación del máximo.** y_α ≤ κ ≤ 1 + y_α (verificado en 2·10⁴ pares), así que c* = (κ−1)_+ ∈ [0, y_α]. Si κ ≥ 1 el sup es e^{κ−1}, y si no, κ. Como e^{κ−1} ≥ κ siempre, las dos ramas empalman en κ = 1.
- **Ley extrema.** e^{c*}(Y−c*)_+ tiene átomo 1−e^{−c*} en 0 y, condicionada a ser positiva, es Exp de **media** e^{c*} = 1/p. Calculé su RVaR por cuadratura de su propio cuantil, y da e^{κ−1} en 6 casos.
  - Notación: PRUEBA escribe bien "Exp(media 1/p)" (l. 43). El "Exp(1/p)" del encargo es ambiguo (tasa o media); conviene escribir siempre "media 1/p".
- **No alcanzabilidad en 𝓖 cuando κ > 1** (l. 58–61): correcta. Si F ∈ 𝓖, g es estrictamente creciente. Entonces o ν({0}) > 0 (con r(0) = κ < r(c*)), o ν((0,ε)) > 0 para todo ε. En los dos casos π no es δ_{c*}, y como r(c) < r(c*) para c ≠ c*, la desigualdad es estricta. Numéricamente, el máximo de RVaR/sup en las 19 leyes DFR con densidad fue 0,9914.
- **¿La ley límite es DFR "en el sentido de la fuente"?** No en la lectura literal de la Def. 2.1, porque no tiene densidad. Sí en la convención de Barlow–Proschan y de BM64, que la fuente cita y usa para IFR. Ahí el sup es un máximo. Ver la precisión 2 del resumen.

### (4) Inf — **correcto**

- **β < 1.** Con c ≥ y_β, r(c) = 0. La ley con átomo ≥ β en 0 tiene RVaR = 0, y g_ε la aproxima con densidad. El inf es 0 y no se alcanza en 𝓖 (ahí VaR_u > 0 para u > 0).
- **β = 1.**
  - En [0, y_α], r = e^c(1+y_α−c) es creciente, porque r' = e^c(y_α−c) ≥ 0.
  - En [y_α, ∞), r = 1/(1−α) = e^{y_α} ≥ 1 + y_α.
  - Así inf = 1 + y_α = TVaR_α(Exp(1)), alcanzado por Exp(1). Es consistente con DFR ⇒ X ≥_cx Exp(1).
- **LP propio** (g lineal a trozos con paso 0,01, convexa y no decreciente, media exacta): da inf = 0 en (0,5; 0,9), y 2,60944 y 1,35667 en (0,8; 1) y (0,3; 1). Coincide con la fórmula.

### (5) Recuperación de casos conocidos — **correcto y consistente con la fuente**

- **β ↓ α:** el sup de VaR_α es y_α si y_α ≤ 1 y e^{y_α−1} = 1/(e(1−α)) si y_α ≥ 1. Es la inversa exacta de la cota de Barlow–Marshall para DFR con media 1, sup F̄(t) = e^{−t} (t ≤ 1) y 1/(et) (t ≥ 1). Verificado en 8 niveles por bisección.
- **β = 1:** sup TVaR = 1/(1−α), la cota trivial de X ≥ 0 con media 1, alcanzada en el límite.
- **Consistencia con la fuente.** Para IFR, la fuente tiene sup coherente = Exp(1) (Thm 3.3, por X ≤_cx Exp). Para DFR el espejo es inf coherente = Exp(1), que es lo que da (b) con β = 1. La lectura de 𝓕* como rayos min(y,c) de g cóncavas (l. 67) es correcta: G_{t,w} tiene cuantil (1/w)·min(y, wt), y δ₁ es el límite. Da otra prueba de la reducción del Thm 3.4. Esa prueba no da una forma cerrada, porque el sup sobre la familia queda unidimensional.

### (6) Numérica independiente — **todo concuerda**

- **19 leyes DFR con densidad y media 1:** Lomax(α ∈ {1,2; 1,5; 2,5; 5; 20}), Gamma(k ∈ {0,2; 0,5; 0,9}), Weibull(k ∈ {0,4; 0,7; 0,95}), dos hiperexponenciales y 6 mezclas de exponenciales al azar. Las combiné con 8 pares (α, β), entre ellos β = 1, y en todos los casos inf ≤ RVaR ≤ sup.
- **LP directo sobre g convexas** (sin descomponer en rayos): sup = 1,33748, 7,74260, 0,30685, 1,16610 y 5,00000, frente a la fórmula 1,33748, 7,74264, 0,30685, 1,16611 y 5,00000.

### (7) Novedad — **nuevo en lo específico; las piezas extremas son clásicas**

- **Clásico** (conviene decirlo explícitamente en la nota):
  - las cotas de F̄ bajo DFR con media dada, y por lo tanto el caso VaR (Barlow–Marshall 1964, y Barlow–Proschan);
  - el caso TVaR (trivial);
  - el inf coherente (orden convexo, Shaked–Shanthikumar);
  - la representación por la exponencial (transformación por la tasa acumulada).
- **No encontré** la forma cerrada del sup de RVaR_{α,β} con 0 < α < β < 1 bajo DFR con media dada (e^{κ−1} o κ), ni la reducción a rayos (y−c)_+ para distorsiones con m ≥ 0. La fuente no la tiene (sólo plantea la pregunta), y el mismo grupo no la publicó después: la búsqueda web del 2026-12-03 sólo devuelve el paper IFR, la charla de SUSTech y trabajos de momentos o unimodalidad (por ejemplo, arXiv:2404.13637), sin DFR.
- **Riesgo de solapamiento.** El método es muy natural (BM64 usa los mismos extremos δ₀ + Exp), así que un experto lo consideraría "esperable". La contribución es la respuesta cerrada para RVaR y el puente con la pregunta de Su–Hu–Zou, no una técnica nueva.

## Otras observaciones

- **O1 (l. 69, Corolario).** Es correcto para ρ = ∫ VaR_u m(du) con m ≥ 0 finita, que es lo que permite Fubini. Si m da peso no integrable cerca de 1, conviene pedir explícitamente finitud.
- **O2 (l. 73, DFRA).** La equivalencia "DFRA ⟺ g(y)/y creciente" y los rayos y·1{y ≥ c} (con E = (1+c)e^{−c}) son correctos. Pero esos rayos son g con salto, es decir, leyes con átomo en 0 y un hueco (0, c). Eso está bien en la convención amplia, pero hay que decirlo. El rótulo "[D en lo que sigue]" debería quedar como esbozo hasta hacer la cuenta.
- **O3 (README).** "Caso de la media resuelto" está bien. Conviene agregar "(en la clausura / convención de Barlow–Proschan, el sup es máximo)".

## Veredicto global

| Afirmación | Veredicto |
|---|---|
| (a) sup = κ si κ ≤ 1, e^{κ−1} si κ ≥ 1 | Correcto [D, N]. |
| Alcanzado por Exp(1) si κ ≤ 1 | Correcto. |
| Si κ > 1, no alcanzado en 𝓖 | Correcto en la lectura con densidad. |
| Si κ > 1, alcanzado por (1−p)δ₀ + p·Exp(media 1/p) | Correcto en la clausura, que es la clase DFR de Barlow–Proschan. |
| (b) inf | Correcto. |
| Recuperación de Barlow–Marshall y de 1/(1−α) | Correcta. |
| Alcance respecto de la pregunta abierta | Sólo la parte de **media** del primer ítem de §6. Media y varianza, y otras nociones de envejecimiento, siguen abiertos. |
