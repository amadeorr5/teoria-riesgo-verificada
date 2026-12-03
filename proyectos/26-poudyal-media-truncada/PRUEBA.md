# Proyecto 26 — Prueba de la Conjetura 1 de Poudyal

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para facilitar la búsqueda y la verificación, y para llevar la prueba a Lean.

## 0. Fuente y enunciado verificado

C. Poudyal, "Robust Estimation of the Tail Index of a Single Parameter Pareto Distribution from Grouped Data", *Risks* 12(3) (2024) 45, doi:10.3390/risks12030045. También está en arXiv:2401.14593 (cuatro versiones). Leímos el TeX de la última, `gMTuM_ArXiv.tex`, del 22/02/2024.

- **Modelo.** Y ~ Pareto I(α, x₀) y X = log(Y/x₀) ~ Exp(θ) con θ = 1/α, es decir F(x|θ) = 1 − e^{−x/θ}. Todo el paper trabaja con X y con θ ("we investigate θ, rather than α").
- **Grupos.** Los bordes son c₀ = 0 < c₁ < … < c_m (y c_{m+1} = ∞). La ventana cumple c₀ ≤ c_{l−1} < t ≤ c_l ≤ c_r < T ≤ c_{r+1} ≤ c_m. El paper también admite t = 0, pero con c₀ = 0 la condición c_{l−1} < t lo excluye de los índices de su fórmula; la forma de mezcla del Lema 1 sí lo cubre (el primer trozo es el grupo 1 entero).
- **Ec. (gTt1).** La media poblacional "linealizada" (la ojiva, con densidad uniforme dentro de cada grupo) es

  g_{tT}(θ) = [u_l P_l(θ) + Σ_{i=l+1}^{r} v_i P_i(θ) + z_r P_{r+1}(θ)] / [A₂p_r + B₂p_{r+1} − A₁p_{l−1} − B₁p_l],

  con p_i = F(c_i|θ), P_i = p_i − p_{i−1}, u_l = (c_l² − t²)/(2(c_l − c_{l−1})), v_i = (c_i + c_{i−1})/2, z_r = (T² − c_r²)/(2(c_{r+1} − c_r)), y A₁, B₁, A₂, B₂ los pesos de interpolación lineal.
- **Texto, literal.** "Due to the intense nature of the function g_{tT}(θ), it is complicated to come up with an analytic justification establishing whether it is increasing or decreasing. […] **Conjecture 1.** The function g_{tT}(θ) is strictly increasing."
- **Uso.** El Teorema 1 del paper (existencia y unicidad de θ̂_MTuM) se enuncia "assuming the Conjecture 1 is true". En la conclusión se plantea como dirección futura extender a otros modelos, y se dice que estudiar g_{tT} sería "very complicated… if not intractable".
- **Caso excluido por el autor.** Si t y T caen en el mismo grupo, μ̂ = (t+T)/2 = μ. En ese caso θ desaparece y el autor lo deja de lado.

**Novedad.**

- OpenAlex y Semantic Scholar registran una sola cita al 03/12/2026: *Econometrics* 14(4) 55 (2026), "Beyond the Power Law: Log-Normal Bodies, Pareto Tails…". No trata la conjetura.
- La última versión de arXiv sigue enunciándola como conjetura.
- Los trabajos posteriores del autor (2024–2025: credibilidad winsorizada, L-estimación Kumaraswamy, momentos L recortados) no la retoman.
- No encontramos ninguna prueba publicada.
- La herramienta que usamos (TP2 y orden de razón de verosimilitud, al estilo de Karlin) es clásica. Lo nuevo es solo la observación de que alcanza.

## 1. Reescritura: mezcla de uniformes por trozos

Los **trozos** son las intersecciones no vacías de [t, T] con los grupos. Hay a lo sumo un trozo por grupo:

I₀ = [t, c_l], I₁ = [c_l, c_{l+1}], …, I_K = [c_r, T].

Si t = c_l, el trozo I₀ es vacío y se omite. El trozo I_k está en el grupo G_k = (c_{i_k−1}, c_{i_k}], con i₀ < i₁ < … estrictamente creciente. Su fracción α_k = |I_k| / |G_k| es positiva y no depende de θ, y su punto medio es m_k.

**Lema 1.** Si la ventana corta al menos dos grupos en longitud positiva, entonces para todo θ con denominador positivo

g_{tT}(θ) = Σ_k α_k P_{i_k}(θ) m_k / Σ_k α_k P_{i_k}(θ),

y m₀ < m₁ < … < m_K.

*Prueba.*

- **Numerador.** u_l P_l = α₀ P_l (c_l + t)/2, z_r P_{r+1} = α_K P_{r+1} (c_r + T)/2, y para los grupos interiores α = 1 y v_i es el punto medio.
- **Denominador.** Es F_G(T) − F_G(t), con F_G la ojiva lineal. Vale (1 − B₁)P_l + Σ_{i=l+1}^{r} P_i + B₂ P_{r+1}, y 1 − B₁ = A₁ = α₀, B₂ = α_K.
- **Orden de los puntos medios.** Los trozos tienen interiores disjuntos, longitud positiva y están ordenados, así que sus puntos medios crecen estrictamente. ∎

[N] `experimentos/exp01`: la fórmula del paper y la de la mezcla coinciden en 2000 ventanas al azar con la exponencial.

- La diferencia máxima, 7·10⁻⁵, sale de la cancelación numérica en 1 − e^{−x/θ} con θ chico. Con mpmath a 50 dígitos coincide con la forma de mezcla.
- Si t y T caen en el interior del mismo grupo, los índices del paper dan r = l − 1 y su fórmula no vale. Es el caso que el autor excluye.
- Con t = c_l y r = l (permitido por los índices del paper), la ventana [c_l, T] ⊂ [c_l, c_{l+1}] corta un solo grupo en longitud positiva: el trozo I₀ es vacío, la mezcla tiene un solo trozo y g ≡ (c_l + T)/2. Ese caso **no** es el que excluye el autor (ver §3).

## 2. Resultado

**Definición.** Una familia {F(·|θ) : θ ∈ Θ ⊂ ℝ} con densidades f(·|θ) es **MLR creciente** si para θ < θ′ y x < y vale

f(x|θ) f(y|θ′) ≥ f(x|θ′) f(y|θ).

Es **estrictamente MLR en un intervalo J** si la desigualdad es estricta para todo x < y en J y f(·|θ) > 0 en J.

**Lema 2 (TP2 de las probabilidades de grupo).** Sea la familia MLR creciente, y sean [a, b], [c, d] intervalos con a < b ≤ c < d, θ < θ′ y P_{[a,b]}(θ) = F(b|θ) − F(a|θ). Entonces

P_{[a,b]}(θ) P_{[c,d]}(θ′) ≥ P_{[a,b]}(θ′) P_{[c,d]}(θ),

con desigualdad estricta si la familia es estrictamente MLR en un intervalo que contiene a [a, d].

*Prueba.*

- La diferencia vale ∫_a^b ∫_c^d [f(x|θ) f(y|θ′) − f(x|θ′) f(y|θ)] dy dx.
- Ahí x ≤ b ≤ c ≤ y, y salvo un conjunto de medida nula x < y.
- El integrando es ≥ 0, y es > 0 en todo el rectángulo en el caso estricto. ∎

**Lema 3 (media ponderada con pesos TP2).** Sean w, w′ ≥ 0 pesos finitos con Σw, Σw′ > 0, tales que w′_i w_j ≤ w′_j w_i para i ≤ j, y sea m no decreciente. Entonces

Σ w_i m_i / Σ w_i ≤ Σ w′_i m_i / Σ w′_i.

La desigualdad es estricta si existe un par i < j con m_i < m_j y w′_i w_j < w′_j w_i.

*Prueba.*

- La identidad clave es Σ_{i,j} (w′_i w_j − w′_j w_i)(m_i − m_j) = 2[(Σw′m)(Σw) − (Σwm)(Σw′)].
- Cada término es ≥ 0, porque los dos factores tienen el mismo signo, y el término del par (i, j) es > 0. ∎

**Teorema 1.** Sea {F(·|θ)} MLR creciente con densidades, y sea la ventana [t, T] tal que corta al menos dos grupos en longitud positiva. Entonces g_{tT} es no decreciente en {θ : F_G(T) − F_G(t) > 0}. Si además la familia es estrictamente MLR en un intervalo que contiene a los grupos que corta la ventana, [c_{l−1}, c_{r+1}], entonces g_{tT} es **estrictamente creciente**.

*Prueba.* Por el Lema 1, g es la media de los m_k con pesos w_k(θ) = α_k P_{i_k}(θ).

- **Monotonía.** Para k < k′ los grupos G_k y G_{k′} están ordenados (c_{i_k} ≤ c_{i_{k′}−1}). Por el Lema 2, multiplicado por α_k α_{k′} > 0, los pesos cumplen la hipótesis TP2 del Lema 3.
- **Estrictez.** Hay al menos dos trozos, con m₀ < m_K. Los grupos G₀ y G_K están contenidos en [c_{l−1}, c_{r+1}], donde la MLR es estricta, así que el par (0, K) es estricto en el Lema 2. (Hace falta pedir la estrictez en los grupos enteros y no solo en [t, T], porque P_{i_k} integra sobre todo el grupo.) ∎

**Corolario 2 (Conjetura 1 de Poudyal).** Para X ~ Exp(θ), que es el caso del paper, y una ventana [t, T] que corta al menos dos grupos en longitud positiva (con los índices del paper: t < c_l o r > l), g_{tT}(θ) es estrictamente creciente en θ > 0. En el caso restante que admiten los índices del paper, t = c_l y r = l, g ≡ (c_l + T)/2 es constante y la conjetura, tomada literalmente, no vale.

*Prueba.* Para θ < θ′, f(y|θ′)/f(y|θ) = (θ/θ′) e^{y(1/θ − 1/θ′)} es estrictamente creciente en y > 0, y f > 0 en (0, ∞). Se aplica el Teorema 1. ∎

**Corolario 3 (Teorema 1 del paper, sin la conjetura).**

- g_{tT} es continua y estrictamente creciente en (0, ∞), con límites L₀ (θ → 0⁺) y L_∞ (θ → ∞).
- Por lo tanto la ecuación μ̂ = g_{tT}(θ) tiene solución única si y solo si L₀ < μ̂ < L_∞.
- θ̂_MTuM = g_{tT}^{−1}(μ̂) es continua y estrictamente creciente en μ̂.

Observaciones sobre los límites (Proposición 1 del paper):

- **Límite en θ → ∞.** P_i(θ) ~ (c_i − c_{i−1})/θ, así que los pesos se vuelven proporcionales a las longitudes de los trozos y L_∞ = (t + T)/2. La expresión del paper, [u_l(c_{l−1} − c_l) + Σ v_i(c_{i−1} − c_i) + z_r(c_r − c_{r+1})] / [A₁c_{l−1} + B₁c_l − A₂c_r − B₂c_{r+1}], tiene numerador −(T² − t²)/2 y denominador t − T, así que es exactamente (t + T)/2.
- **Límite en θ → 0⁺.** Toda la masa se va al primer trozo, así que L₀ = (t + c_l)/2 = u_l/A₁ cuando t < c_l.
- **Caso borde t = c_l**, permitido por el enunciado del paper. Ahí u_l = A₁ = 0, así que u_l/A₁ no está definido, y el límite correcto es el punto medio del primer trozo no vacío, (c_l + min(c_{l+1}, T))/2. Es una errata menor. Si además r = l, entonces L₀ = L_∞ = (c_l + T)/2: g es constante y el intervalo de unicidad del Teorema 1 del paper, (L₀, L_∞), es vacío.
- **Parametrización.** g crece en θ = 1/α, es decir que **decrece en el índice de cola α**. Si se agrupara Y directamente en la escala original, la familia Pareto I(α, x₀) también es MLR creciente en θ = 1/α, y vale lo mismo.

## 3. Alcance y necesidad de las hipótesis

- **Ventana en un solo grupo.** g ≡ (t + T)/2 es constante. Pasa en dos situaciones: t y T en el interior del mismo grupo (r = l − 1, el caso que excluye el autor) y t = c_l con r = l (la ventana [c_l, T] corta en longitud positiva solo el grupo (c_l, c_{l+1}]; los índices del paper lo admiten y ahí la Conjetura 1, tomada literalmente, no vale). La hipótesis de al menos dos grupos en longitud positiva es necesaria para la estrictez.
- **Último grupo abierto (T > c_m), fuera del alcance del paper.** Ahí la ojiva es la F verdadera en (c_m, T], así que el Lema 1 no vale tal cual. La monotonía se extiende igual: la densidad de la ojiva restringida a [t, T] tiene cociente de verosimilitud θ′/θ no decreciente en x (entre trozos uniformes por el Lema 2; para x > c_m porque P_m(θ′)/P_m(θ) ≤ sup_{y ≤ c_m} f(y|θ′)/f(y|θ) ≤ f(x|θ′)/f(x|θ)), y el orden de razón de verosimilitud implica que la media crece. Observación de la revisión (`revision.md` §2), sin numérica propia más allá de la suya.
- **Otras familias** (la dirección futura que propone el paper). El Teorema 1 vale para toda familia MLR de un parámetro: exponencial, Pareto I en 1/α, normal de posición, gamma con forma fija y escala θ, Weibull con forma fija y escala θ, etc. [N, `exp01`] Sin violaciones en unas 2000 ventanas al azar por familia, para Exp, Pareto I y Normal(θ, 1).
- **Sin MLR puede fallar** [N, `exp02`, mpmath con 40 dígitos]. Para la lognormal(0, σ = θ), que no es MLR en σ, con grupos (0, 1, 2, 4) y ventana [0,5; 3,5]:

  | σ | 0,1 | 0,5 | 1 | 2 | 4 | 8 |
  |---|---|---|---|---|---|---|
  | g | 1,25 | 1,3454 | 1,4421 | 1,3431 | 1,1613 | 0,9991 |

  g sube y después baja. En `exp01`, 3673 de 20 000 sorteos de grupos y ventana dan g no monótona en σ ∈ [0,1; 6].
- **Funciones h generales.** Para el MTuM con una h creciente (la ec. del paper con h(x) en lugar de x), cambiando m_k por el promedio de h sobre I_k vale la misma prueba: esos promedios crecen con k si h es creciente, y estrictamente si h es estrictamente creciente.

## 4. Formalización en Lean

Archivo `lean/ConjeturaPoudyal.lean`. Compila sin `sorry` con `lake env lean` (≈ 1 min). `#print axioms Poudyal.conjetura_poudyal` da `propext`, `Classical.choice` y `Quot.sound`.

- `media_estricta`: el Lema 3 con índices `Fin n`, en productos cruzados y en su versión estricta.
- `tp2_exp`: el Lema 2 estricto para la exponencial, sin integrales dobles. Usa el teorema del valor medio de Cauchy (`exists_ratio_hasDerivAt_eq_ratio_slope`) en [a, b] y en [c, d]: el cociente de derivadas (θ′/θ) e^{−ξ(1/θ − 1/θ′)} decrece en ξ, y ξ < b ≤ c < η.
- `conjetura_poudyal`: la forma abstracta del Teorema 1 para la exponencial. Los trozos k : Fin n están en grupos [lo k, hi k] ordenados, con fracciones α_k > 0, medias m estrictamente crecientes y al menos dos trozos. La conclusión es g(θ) < g(θ′) para 0 < θ < θ′.
- **Lo que no está formalizado** es el paso del Lema 1, que identifica la fórmula del paper con la mezcla. Es álgebra de la ojiva y se verificó en papel y numéricamente.

Estado: **[D]**, revisada (`revision.md`, 03/12/2026). Para la exponencial, el enunciado completo, incluido el Lema 1, está además verificado en Lean y chequeado de forma independiente por un agente de IA (`revision_lean.md`, 2c82ddb) (`lean/ConjeturaCompleta.lean`, con la hipótesis t < c_l o r > l). Lo de Lean cubre sólo la exponencial (no familias MLR generales) y excluye el último grupo abierto (T > c_m) y t = 0; esos casos quedan en papel. `borde_constante` prueba en Lean que con t = c_l y r = l, g ≡ (c_l + T)/2: la hipótesis de dos grupos es necesaria.
