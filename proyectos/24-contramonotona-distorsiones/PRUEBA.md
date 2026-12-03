# Proyecto 24: pruebas

Marcas: **[D]** demostrado acá; **[N]** verificado numéricamente; **[C]** conjetura.
Para revisión. Lo escribió Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605); la IA se usó para explorar, probar ideas numéricamente y redactar.

## Resumen

1. **La "Conjetura L" de la versión anterior es falsa.** No basta asignar cada átomo entero a un agente en forma jackpot.
2. **Tampoco alcanza min(J, S),** el mínimo entre la forma jackpot y la scapegoat. Hay contraejemplos exactos en aritmética racional, con n = 2 (Prop. 4) y con n = 3 (Prop. 5).
3. **Para X discreta hay igual una fórmula exacta y finita:**
   - Teorema 1 [D]: valores de las formas jackpot y scapegoat (cualquier n), como mínimos sobre asignaciones de átomos enteros.
   - Teorema 3 [D]: n = 2, como mínimo sobre las K! permutaciones de los átomos.
   - Teorema 2 [D]: n ≥ 3, □⁻ = min{J_n, S_n, min_{i≠j} □⁻ del par (i, j)}.
4. **X general:** el Teorema 1 vale con particiones borelianas (§5) [D]. El caso de los pares con X no discreta queda pendiente.

## 0. Marco y notación

- **Espacio y riesgos.** (Ω, 𝓕, P) es un espacio de probabilidad sin átomos y X ∈ L^∞, como en la fuente (arXiv:2412.00655v2, §2).
- **Distorsiones.** h_i ∈ 𝓗: crecientes, h_i(0) = 0, h_i(1) = 1, y cóncavas en [0, 1] (puede haber un salto en 0).
  - ρ_h(Y) = ∫_0^∞ h(P(Y ≥ y)) dy + ∫_{−∞}^0 (h(P(Y ≥ y)) − 1) dy.
  - Dual: h̃(t) = 1 − h(1 − t), convexa, con ρ_h(Y) = −ρ_{h̃}(−Y).
- **Hechos que se usan:**
  - h(t) ≥ t y h̃(t) ≤ t en [0, 1], por la concavidad con h(0) = 0 y h(1) = 1;
  - ρ_h(Y + c) = ρ_h(Y) + c.
- **X discreta.** Átomos x_1 < … < x_K, con p_k = P(X = x_k) > 0, y saltos Δ_k = x_k − x_{k−1} (k = 2, …, K).
- **Inf-convolución contramonótona.** □⁻(X) = inf{Σ_i ρ_{h_i}(X_i) : (X_1, …, X_n) contramonótona de a pares, Σ X_i = X}.

## 1. Formas jackpot y scapegoat (cualquier n ≥ 2)

Sea 𝒥 el conjunto de las asignaciones X_i = (X − m)1_{A_i} + m_i, con (A_i) una partición de Ω, Σ m_i = m y m ≤ essinf X. Sea 𝒮 el conjunto de las mismas asignaciones con m ≥ esssup X.

**Lema 0 [D].** Toda asignación de 𝒥 ∪ 𝒮 es contramonótona de a pares, para cualquier partición.
- *Prueba (𝒥).* Si X_i(ω) > X_i(ω′), entonces X_i(ω) > m_i, así que ω ∈ A_i y X(ω) > m. Por lo tanto, para j ≠ i, X_j(ω) = m_j ≤ X_j(ω′).
- *Prueba (𝒮).* Es igual, con las desigualdades al revés. ∎

**Teorema 1 [D].** Sea X discreta. Entonces:
- inf_{𝒥} Σ_i ρ_{h_i}(X_i) = **J** := x_1 + min_σ Σ_{k=2}^K Δ_k Σ_i h_i(P(X ≥ x_k, σ(X) = i)),
- inf_{𝒮} Σ_i ρ_{h_i}(X_i) = **S** := x_K − max_σ Σ_{k=2}^K Δ_k Σ_i h̃_i(P(X ≤ x_{k−1}, σ(X) = i)),

donde σ recorre las funciones {x_1, …, x_K} → [n]. Los ínfimos se alcanzan con m = x_1 (resp. x_K) y A_i = {σ(X) = i}: cada átomo va entero a un agente.

*Prueba.*

(a) **Traslación.** Por invariancia por traslación, el costo de una asignación de 𝒥 es m + Σ_i ρ_{h_i}((X − m)1_{A_i}), y no depende de cómo se reparte m entre los m_i.

(b) **El caso m < x_1 no mejora.** Sea Y = X − m ≥ x_1 − m > 0. Para t ∈ (0, x_1 − m] vale P(Y 1_{A_i} ≥ t) = P(A_i). Entonces
- ρ_{h_i}((X − m)1_{A_i}) = (x_1 − m) h_i(P(A_i)) + ρ_{h_i}((X − x_1)1_{A_i}),
- costo(m) = costo(x_1) + (x_1 − m)(Σ_i h_i(P(A_i)) − 1) ≥ costo(x_1), porque Σ_i h_i(P(A_i)) ≥ Σ_i P(A_i) = 1.

(c) **Costo en función de las masas.** Con m = x_1, sea d_{i,k} = P(A_i, X = x_k). Entonces P((X − x_1)1_{A_i} ≥ t) = Σ_{l ≥ k} d_{i,l} para t ∈ (x_{k−1} − x_1, x_k − x_1]. Por lo tanto
- costo = x_1 + Σ_{k≥2} Δ_k Σ_i h_i(Σ_{l≥k} d_{i,l}).
- Depende de la partición sólo a través de d, que recorre el poliedro 𝒟 = Π_k {d_{·,k} ≥ 0 : Σ_i d_{i,k} = p_k} (un producto de símplices).
- Todo d ∈ 𝒟 se realiza con alguna partición, porque el espacio no tiene átomos: se parte cada {X = x_k} en n eventos de probabilidades d_{·,k}.

(d) **Vértices.** El costo es cóncavo en d: es una suma de h_i cóncavas compuestas con funciones lineales y multiplicadas por Δ_k > 0.
- Una función cóncava en un politopo es ≥ el mínimo en sus vértices: todo punto es combinación convexa de vértices, y f(Σλ_v v) ≥ Σλ_v f(v). No hace falta continuidad, así que el salto de h_i en 0 no molesta.
- Los vértices de 𝒟 son los d con un solo d_{i,k} ≠ 0 en cada k, es decir, las σ. Eso da J.

(e) **Scapegoat.** Si (X_i) ∈ 𝒮 para X, entonces (−X_i) es una asignación jackpot de −X con m′ = −m ≤ essinf(−X). Además Σ_i ρ_{h_i}(X_i) = −Σ_i ρ_{h̃_i}(−X_i). Entonces inf_𝒮 = −sup de Σ ρ_{h̃_i} sobre las asignaciones jackpot de −X.
- Los pasos (a)–(d) valen con h̃_i convexas y "sup" en lugar de "inf".
- En (b), el término (x′_1 − m′)(Σ h̃_i(P(A_i)) − 1) es ≤ 0, porque h̃_i(t) ≤ t. Así m′ = essinf(−X) = −x_K es óptimo para el sup.
- En (d), una función convexa alcanza su máximo en un vértice.
- Los niveles de −X son −x_K < … < −x_1, y P(−X ≥ −x_{k−1}) = P(X ≤ x_{k−1}). Eso da S. ∎

**Observaciones.**
- Con σ ≡ j, la forma jackpot y la scapegoat valen las dos ρ_{h_j}(X). Por lo tanto J, S ≤ min_j ρ_{h_j}(X), y J = S cuando el óptimo es darle todo a un agente. En las corridas, J = S en la mayoría de los casos.
- **Ninguna forma domina a la otra [N, exacto en un caso]:**
  - en `exp02` (60 casos, n = 2, 3), S < J en 2 casos (diferencia hasta 6·10⁻²);
  - en `exp03`, S < J en varios casos.
- La **pregunta (2) del coordinador** ("scapegoat nunca le gana a jackpot") tiene respuesta **negativa**.

## 2. n ≥ 3: reducción

**Teorema 2 [D].** Sean n ≥ 3 y X ∈ L^∞. Escribimos □⁻_{ij} para la inf-convolución contramonótona de dos agentes (h_i, h_j). Entonces

  □⁻(X) = min{ inf_𝒥, inf_𝒮, min_{i≠j} □⁻_{ij}(X) }.

Si X es discreta, inf_𝒥 = J e inf_𝒮 = S (Teorema 1).

*Prueba.* Sea (X_1, …, X_n) contramonótona con suma X.

1. **Al menos tres componentes no degeneradas.** Por la caracterización de Lauzier, Lin y Wang, la asignación está en 𝒥 ∪ 𝒮.
   - Fuente de la caracterización: J.-G. Lauzier, L. Lin, R. Wang, *Pairwise counter-monotonicity*, Insurance Math. Econ. 111 (2023).
   - Se cita tal como la enuncia la fuente: Proposition 1, `\label{prop:counter}`, §3 de arXiv:2412.00655v2.
   - Enunciado: "for n ≥ 3, suppose that at least three components … are non-degenerate. Then (X_1, …, X_n) is counter-monotonic iff there exist constants m_1, …, m_n and (A_1, …, A_n) ∈ Π_n such that either X_i = (X − m)1_{A_i} + m_i with m = Σ m_i ≤ essinf X, or the same with m ≥ esssup X."
2. **Exactamente dos componentes no degeneradas,** X_i y X_j; las otras son constantes c_l. Entonces (X_i, X_j) es una asignación contramonótona de X − Σ c_l.
   - **Equivariancia por traslación:** □⁻_{ij}(Y + c) = □⁻_{ij}(Y) + c para toda constante c. Las asignaciones contramonótonas de Y + c son exactamente las (Y_i + c, Y_j) con (Y_i, Y_j) asignación contramonótona de Y, y ρ_{h_i}(Y_i + c) = ρ_{h_i}(Y_i) + c.
   - Su costo es Σ c_l + ρ_{h_i}(X_i) + ρ_{h_j}(X_j) ≥ Σ c_l + □⁻_{ij}(X − Σ c_l) = □⁻_{ij}(X), por la equivariancia.
   - Recíprocamente, toda asignación contramonótona de dos agentes, completada con ceros, es contramonótona de a pares para n agentes, porque una constante es contramonótona con todo.
3. **Una o ninguna componente no degenerada.** El costo es ρ_{h_i}(X), con σ ≡ i en 𝒥. ∎

**Nota.** No hace falta suponer que ningún h_j es el mínimo. Si alguno lo es, el Cor. 1 de la fuente da □⁻ = ρ_{min h}, que es consistente con esto: σ ≡ j.

## 3. n = 2

**Teorema 3 [D].** Sea X discreta y sean h_1, h_2 cóncavas. Para cada permutación π de los átomos, sean:
- T_j = Σ_{l>j} p_{π(l)}, la masa que queda a la derecha del bloque j;
- D_j = x_{π(j+1)} − x_{π(j)};
- **C(π) = x_{π(1)} + Σ_{j=1}^{K−1} [ D_j⁺ h_1(T_j) − D_j⁻ h̃_2(T_j) ].**

Entonces **□⁻(X) = min_{π ∈ S_K} C(π)**. El mínimo se alcanza en la asignación determinística
- X_1 = x_{π(1)} + Σ_{l<j} D_l⁺ en {X = x_{π(j)}},
- X_2 = X − X_1.

*Prueba.*

(a) **Representación.** (X_1, X_2) es contramonótona si y sólo si (X_1, −X_2) es comonótona.
- Por la representación estocástica de la comonotonía (Denneberg 1994, Prop. 4.5, citada en la fuente §3), hay Z y funciones crecientes f, g con X_1 = f(Z) y −X_2 = g(Z).
- En un espacio sin átomos, Z = F_Z^{-1}(U_Z) con U_Z uniforme (Föllmer–Schied, Lemma A.32, citado en la fuente).
- Entonces X_1 = q_1(U) y −X_2 = q_2(U), con q_1, q_2 crecientes y acotadas en (0, 1).
- Se define q = q_1 − q_2, de variación acotada; vale q(U) = X.

(b) **Costo.** Sea g creciente y acotada.
- P(g(U) ≥ y) = 1 − u_y, con u_y = sup{u : g(u) < y}.
- Con el cambio de variable y ↦ u_y queda ρ_h(g(U)) = g(0+) + ∫_{(0,1)} h(1 − u) dg(u). En un salto de g en u_0, el peso es h(1 − u_0).
- Con ρ_{h_2}(−q_2(U)) = −ρ_{h̃_2}(q_2(U)):
  - costo = q(0+) + ∫ h_1(1−u) dq_1(u) − ∫ h̃_2(1−u) dq_2(u).

(c) **Mínima variación.** Sea dq = μ⁺ − μ⁻ la descomposición de Jordan.
- Como dq_1 − dq_2 = dq con dq_1, dq_2 ≥ 0, se tiene ν := dq_1 − μ⁺ = dq_2 − μ⁻ ≥ 0.
- costo = C(q) + ∫ [h_1(1−u) − h̃_2(1−u)] dν(u) ≥ C(q), con
  - C(q) := q(0+) + ∫ h_1(1−u) dμ⁺ − ∫ h̃_2(1−u) dμ⁻;
  - la desigualdad vale porque h_1(t) ≥ t ≥ h̃_2(t).
- La igualdad se alcanza con q_1 = q(0+) + ∫_{(0,·]} dμ⁺ (y q_2 lo que queda), que es una asignación contramonótona.
- Por lo tanto □⁻(X) = inf C(q) sobre las q de variación acotada que son "reordenamientos" de X realizables (q(U) = X).

(d) **X discreta: q es una sucesión finita de bloques.**
- q toma valores en {x_k} c.t.p. Su versión continua a derecha toma valores en {x_k} en todo punto y define las mismas medidas.
- Cada salto mide al menos δ = min_k Δ_k > 0 y la variación es finita, así que hay finitos saltos.
- Entonces q es una sucesión finita de bloques (valor v_j, longitud ℓ_j), con
  C = v_1 + Σ_j [D_j⁺ h_1(T_j) − D_j⁻ h̃_2(T_j)] y T_j = Σ_{l>j} ℓ_l.
- Recíprocamente, toda sucesión de bloques con Σ_{j: v_j = x_k} ℓ_j = p_k es realizable: el espacio no tiene átomos, así que en {X = x_k} se construye U uniforme sobre la unión de los bloques de valor x_k.

(e) **Vértices.**
- Fijado el patrón (la sucesión de valores), C es cóncava en las longitudes ℓ: T_j es lineal, h_1 es cóncava y −h̃_2 también.
- El dominio es un producto de símplices, uno por valor. Como en el Teorema 1 (d), C ≥ su mínimo en los vértices: cada valor ocupa un solo bloque, y los demás bloques del mismo valor tienen longitud 0.
- **Sacar un bloque de longitud 0 no sube el costo.** Para T fijo, φ_T(D) := D⁺ h_1(T) − D⁻ h̃_2(T) es sublineal (positivamente homogénea y subaditiva), porque h_1(T) ≥ h̃_2(T).
  - Un bloque v de longitud 0 entre a y b aporta φ_T(v − a) + φ_T(b − v) ≥ φ_T(b − a), que es lo que aporta el salto directo de a a b.
  - Si v es el primer bloque, T = 1 y φ_1(D) = D, así que el costo no cambia. Si es el último, T = 0 y el paso no cuesta nada.
  - Si queda a = b, los bloques se funden (φ_T(0) = 0).
- Lo que queda es una permutación de los K átomos, cada uno en un solo bloque. ∎

**Relación con J y S.**
- Las asignaciones jackpot y scapegoat de dos agentes son contramonótonas, así que □⁻ ≤ min(J, S) siempre.
- En la representación, corresponden a las q unimodales: en "V" (jackpot) y en "Λ" (scapegoat) [D, cálculo directo nivel por nivel].
- Con K ≤ 3 toda permutación es unimodal, así que □⁻ = min(J, S) [D]. Con K ≥ 4 ya no.

**Proposición 4 (contraejemplo con K = 4, el mínimo posible; n = 2) [D, aritmética racional exacta].**
Verificación en `experimentos/exp04_contraejemplo.py 1000000 exp04_K4_limpio.json`, salida en `exp04_salida_K4.txt`.

Datos:
- h_1 lineal por tramos por (0,0), (1/3, 2/5), (1,1): pendientes 6/5 y 9/10;
- h_2 lineal por tramos por (0,0), (1/20, 3/40), (4/5, 21/25), (1,1): pendientes 3/2, 51/50 y 4/5;
- las dos son cóncavas y se cruzan: h_2 > h_1 cerca de 0, y h_2(1/3) ≈ 0.364 < h_1(1/3) = 0.4. Ninguna es el mínimo;
- X con átomos 0, 22, 23, 24 y probabilidades 1/20, 7/12, 1/3, 1/30.

La permutación (0, 23, 22, 24) (forma "N": sube, baja, sube) da:
- X_1 = 0, 23, 23, 25 y X_2 = 0, 0, −1, −1 en los átomos 0, 23, 22, 24. Es contramonótona; se chequeó en todos los pares.
- **Costo 1073/50 = 21.46.** A mano:
  - ρ_{h_1}(X_1) = 23 h_1(19/20) + 2 h_1(1/30) = 23·0.955 + 2·0.04 = 22.045;
  - ρ_{h_2}(X_2) = −1 + h_2(23/60) = −0.585.
- J = 537/25 = 21.48, que es ρ_{h_1}(X) = min_i ρ_{h_i}(X) (ρ_{h_2}(X) = 2696/125 = 21.568), y S = 10739/500 = 21.478. Son los ínfimos exactos sobre 𝒥 y 𝒮 (Teorema 1).
- **min(J, S) − costo = 9/500 > 0.** Además, 21.46 es el mínimo sobre las 24 permutaciones, así que □⁻(X) = 21.46 (Teorema 3).

La revisión independiente (`revision.md`, §6) encontró otro caso con forma N, con 8 celdas equiprobables y orden óptimo (0, 21, 20, 22): ahí la fuerza bruta sobre las 40320 órdenes de celdas da min_π C(π) = 18.609746 < min(J, S) = 18.611436.

Otro contraejemplo, con K = 5, salió de `exp03`: datos con denominadores ≤ 100 en `exp04_salida_D100.txt` (diferencia ≈ 1.71·10⁻⁴). En `exp03`, con h_i al azar, aparecen diferencias de hasta 1.1·10⁻².

**Proposición 5 (contraejemplo, n = 3) [D, exacto; `exp06_n3_pares.py` parte (b), salida en `exp06_salida_b.txt`].** A los datos de la Prop. 4 se agrega h_3(t) = min(1, t/ε), con ε = 1/100 o 1/1000.
- J_3 y S_3 no cambian (21.48 y 21.478).
- El par (1, 2) con la permutación de la Prop. 4, completado con X_3 = 0, sigue dando 21.46 < min(J_3, S_3).
- Así, el término de pares del Teorema 2 es necesario.
- Con h_i genéricas también pasa: con 3 agentes al azar, el par gana estrictamente en 1 de 60 casos (`exp06_salida.txt`) [N].

## 4. Verificación numérica (resumen) [N]

- **`exp02`:**
  - (a) jackpot frente a scapegoat en vértices, con h_i al azar y casi lineales (ε = 0.3 y 0.05): S < J en 2 de 60 casos; m fuera de [x_1, x_K] nunca mejora;
  - (b) particiones finas (12 cuentas por átomo repartidas entre los agentes): coinciden con los vértices en 30 de 30 casos (Teorema 1 (d));
  - (c) una búsqueda local sobre órdenes de 12 celdas quedó siempre por encima de la fórmula. No refuta nada: la búsqueda local queda atrapada, porque el costo es cóncavo.
- **`exp03`:**
  - (i) la fórmula C(q) coincide con el PL por orden en 300 secuencias al azar (máx |dif| = 3.6·10⁻¹⁵);
  - (ii) en 150 casos con n = 2 y K = 4–7, el mínimo sobre permutaciones queda **estrictamente por debajo de min(J, S) en 7** (K = 4, 5, 6, 7; diferencia de hasta 1.1·10⁻²);
  - con K ≤ 5, la enumeración exhaustiva de secuencias de 2 o 3 cuentas por átomo (12 celdas) confirma el mismo valor. Esa enumeración no usa la reducción a bloques enteros.

## 5. X general (parcial)

**Teorema 1′ [D].** Para X ∈ L^∞ cualquiera:
- inf_𝒥 = essinf X + min_{(S_i)} Σ_i ∫_{essinf X}^{esssup X} h_i(P(X ≥ x, X ∈ S_i)) dx,
- y el análogo con h̃_i para 𝒮.

El mínimo es sobre las particiones borelianas (S_i) de ℝ, y se alcanza.

*Prueba.*
- **Reducción.** El paso (b) es igual. El costo depende de la partición sólo a través de f_i = P(A_i | X) ∈ L^∞(μ_X), con μ_X la ley de X:
  Φ(f) = Σ_i ∫ h_i(∫ 1_{[x,∞)} f_i dμ_X) dx.
- **Compacidad.** F = {f : f_i ≥ 0, Σ_i f_i = 1} es convexo y compacto débil-* (Banach–Alaoglu).
- **Regularidad.** Φ es cóncava y semicontinua inferiormente débil-*:
  - la integral interior es continua débil-*;
  - h_i es continua en (0, 1] y s.c.i. en 0;
  - se aplica Fatou.
- **Extremos.** Por el principio de mínimo de Bauer, Φ alcanza su mínimo en un punto extremo de F. Los puntos extremos son indicadoras f_i = 1_{S_i}: si no, se perturba con ±ε 1_E (e_i − e_j).
- **Realización.** Esos puntos se realizan con A_i = {X ∈ S_i}, sin aleatorización extra.
- **Observación.** Sólo hace falta realizar los puntos extremos. Un f general (una partición condicional cualquiera) puede necesitar aleatorización independiente de X: por ejemplo, con Ω = [0, 1] y X la identidad, no hay más aleatoriedad que X. La cota inferior no lo necesita, porque toda partición da algún f ∈ F. ∎

**Pendiente.**
- □⁻_{ij} para X no discreta. La desigualdad □⁻ ≥ inf_q C(q) vale en general (pasos (a)–(c)).
- Falta la realizabilidad de un q arbitrario y el paso al límite. Para eso habría que controlar □⁻ bajo aproximación uniforme; no es obvio que □⁻ sea monótona.

## 6. Preguntas abiertas que deja esto

- **Complejidad del mínimo sobre K! permutaciones.** ¿Hay una programación dinámica polinomial, por niveles o por intervalos? ¿Qué formas (N, W, …) pueden ser óptimas? [C: en los ejemplos aparecen formas "N", con una sola cima interior y un solo valle interior.]
- **Condiciones suficientes sobre (h_1, h_2) para que □⁻ = min(J, S).** Pasa, por ejemplo, con K ≤ 3. ¿Alcanza con que h_1 − h_2 cambie de signo una sola vez?
