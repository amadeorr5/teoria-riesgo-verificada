# Revisión 2 — Proyecto 25: Teorema 2 (DFR, media 1 y segundo momento m₂)

Fecha: 2026-12-03. Revisión del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605) en `PRUEBA.md` §3, en el estado del commit 0668b20. Las líneas citadas son las de ese archivo.

Script propio: `experimentos/revision_2.py`, con salida en `experimentos/revision_2_salida.txt` ("RESULTADO: TODO OK"). No usa `exp02`–`exp04`.

## Resumen

**El Teorema 2 es correcto.** Revisé paso por paso la estructura (a), la reducción (b) y los tres regímenes (c), y encontré los argumentos completos.

Lo comprobé con un programa convexo propio: planos de corte sobre g convexas con quiebres en una grilla de paso 0,02, con las dos restricciones de momentos. Corrí 12 casos que cubren los tres regímenes, y en todos el programa reproduce las fórmulas dentro del error de discretización (≤ 1,5·10⁻⁴ relativo, siempre por debajo).

El certificado KKT del régimen 2 lo verifiqué por cuadratura.

La salvedad (c) 3 está **bien acotada**. La monotonía de M no se usa para el valor si se lee "máximo sobre las raíces", y además (b) ya da V exacto como un máximo unidimensional.

Precisiones:
1. **"=" contra "≤".** La fuente fija E X² = μ₂ **con igualdad** (§4: 𝒢 = {IFR, μ = 1, μ₂(F) = μ₂}). El sup con "=" es el mismo que con "≤", y el argumento de la l. 86 es correcto. Pero en el **régimen 1** (m₂ > 2e^{κ−1}) el sup con "=" **no se alcanza**: el maximizador tiene E g² = 2e^{κ−1} < m₂. En los regímenes 2 y 3 la cota se activa y el sup sí se alcanza con igualdad. Conviene decirlo en (a) y en (c) 1.
2. **Existencia (paso 1).** Es correcta para el problema con "≤", que es como está enunciada. Fatou da sólo E g² ≤ m₂ en el límite, y eso alcanza porque el problema se plantea con "≤".

## Veredictos

### Marco y relación con la fuente

- **Cómo fija la fuente la varianza.** Lo hace con el segundo momento y con igualdad (l. 745–747 del TeX): para IFR vale 1 ≤ μ₂ ≤ 2, con casos degenerados en 1 y en 2. El análogo para DFR es m₂ ≥ 2, con igualdad sólo en Exp(1). El texto lo prueba bien (l. 85): K(c,d) ≥ 2e^{−c−d} porque max ≤ c + d. Verifiqué K por cuadratura, y E g² ≥ 2 en 500 g al azar.
- **"= m₂" contra "≤ m₂"** (l. 86). Es correcto. e^{C}(Y−C)_+ con C > y_β no aporta nada a RVaR, y su segundo momento 2e^{C} se puede hacer tan grande como se quiera. Reescalar la media cuesta O(ε). Con la salvedad 1 del resumen.
- **V cóncava y no decreciente.** Es correcto: el objetivo es lineal y E g² es convexa.
- **La familia g_{c,u}** (l. 88–92). Por cuadratura, E g = 1 y E g² = Q(c,u). Verifiqué RVaR = κ + uD(c), y que la tasa de falla escalonada 1/(1−u) → 1/(1−u+ue^c) es decreciente: con 0 < u < 1 la ley es DFR también con densidad. Correcto.

### (a) Estructura — **correcta**

| Paso | Veredicto |
|---|---|
| **1. Existencia** (l. 114–119) | **Correcto.** g(y)²e^{−y} ≤ E[g²1{Y ≥ y}] ≤ m₂ (g no decreciente). Las pendientes en [0,K] son ≤ g(K+1), así que la familia es equi-Lipschitz. Por Arzelà–Ascoli, el límite es convexo, no decreciente y vale 0 en 0. La acotación en L² da integrabilidad uniforme, así que E g = 1. Fatou da E g² ≤ m₂: **sólo "≤"**, que es la formulación de (a). RVaR converge porque la convergencia es uniforme en [y_α, y_β] (β < 1). |
| **2. Separación y multiplicadores** (l. 121–129) | **Correcto.** A es convexo, porque E g² es convexa y C es un cono convexo. A ∩ B = ∅. La separación en ℝ³ da q, r ≥ 0 (B no está acotado en b → −∞ ni en τ → +∞). Para el caso r = 0 se usa la condición de Slater con g = (1+δ)y, que exige m₂ > 2, que está en la hipótesis. La holgura complementaria sale de evaluar en g*. Además g* maximiza L sobre todo C. |
| **3. Primer orden** (l. 131–141) | **Correcto.** Las direcciones admisibles son g* + t(y−c)_+ con t ≥ 0, que dan ψ ≤ 0, y (1+t)g* con t de los dos signos, que da ∫ψ dν* = 0. Las derivadas son R' = −(β−α)^{-1}∫_{máx(c,y_α)}^{y_β} e^{−y}, que es continua (así ψ ∈ C¹); R'' = e^{−c}1_{(y_α,y_β)}/(β−α); y h'' = g*(c)e^{−c}. Por lo tanto ψ'' = e^{−c}φ, con saltos de +1/(β−α) en y_α y de −1/(β−α) en y_β. φ es no creciente en cada tramo porque g* es no decreciente y η > 0. |
| **4. Caso η = 0** (l. 143–146) | **Correcto.** El maximizador del Teorema 1 es único (r(c) < r(c*) si c ≠ c*), y su E g² vale 2e^{κ−1} (con κ > 1) o 2 (con g = y). |
| **5(i). Sin contactos en [y_β, ∞)** | **Correcto.** g* → ∞ implica φ → −∞. Una función cóncava con límite finito es no decreciente, así que un contacto forzaría ψ ≡ 0, lo que contradice φ < 0 más adelante. Si φ(y_β+) > 0, también φ(y_β−) > 0. Entonces ψ es estrictamente convexa en un entorno de y_β y en la parte convexa a la derecha, y no puede tener un máximo ahí. |
| **5(ii). Sin contactos en [y_α, y_β)** | **Correcto.** En un contacto interior, φ(c₀) ≤ 0. Por la monotonía y el salto en y_β, φ ≤ 0 en [c₀, ∞) y φ ≤ −1/(β−α) en (y_β, ∞). Con ψ'(c₀) = 0 y ψ cóncava, ψ ≡ 0, absurdo. El caso c₀ = y_α también está bien. (Si α = 0, entonces y_α = 0 y κ < 1: es el régimen 1, así que no hay conflicto con "0 < c < y_α".) |
| **5(iii). A lo sumo un contacto en (0, y_α)** | **Correcto.** Se aplica a dos puntos del **soporte** (que son contactos). ψ es cóncava entre ellos, así que ψ ≡ 0, φ ≡ 0 y g* es constante. Como g* es convexa y no decreciente, g* ≡ 0 en [0, c₀'], es decir ν*([0, c₀')) = 0. Eso contradice que c₀ esté en el soporte. |
| **6. κ−2 ≤ c₁ ≤ κ−1** (l. 167–170) | **Correcto.** Para c ≥ c₁, e^c h* es afín en c, porque K(c,0) y K(c,c₁) son e^{−c} por un polinomio de grado 1. Por tangencia, r'(c₁) = B > 0, y de ahí c₁ < κ−1 (estricto). Como Ψ ≤ 0 a la derecha, r''(c₁) ≤ 0, y de ahí c₁ ≥ κ−2. |

### (b) Reducción unidimensional — **correcta**

Q es creciente en u, y Q(c,0) = 2 < m₂, así que la restricción es u ≤ (raíz de la cuadrática), con tope en 1. La implementé por fuerza bruta (2·10⁵ valores de c) y coincide con las fórmulas de (c) a 10⁻⁶ en 6 pares (α,β), con κ entre 0,61 y 5,35, y 8 valores de m₂ entre 2,05 y 60.

### (c) Los tres regímenes

| Régimen | Veredicto |
|---|---|
| **1.** Si κ ≤ 1 o m₂ ≥ 2e^{κ−1}, V = Teorema 1 | **Correcto**, por el paso 4. Con "=" no se alcanza si m₂ > 2e^{κ−1} (salvedad 1). |
| **2.** V = (m₂/2)(κ − ln(m₂/2)) en max(2, 2e^{κ−2}) ≤ m₂ ≤ 2e^{κ−1} | **Correcto, con un certificado autocontenido** (paso 8). Repetí el álgebra: a − b = bc₁ (con κ − 1 = 2η + c₁), así que Ψ' = be^c(c₁−c) ≥ 0 en [0,c₁]. En [c₁, y_α] r es cóncava y queda por debajo de su tangente. En [y_α, ∞) r es no creciente y la recta es creciente. La cota de Cauchy–Schwarz E[g g*] ≤ √(m₂·m₂) es correcta. **Numérico:** en 4 casos calculé Ψ por cuadratura (h* integrada, no con la fórmula de K): max Ψ ≤ 0 en [0, y_β + 6], y RVaR(g*) = λ + 2ηm₂ = (m₂/2)(κ − ln(m₂/2)) a 10⁻⁸. El extremo tiene átomo en 0, así que es un máximo sólo en la convención de Barlow–Proschan (dicho en la l. 92). |
| **3.** Régimen mixto | **Correcto, y bien acotado.** Lagrange en el interior: ∂_uQ > 0. La condición uD'∂_uQ = D∂_cQ es lineal en u y da ū. Verifiqué con sympy y a mano que numerador y denominador coinciden en c = κ−2, así que ū = 1 y empalma con (c) 2. En c = κ−1 el numerador vale −D < 0, así que existe c₀ con ū(c₀) = 0. Que u = 1 ni u = 0 sean posibles está bien excluido por los pasos 6 y 4. **Numérico:** ū ∈ (0,1) en (κ−2, c₀), y M es estrictamente decreciente, en 120 valores de κ ∈ [2,05; 12]. **Salvedad sobre la monotonía de M:** está bien acotada. El maximizador existe (paso 1) y tiene que ser un (c, ū(c)) con M(c) = m₂ y c ∈ [κ−2, κ−1], así que "V = máx sobre las raíces" es un enunciado demostrado. Sólo la unicidad de la raíz es [N]. Sugiero agregar que (b) ya da V sin necesidad de la monotonía. |

### (d) Numérica independiente — **todo concuerda**

El programa convexo es propio: g = Σν_j(y−c_j)_+ con ν ≥ 0, quiebres cada 0,02 en [0, y_β+1] más y_α, media lineal, y E g² = νᵀKν ≤ m₂. Lo resolví con planos de corte de Kelley y linprog, que dan una cota superior. La cota inferior sale de una g factible, obtenida mezclando con y.

| (α, β) | m₂ | régimen | fórmula | programa |
|---|---|---|---|---|
| (0,3; 0,6) | 3 | 1 | 0,61052 | 0,61052 |
| (0,5; 0,9) | 2,2 | 2 | 1,31503 | 1,31499 |
| (0,5; 0,9) | 2,5 | 2 | 1,33456 | 1,33452 |
| (0,5; 0,9) | 4 | 1 | 1,33748 | 1,33742 |
| (0,9; 0,99) | 2,5 | 3 | 3,59819 | 3,59819 |
| (0,9; 0,99) | 4 | 3 | 4,74637 | 4,74637 |
| (0,9; 0,99) | 8 | 2 | 6,64179 | 6,64173 |
| (0,9; 0,99) | 20 | 1 | 7,74264 | 7,74246 |
| (0,95; 0,975) | 3 | 3 | 4,49880 | 4,49879 |
| (0,95; 0,975) | 12 | 2 | 9,06495 | 9,06481 |
| (0,8; 0,95) | 2,3 | 3 | 2,30872 | 2,30872 |
| (0,8; 0,95) | 3,5 | 2 | 2,77852 | 2,77851 |

El programa nunca supera la fórmula. La pequeña diferencia en los regímenes 1 y 2 viene de que el quiebre óptimo, ln(m₂/2) o κ−1, no cae en la grilla.

### (e) Correcciones de la revisión 1 — **aplicadas**

| Corrección | Dónde quedó |
|---|---|
| Alcance ("sólo media"; media y varianza como [C] hasta revisar) | Párrafo "Alcance" de PRUEBA §0 y README |
| Dos convenciones de DFR | PRUEBA l. 45–47 y README l. 5 |
| Finitud en el Corolario | PRUEBA, Corolario |
| DFRA como esbozo, no [D] | PRUEBA l. 77 |
| Observación sobre 𝓕* | PRUEBA, "Comparación con IFR" |
| Encuadre de la novedad | README, Novedad |

## Observaciones

- **R1 (l. 96 y l. 101).** Agregar que, con la restricción de la fuente (E X² = m₂ con igualdad), en el régimen 1 el sup no se alcanza si m₂ > 2e^{κ−1}.
- **R2 (l. 108–110).** Decir que (b) da V exactamente sin la monotonía de M, y que lo único [N] es la unicidad de la raíz.
- **R3 (l. 199, pendientes).** "El inf con varianza sigue siendo 0 para β < 1" es plausible: se puede subir E g² con colas lejanas. Pero falta escribirlo; está bien marcado como pendiente.
- **R4 (rótulo del README y de §3).** Con esta revisión, el Teorema 2 puede pasar a [D, N] revisado. Sólo la unicidad de la raíz en (c) 3 queda [N].

## Veredicto global

| Parte | Veredicto |
|---|---|
| (a) | Correcta [D] |
| (b) | Correcta [D] |
| (c) 1 y (c) 2 | Correctos [D]. (c) 2 tiene un certificado KKT verificado. |
| (c) 3 | Correcto [D] como "máximo sobre las raíces"; la unicidad es [N] y está bien acotada. |

Falta la observación de alcanzabilidad con "=" en el régimen 1.
