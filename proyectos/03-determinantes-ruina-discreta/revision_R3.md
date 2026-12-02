# Revisión independiente de R3 — no singularidad del sistema (2.7) de Grigutis–Petkelis

**Fecha:** 2026-12-02. **Revisor:** referee adversarial independiente (IA usada como herramienta de revisión, a pedido de Amadeo).
**Objeto:** `R3_PRUEBA.md` (88 líneas; las referencias `l. N` son a ese archivo), con `README.md` y `PRUEBA.md` §9.1 (Teorema G).
**Fuente:** bajé el PDF de arXiv:2607.11275v1 (A. Grigutis, J. Petkelis, *The limit law of the maximum of discrete partial-sums distribution II*, 13/07/2026) y lo leí completo (pp. 1–25).
**Numérica:** escribí `experimentos/revision_R3.py` **antes** de abrir `exp05`/`exp06`. Arma la matriz (2.7) literalmente desde las definiciones del paper (pp. 7–9) y no reutiliza código del autor.

## Veredicto resumido

| Punto | Veredicto |
|---|---|
| Enunciado, matriz (2.7), indexado | **Coinciden** con el paper (salvo el alcance, fila siguiente). |
| Restricción m_j ≤ 0 | **Debilita el enunciado.** El Ejemplo 1 del propio paper tiene m₁ = 1 y usa (2.7) en forma reducida. La afirmación de l. 83 ("ese caso queda fuera del enunciado del paper") es **falsa**. |
| Errata del Lema 1 (prefijo en j=1 vs j=N) | **Confirmada**, por cuatro vías independientes. |
| Paso 0 (biyección) | **Correcto.** Detalle menor de redacción en el orden bien fundado. |
| Paso 1 (identidad de generatrices) | **Correcto.** |
| Paso 2 (división en W⁺, Wiener) | **Correcto.** Alcanza con el primer momento. Falta una línea: U(ω) ≠ 0 en los ceros del borde. |
| Paso 3 (Teorema G con el estado 0) | **Correcto.** La extensión es válida. |
| Paso 4 (Rouché/Hurwitz) | **Correcto**, salvo un **hueco real pero reparable**: l. 74 deduce ρ ≥ κ de la inyectividad de una aplicación ℝ^κ → ℂ^ρ, lo que sólo da κ ≤ 2ρ. Lo mismo pasa en l. 24: para una matriz compleja hay que matar el núcleo complejo. |
| Numérica propia | **Sin contraejemplos.** Ver §4. |

**Conclusión.** Con las correcciones menores de §3, la prueba es correcta y completa **para m_j ≤ 0 para todo j**. **No** prueba la Conjetura 1 tal como la usa el paper, porque el paper aplica (2.7) también con algún m_j > 0 (Ejemplo 1). Para decir "probamos la Conjetura 1" sin calificativos falta ese caso. En §1.3 propongo una reducción que parece cerrarlo, pero no la verifiqué del todo.

---

## 1. Enunciado, hipótesis e indexado (contra el PDF)

### 1.1 Lo que coincide
- **Hipótesis del paper** (p. 2, §1.2): X_j independientes, enteras, con soporte que *empieza* en m_j (así que p^{(j)}_{m_j} > 0), N-periódicas en distribución, D = Σm_j < 0. La Conjetura 1 (p. 9) dice: "The coefficient matrix in (2.7) is non-singular whenever E S_N < 0". R3, l. 11, recoge todo eso y agrega m_j ≤ 0.
- **𝓜_j y π** (p. 2): 𝓜_j = max{0, X_j, X_j+X_{j+1}, …} y π^{(j)}_k = P(𝓜_j = k). Coincide con l. 13.
- **Incógnitas** (p. 8): π = (π^{(1)}_0..π^{(1)}_{−m_N−1}, π^{(2)}_0..π^{(2)}_{−m_1−1}, …), es decir, π^{(j+1)}_i con 0 ≤ i < −m_j. Coincide con l. 13.
- **Entradas.** En el bloque A_{j+1}∘B_{j+1} (pp. 8–9), la columna i y la fila α valen α^{m_j}·pref_j(α)·Σ_{r=0}^{−m_j−1−i} α^{r+i}F_{X_j}(m_j+r), con pref_N = 1 (B₁) y pref_j = G_{X_N+X_1+…+X_{j−1}} para j ≤ N−1 (B₂, …, B_N). Es exactamente T_j y R de l. 17–18. La última fila (B: filas de unos) es Σ_j T_j(π;1), el lado izquierdo de (2.6), con E = (0,…,0,−E S_N). Coincide con l. 20.
- **Raíces.** Las filas corresponden a las raíces de G_{S_N} = 1 en |s| ≤ 1, s ∉ {0,1} (p. 7), *incluidas las del borde* (Ejemplo 3: α = −1). Las raíces múltiples van con derivadas (NOTE 1, p. 9). Coincide con l. 20. Que R3 escriba la fila como (1−α)R(π;α) y la matriz como R(π;α) es irrelevante: el factor no se anula.
- Mi script reproduce los Ejemplos 3 y 4 del paper con la matriz construida así: π^{(1)}_0 = 2(ε+δ)/(1+2δ), π^{(2)}_0 = 2(ε+δ)/(1+2ε); y π = (2/5, 6/25, 18/125) con la raíz doble −1/3 y la fila derivada.

### 1.2 La restricción m_j ≤ 0 **sí** debilita la conjetura
R3 dice (l. 11) que con algún m_j > 0 "la matriz sólo es cuadrada" si m_j ≤ 0, y (l. 83) que ese caso "queda fuera del enunciado del paper". Lo segundo es falso:

- **Ejemplo 1 del paper** (pp. 15–18): m₁ = 1, m₂ = −3, m₃ = 0, E S₃ ≈ −0,0998. Ahí los autores *sí* arman el sistema (2.7). Como el bloque de π^{(2)} tendría −m₁ = −1 columnas, no tiene ninguna. El de π^{(3)} tiene 3 (π^{(3)}_0, π^{(3)}_1, π^{(3)}_2), y usan π^{(3)}_0 = 0, que vale porque X₃ + X₁ ≥ 1 c.s. Queda un sistema 2×2 = κ×κ (p. 18). O sea: el paper entiende (2.7) también para m_j > 0, **sacando las incógnitas que son cero a priori**.
- **Eso funciona siempre, no sólo en el ejemplo.** Sea L_j = max(0, m_j, m_j+m_{j+1}, …) (sumas parciales de las m, que es el mínimo de 𝓜_j). Entonces π^{(j+1)}_i = 0 para i < L_{j+1}, y quedan Σ_j max(0, −m_j − L_{j+1}) incógnitas. Como L_j = max(0, m_j + L_{j+1}), vale max(0, −m_j − L_{j+1}) = L_j − L_{j+1} − m_j, y sumando sobre el ciclo da **exactamente κ**. El sistema reducido siempre es cuadrado.
- **Conclusión.** La Conjetura 1, como la usan los autores, cubre todo m_j ∈ ℤ con D < 0. R3 prueba el subcaso m_j ≤ 0, que es justo el caso en que (2.7) está definida literalmente (con −m_j ≥ 0 columnas por bloque). Es un subcaso amplio y natural, pero hay que decirlo así: "probamos la Conjetura 1 cuando todos los m_j ≤ 0". También hay que **corregir l. 83** y la frase de l. 5 ("bajo las hipótesis del propio paper más m_j ≤ 0, que hace falta para que la matriz esté definida y sea cuadrada"): el sistema reducido siempre es cuadrado.
- **Numérica** (§4, bloque G): en los casos al azar con algún m_j > 0, el sistema reducido es cuadrado y no singular, y la solución coincide con las probabilidades verdaderas.

### 1.3 Cómo cerrar el caso m_j > 0 (sugerencia, no verificada del todo)
Si m_j > 0, entonces X_j > 0. Toda suma parcial que termina en j−1 queda dominada por la que termina en j, así que fusionar X_{j−1} y X_j en un solo paso Z = X_{j−1}+X_j no cambia ningún 𝓜_k con k ≠ j. Además, 𝓜_j = X_j + 𝓜_{j+1}. La caminata fusionada tiene período N−1, mín Z = m_{j−1}+m_j y la misma S_N, o sea, las mismas raíces. Sus incógnitas son π^{(j+1)}_{i'} con i' ∈ [L_{j+1}, −m_{j−1}−m_j). Las del sistema reducido original son π^{(j)}_i con i ∈ [L_j, −m_{j−1}). Como L_j = m_j + L_{j+1}, los dos rangos se corresponden por i' = i − m_j. Además, π^{(j)} = p^{(j)} * π^{(j+1)} es triangular con diagonal p^{(j)}_{m_j} > 0. Iterando, se llega a m ≤ 0. Lo que falta es verificar que, bajo ese cambio triangular de variables, las formas lineales de las filas se transforman bien. Debería valer, porque ambas salen de la misma identidad (2.5) y los prefijos son factores de G_{S_N}, que no se anulan en las raíces. Con eso escrito, R3 cubriría la Conjetura 1 completa.

## 2. La errata del Lema 1

**Confirmada.** (2.5), tal como está impresa (p. 7), es Σ_{j=1}^N s^{m_j} G_{X_N+X_1+⋯+X_{j−1}}(s)·(…), con la convención G_{X_N+X_1+⋯+X_0} := 1. Eso le pone prefijo 1 al término j=1 y G_{X_N+X_1+⋯+X_{N−1}} = G_{S_N} al término j=N. Lo correcto es prefijo G_{X_N} en j=1 y 1 en j=N. Lo verifiqué de cuatro maneras:

1. **La prueba del propio Lema 1** (p. 14) multiplica (3.4) por el vector fila (3.10), (G_{X_N}, G_{X_N+X_1}, …, G_{X_N+⋯+X_{N−2}}, 1). Eso da prefijo G_{X_N} en j=1 y 1 en j=N. La prueba contradice al enunciado.
2. **La matriz** (B₁ = α^{m_N}·1; B₂ = α^{m_1}G_{X_N}; …; p. 9) usa la convención correcta.
3. **El Ejemplo 3 del paper** (p. 22, N=2, α = −1) sólo es consistente con la convención correcta. Con la impresa, la fila de α = −1 sale (−(½+δ), −(½+ε)), proporcional a la última fila (½+δ, ½+ε). La matriz es **singular** (mi script: det = 0) y el sistema no da las probabilidades.
4. **Numérica.** Con el π verdadero (iteración de valores, independiente), la convención impresa deja residuo > 10⁻⁴ en 19 de 21 casos al azar con N ≥ 2 y m₁ < 0. La correcta deja residuo ≤ 5·10⁻¹⁴ (truncación).

*Matiz:* si se ignora la convención ":= 1" y se lee el término j=1 literalmente como G_{X_N}, (2.5) sigue siendo falsa como identidad de funciones, porque el término j=N lleva un G_{S_N} de más. Pero coincide con la correcta en las raíces y en s = 1, así que la errata no afecta al sistema (2.7). La descripción de R3 (l. 22) es correcta. Sugiero precisar que el error está en (2.5) y su convención, y que (3.10), la matriz y los ejemplos son consistentes entre sí.

## 3. La prueba, paso por paso

### Paso 0 (l. 26–32): biyección incógnitas ↔ soluciones de (R_j). **Correcto.**
- (R_j) en x ≥ 0 es lineal en g_{j+1}(x − m_j), con coeficiente p^{(j)}_{m_j} > 0, más valores g_{j+1}(y') con y' < x − m_j y el valor g_j(x). Cuando x recorre ℕ₀, x − m_j recorre [−m_j, ∞) **una vez**, así que cada relación define exactamente un valor nuevo y no queda ninguna como restricción. Esto usa m_j ≤ 0: con m_j > 0, (R_j) en x < m_j da la restricción g_j(x) = 0. Es otra manera de ver por qué el caso m_j > 0 necesita trabajo aparte.
- El orden bien fundado (l. 32) está bien, pero escrito a las apuradas. Lo preciso es inducción en el nivel y y, dentro de un nivel, en la cadena de índices con m = 0, que tiene largo < N porque D < 0. Conviene escribirlo así.
- La biyección es lineal y vale igual sobre ℂ. Hace falta para el Paso 4 (ver abajo).
- g_j(x) = P(𝓜_j ≤ x) satisface (R_j), porque 𝓜_j = max(0, X_j + 𝓜_{j+1}) en distribución, con 𝓜_{j+1} independiente de X_j. Es (3.1) del paper.

### Paso 1 (l. 34–44): identidad de generatrices. **Correcto.**
- La parte negativa de G_{X_j}Ĝ_{j+1} sólo involucra g_{j+1}(y) con y ≤ −m_j − 1, es decir, sólo las incógnitas. La suma por partes da Σ_iπ_i F_{X_j}(x − i), que es T_j (y B_j del paper). Lo rehice.
- Al recorrer el ciclo, Ĝ_N = G_{X_N}Ĝ_1 − T_N, …, se obtiene Ĝ_N(G_{S_N} − 1) = T_N + Σ_{j<N} G_{X_N+X_1+⋯+X_{j−1}}T_j. Coincide con l. 42 y con (3.10). Todo es aritmética en el cuerpo de series de Laurent formales acotadas por abajo, así que no hay problemas de convergencia.

### Paso 2 (l. 46–56): ℓ¹ por división en W⁺. **Correcto.** Respuesta a "¿alcanza con el primer momento?": **sí.**
- l. 48: como S_N está acotada por abajo y E S_N < 0 es finita, cada E X_j es finita. Entonces Σn|P_n| < ∞. Para Q también: los T_j son polinomios de Laurent y los prefijos son p.g.f. con media finita. Que s^κR sea una serie de potencias usa m_j ≤ 0, porque el grado mínimo de pref_j·T_j es m_N + m_1 + ⋯ + m_j ≥ D. Bien.
- (a): si |ω| = 1 y G_{S_N}(ω) = 1, el caso de igualdad en la desigualdad triangular da ω^k = 1 en todo el soporte, y entonces P'(ω) = ω^κ G'_{S_N}(ω) = ω^{κ−1} E S_N ≠ 0. Verificado. Los ceros del borde son raíces de la unidad, simples. La finitud en D̄ sale de que la única acumulación posible sería en el borde, y ahí los ceros son simples y aislados por C¹. Correcto.
- (c): la fórmula q_k = Σ_{n>k} f_n α^{n−1−k} y las dos cotas de norma están bien (las verifiqué). **El punto clave está bien resuelto.** Como los ceros del borde son simples y distintos, B_∂·(Σ_l a_l f/(s − ω_l)) = f·Σ_l a_l Π_{m≠l}(s − ω_m) = f es una identidad en W⁺, que es un álgebra, porque Σ_l a_l Π_{m≠l}(s − ω_m) ≡ 1 como polinomio. Cada cociente f/(s − ω_l) pide sólo el primer momento de f, y nunca se divide dos veces por ceros del borde. Las divisiones interiores no piden momentos. No hace falta un segundo momento.
- **Falta una línea:** "U no se anula en D̄" (l. 54) necesita, en los ceros del borde, U(ω) = lím P/B = P'(ω)/B'(ω) ≠ 0, que vale porque P es C¹ y B es un polinomio con cero simple en ω. Es trivial, pero hay que escribirlo.
- Lema de Wiener: ℓ¹(ℕ₀) es un álgebra de Banach conmutativa con unidad cuyo espacio de ideales maximales es D̄ (evaluaciones). Así que U es invertible si y sólo si U ≠ 0 en D̄. Se aplica tal como está enunciado.
- (d): H·P = Q en W⁺ y Ĝ_N·P = Q formalmente, con P(0) ≠ 0. Por unicidad del inverso formal, H = Ĝ_N. Correcto.

### Paso 3 (l. 58–70): Teorema G con 0 como estado de llegada. **Correcto.**
- K(x,y) está bien (componer (R_N), (R_1), …, (R_{N−1}) con las restricciones intermedias ≥ 0). Es subestocástico, K(x,y) = 0 para y > x + κ, y K(x, x+κ) = Πp_{m_j} > 0 **porque m_j ≤ 0** (l. 64), así que el camino de saltos mínimos no baja de 0.
- **Extensión a k = 0.** Rehice la inducción de §8/§9.1 con sumas desde i = 0. Base: v₀ = e₀, con coordenadas (1,0,…,0) en la base de nivel 0. Paso: σ_j = Σ_{i=0}^{j}K(j,i)c^{(0)}_{i,j} incluye ahora i = 0, cuyas coordenadas existen por (ii), y la cota σ_j + Σ_rτ^{(r)}_j ≤ Σ_{i=0}^{j}K(j,i) ≤ 1 − Σ_{r=1}^{κ}K(j,j+r) sigue igual. Entonces 1 − σ_j ≥ K(j,j+κ) > 0, y las nuevas coordenadas son ≥ 0 y suman ≤ 1. Nada en la prueba usaba que el índice empezara en 1. Además, toda solución queda determinada por f(0..κ−1), porque K(u,u+κ) > 0. La extensión es válida.
- La conclusión |g_N(u)| ≤ max_r|g_N(n+r)| → 0 sale de que f(u) = ⟨a, v_u⟩ es lineal en los valores iniciales. Vale también para g complejas. La propagación g_N ≡ 0 ⇒ g_{N−1} ≡ 0 ⇒ ⋯ ⇒ π = 0 por (R_j) está bien.

### Paso 4 (l. 72–78): cuenta de raíces. **Correcto, con un hueco reparable en l. 74 (y l. 24).**
- **Hueco.** l. 74 dice: "la aplicación lineal ℝ^κ → ℂ^ρ de las filas es inyectiva, luego ρ ≥ κ". Una inyección ℝ-lineal ℝ^κ → ℂ^ρ ≅ ℝ^{2ρ} sólo da κ ≤ 2ρ. Lo mismo en l. 24: una matriz compleja cuadrada es no singular si y sólo si su núcleo **complejo** es trivial. Un núcleo real trivial no alcanza en general (por ejemplo, [[1, i],[1, i]]). **Arreglo** (cualquiera de los dos):
  1. Enunciar el Teorema R3 para π ∈ ℂ^κ. Los pasos 0–3 valen palabra por palabra sobre ℂ (la cota del Paso 3 es con |·|).
  2. Notar que G_{S_N} tiene coeficientes reales, así que las raíces vienen en pares conjugados con la misma multiplicidad y el conjunto de filas es cerrado por conjugación. Si π ∈ ℂ^κ está en el núcleo, también lo están π̄, Re π e Im π.
- Rouché con λ > 1: en |s| = 1, |s^κG_{S_N}| ≤ 1 < λ. Formalmente, conviene aplicarlo en |s| = r < 1, cerca de 1, donde |s^κG| ≤ 1 < λr^κ. Da exactamente κ ceros de P_λ en D. Correcto.
- Hurwitz en los ceros interiores: correcto.
- **Ceros del borde (el punto delicado): correcto.** f'(ω)(s_t − ω) = ω^{−1}E S_N·ω t/E S_N = t. |s_t| = |1 − t/|E S_N|| < 1 exactamente. El disco |s − s_t| = εt está dentro de D si ε < 1/|E S_N|. En la circunferencia, f(s) − t = f'(ω)(s − s_t) + o(t), porque |s − ω| = O(t) y f es C¹ en D̄, y el término principal mide |E S_N|εt. Rouché da un cero de P_λ **dentro** de D. Los entornos son disjuntos para t chico, así que κ ≥ ρ. Junto con ρ ≥ κ (corregido como arriba), ρ = κ. Esto reprueba [6, Lema 4], que el paper cita (p. 7), en este marco.
- La simplicidad de los ceros del borde se usa dos veces (división en W⁺ y conteo) y está bien probada en (a).

### Otras observaciones
- Hay dos secciones numeradas "## 5." (l. 72 y l. 85).
- l. 87: `exp05` arma el sistema en la forma R₁ (prefijos G_{X_1+⋯+X_{j−1}}), no la matriz literal del paper. La equivalencia que se invoca, R_N = G_{X_N}R₁ − T_N(G_{S_N} − 1), es correcta y G_{X_N}(α) ≠ 0 en las raíces porque divide a G_{S_N}(α) = 1. Además, sólo cubre soporte finito, N ∈ {2,3} y tolerancias de `np.roots` de 1e−9. Mi script cubre la matriz literal y casos más adversariales (§4).
- l. 3/l. 5: la autoría y la declaración de uso de IA siguen la regla 9 del CLAUDE.md.

## 4. Numérica independiente (`experimentos/revision_R3.py`)
Matriz (2.7) armada literalmente desde pp. 7–9. Raíces con `mpmath.polyroots` a 40 dígitos sobre el polinomio ΠN_j − s^κΠD_j, que en D̄ tiene los mismos ceros que s^κ(G_{S_N} − 1). Incluye leyes con cola geométrica (soporte infinito, p.g.f. racional). Los clusters de raíces se tratan con diferencias divididas, que son las derivadas de la NOTE 1 en el límite. σ_rel = σ_min/σ_max con filas normalizadas. "Equil." significa además columnas equilibradas, porque la singularidad no depende de la escala, pero σ_rel sí.

| Bloque | Casos | Resultado |
|---|---|---|
| A. Ejemplos 3 y 4 del paper | 2 | Reproducidos exactamente, incluida la raíz doble −1/3 con fila derivada. Con el Lema 1 impreso, el Ej. 3 da det = 0. |
| B. Al azar, m_j ∈ {−3..0}, N = 1..4, κ ≤ 7, soporte finito | 106 | # raíces en D̄ = κ en **106/106**. Con π verdadero, máx \|Aπ − E\| = 5,2·10⁻¹⁴ y máx error de la solución = 5,9·10⁻¹². Peor σ_rel = 3,0·10⁻⁶ (m = (−3,0,0,−3)), que pasa a **0,36** al equilibrar columnas. Peor σ_rel equilibrado: **7,9·10⁻²**. |
| E1. E S_N = −10⁻², −10⁻⁴, −10⁻⁶, −10⁻⁹ (deriva ajustada exactamente) | 42 | Cuenta = κ siempre. La raíz real exterior está a 1,7·10⁻¹⁰ del círculo cuando E S_N = −10⁻⁹. σ_rel mín. equilibrado: 0,24 / 0,12 / 0,30 / 0,15. |
| E2. Soportes reticulares h = 2, 3 (raíces de la unidad en \|s\| = 1) | ≤ 30 (los de E S_N ≥ 0 se descartan) | Hasta 2 y 3 raíces en el borde, todas simples. σ_rel mín.: 7,6·10⁻² y 3,1·10⁻². |
| E3. Casi reticulares (masa ε fuera del retículo) | ≤ 30 | Raíces a 1,4·10⁻⁹ del círculo con ε = 10⁻⁹. σ_rel ≥ 0,38. |
| E4. Colas geométricas (soporte infinito) | 15 | Cuenta = κ. \|Aπ − E\| ≈ 4·10⁻¹⁵. σ_rel ≥ 0,14. |
| E5. Raíces dobles interiores construidas por PL (N = 1, 2) | 3 | Con las filas confluentes (NOTE 1), σ_rel = 0,48 / 0,61 / 0,92. |
| F. Nelder–Mead minimizando σ_rel (N = 2, 3, soporte ≤ 4) | 10 | Mejor: 1,2·10⁻³, en m = (−2,−1) con dos raíces interiores a distancia 0,006 (−0,1216 y −0,1157). En forma confluente (diferencias divididas) sube a 2,7·10⁻² (0,20 equilibrado). El optimizador busca **coalescencias de raíces**, donde la matriz con filas evaluadas se degrada como un Vandermonde, pero la versión con derivadas de la NOTE 1 no. No es una singularidad. |
| G. Algún m_j > 0, sistema reducido (Ej. 1 del paper) | 13 | Siempre cuadrado (κ×κ) tras quitar los ceros a priori. σ_rel ≥ 8,1·10⁻². \|Aπ − E\| ≤ 1,6·10⁻¹⁵. |

**Lectura.** Ningún caso singular. Los σ_rel chicos sin equilibrar se deben a la escala de las columnas (p_{m_j} chicos): al equilibrar suben a O(10⁻¹). Con E S_N → 0⁻ la raíz real exterior se acerca a 1 (a distancia ≈ |E S_N|/Var), pero queda fuera de D̄ y la matriz no se degrada. Los casos reticulares tienen raíces de la unidad en el borde, como predice el Paso 2(a), y los casi reticulares tienen raíces a ~10⁻⁹ del círculo. En todos, la cuenta en D̄ es exactamente κ. El mínimo que encuentra el optimizador está en una casi-coalescencia de raíces, y la forma confluente de la NOTE 1 lo cura. La numérica es consistente con la prueba y no aporta nada en contra.

## 5. Qué hay que cambiar en R3_PRUEBA.md (para el autor)
1. **Alcance:** decir "Conjetura 1 en el caso m_j ≤ 0 para todo j". Corregir l. 5 y l. 83, porque el paper usa (2.7) con m₁ = 1 (Ejemplo 1) y el sistema reducido siempre es κ×κ. Opcional: cerrar el caso general con la fusión de §1.3.
2. **l. 24 y l. 74:** trabajar con π ∈ ℂ^κ, o usar la simetría por conjugación. Sin eso, "ρ ≥ κ" y "no singular" no se siguen.
3. **l. 54:** agregar U(ω) = P'(ω)/B'(ω) ≠ 0 en los ceros del borde.
4. **l. 32:** escribir la inducción bien fundada (nivel y, luego cadena de m = 0 de largo < N).
5. **l. 22:** precisar que la errata está en (2.5) con su convención, y que la prueba del Lema 1 (vector (3.10)) y el Ejemplo 3 usan la convención correcta. Es un buen argumento para el mail a los autores.
6. Renumerar la segunda "## 5.".
