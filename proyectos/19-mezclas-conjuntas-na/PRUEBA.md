# Proyecto 19: resultados

Marcas: [D] demostrado, [N] numérico, [C] conjetura, [F] está en la fuente (no es nuestro).

Notación: X^Π = (X_{Π(1)}, …, X_{Π(n)}), con Π una permutación uniforme independiente de X. Si X es una JM con marginal F, X^Π es una JM intercambiable con marginal F.

## 1. Lo que ya se sabe
- **[F] n ≤ 3.** Si F admite una n-JM NA con n ≤ 3, entonces X^Π es NA (Koike–Lin–Wang, TeX de arXiv:2204.11438v4, proposición después de `\end{document}`). En toda bipartición hay un bloque de un solo elemento, y E[f(X^Π_A) | Π] no depende de Π cuando |A| = 1.
- **[F] Gaussianas.** Para vectores gaussianos, NA ⇔ NCD (Prop. 1(a) de la fuente). La JM gaussiana intercambiable con correlaciones −1/(n−1) es NCD, y por lo tanto NA.
- **Consecuencia para n = 4 [D].** El mismo argumento muestra que, si X es NA, en X^Π sólo pueden fallar las desigualdades con |A| = |B| = 2. Por simetría basta A = {1,2}, B = {3,4}. Para (U, V) superiores:
  Cov_{U,V}(X^Π) ≤ (1/24) Σ_π [P(X_{π(1,2)} ∈ U) P(X_{π(3,4)} ∈ V)] − ū·v̄,
  donde ū y v̄ son los promedios en π. Es decir, el exceso está acotado por una covarianza "entre emparejamientos" de las probabilidades de los pares complementarios.

## 2. Casos fáciles en los que la respuesta es sí
- **Prop. 2 [D]. F con dos puntos.** Si F está en {a < b} y es n-completamente mixable, entonces P(b) = k/n para un entero k. La ley uniforme sobre las posiciones de los k valores b (la ley de permutaciones del vector con k veces b y n − k veces a) es una JM intercambiable y NA (Joag-Dev–Proschan 1983, ley de permutaciones). No hace falta suponer que exista una JM NA.
- **Prop. 3 [D]. F con masas múltiplos de 1/n.** Si F es la empírica de un vector v ∈ ℝⁿ, la ley de permutaciones de v es una JM intercambiable y NA (mismo argumento).
- **Prop. 4 [D]. Leyes producto condicionadas no dan contraejemplos.** Sea X ∝ Π_i r_i(x_i) en {x ∈ Gⁿ : Σx = c}, con G finito y r_i > 0. Es la construcción de Joag-Dev–Proschan (Thm 2.6): si las r_i son log-cóncavas, X es NA. Si además las marginales de X son iguales, X es intercambiable.
  - *Prueba.* Las leyes de esa forma son una familia exponencial en {Σx = c}, con estadísticos suficientes 1{x_i = v}. En una familia exponencial, los parámetros de media (aquí, las marginales) determinan la ley. La ley permutada X^π es de la misma forma (con r_{π(i)}) y tiene las mismas marginales, porque son todas iguales. Entonces X^π = X en ley para todo π. □
  - Consecuencia: esta fuente de JM NA (la única general que conocemos) sólo produce JM que ya son intercambiables.

## 3. Búsqueda numérica de un contraejemplo (n = 4)
- `exp01`: F simétrica en {0,1,2}, con X = (Y, 2−Y, Y′, 2−Y′) y pares contramonótonos independientes (es NA y no intercambiable). X^Π es NA para q = 1/40, …, 19/40 [N]. La fibra intercambiable (un segmento) tiene un subintervalo NA en todos los casos.
- `exp02` y `exp04`: maximización de la peor covarianza (2,2) de X^Π sujeta a "X es JM NA con marginales iguales" (SLSQP con todas las desigualdades NA, o con planos de corte y un oráculo exacto para las (1,3)). Resultados en INTENTOS.

## 4. Sin suma constante el simetrizado puede dejar de ser NA [D, certificado exacto]
**Prop. 5.** Sea G la ley en {0,1,2}² simétrica, con diagonal nula, dada por
G(0,1) = G(1,0) = G(1,2) = G(2,1) = a y G(0,2) = G(2,0) = b, con 4a + 2b = 1.
Sea X = (Y_1, Y_2, Y_3, Y_4), con (Y_1,Y_2) y (Y_3,Y_4) independientes y ambos con ley G.
- (i) Las cuatro marginales son iguales: (a+b, 2a, a+b).
- (ii) G es NA ⇔ a ≤ (√2 − 1)/2. Por lo tanto X es NA en ese rango (unión de familias NA independientes, Joag-Dev–Proschan P7).
- (iii) X **no** es una JM.
- (iv) Para A = {1,2}, B = {3,4}, U = {(2,2)} y V = {x ≥ 1, y ≥ 1}:
  Cov(1_U(X^Π_A), 1_V(X^Π_B)) = (2/3)·[a² − (a+b)²·((2a)/3 + (2/3)(1−a−b)²)].
  En a = 41/200 (b = 9/100) vale 3110039/3600000000 > 0. Entonces X^Π no es NA.

*Prueba.* (i) es inmediato.

(ii) En dos coordenadas basta mirar los cuadrantes P(X ≥ s, Y ≥ t) ≤ P(X ≥ s)P(Y ≥ t).
- Con s = t = 1 queda 2a ≤ ((1+2a)/2)², que equivale a (2a−1)² ≥ 0.
- Con (s,t) = (1,2) o (2,1) queda a ≤ (1+2a)(1−2a)/4, que equivale a 4a² + 4a − 1 ≤ 0.
- Con s = t = 2 queda 0 ≤ ….

(iv) Π elige el par de X que cae en A.
- Con probabilidad 1/3 es {1,2} o {3,4}. Ahí P(U) = G(2,2) = 0, así que no aporta a P(U ∩ V).
- Con probabilidad 2/3 es un par cruzado, y las coordenadas son independientes.
- En un par cruzado, U ∩ V exige que los dos elegidos valgan 2 y que sus compañeros valgan ≥ 1. Como G(2,2) = 0, los compañeros valen 1, con probabilidad a cada uno.
- De ahí P(U ∩ V) = (2/3)a², P(U) = (2/3)(a+b)² y P(V) = (1/3)(2a) + (2/3)(1−a−b)². □

La cuenta exacta de todo el criterio NA de X (todas las biparticiones y superiores) y del testigo está en `experimentos/exp07_certificado_sinJM.py` y su salida. Con a = 1/5 el simetrizado sí es NA: la falla aparece sólo cerca del borde a ≤ (√2−1)/2.

**Lectura.** Con marginales iguales, la NA no se preserva por simetrización en n = 4. (La Prop. 6 muestra que tampoco se preserva con suma constante.)

## 5. Funciones de prueba lineales y de sumas (n = 4, cualquier JM) [D]
Sea X una JM con marginales iguales, varianza σ² y n = 4. Sean A = {1,2} y B = {3,4}.
- **Lineales.** Para f = αx_1 + βx_2 y g = γx_3 + δx_4, con coeficientes ≥ 0, se tiene Cov(f(X^Π_A), g(X^Π_B)) = (α+β)(γ+δ)·σ̄ ≤ 0. Aquí σ̄ = −σ²/3 es el promedio de las covarianzas fuera de la diagonal. El término "entre permutaciones" se anula porque las medias de f(X_P) no dependen del par. No hace falta NA.
- **Funciones de las sumas.** Para f = φ(x_1 + x_2) y g = ψ(x_3 + x_4), con φ y ψ crecientes: en toda permutación X^Π_3 + X^Π_4 = c − (X^Π_1 + X^Π_2). Entonces g = ψ(c − S) es decreciente en S = X^Π_1 + X^Π_2, y Cov(φ(S), ψ(c − S)) ≤ 0 por la desigualdad de Chebyshev. No hace falta NA.
- **Pares complementarios.** En una JM con n = 4, S_P y S_{Pᶜ} = c − S_P tienen la misma ley salvo reflexión, y Cov(X_1,X_2) = Cov(X_3,X_4). Es justo la estructura que en la Prop. 5 genera el término positivo "entre emparejamientos". Por eso la Conjetura C no sale de la cota del §1: hace falta usar la holgura dentro de cada emparejamiento.

## 6. La Conjetura C es falsa: la simetrización no preserva NA ni siquiera en una JM [D, certificado exacto]
**Prop. 6.** Existe una 4-JM X con valores en {0,…,4}, suma 8 y marginales idénticas, que es NA y cuyo simetrizado X^Π no es NA.
- **Ley exacta:** 36 átomos racionales, en `experimentos/exp08_mejor_n4_0-1-2-3-4_c8_a2_ley_exacta.txt`.
  - Marginal F = (170843359/10⁹, 26201339/125000000, 119545929/500000000, 26201339/125000000, 170843359/10⁹), simétrica alrededor de 2.
  - Hallada por `exp08` (objetivo "mecanismo"). Racionalizada con corrección exacta de marginales en `exp10`.
- **X es NA**, verificado exacto en `certificar_n4.py`:
  - todas las biparticiones;
  - (1,3) con el máximo exacto sobre superiores de {0,…,4}³, por programación dinámica sobre rebanadas;
  - (2,2) por enumeración completa de los 250 × 250 pares de superiores no triviales.
  - Peor covarianza = 0.
- **Testigo para X^Π** (A = {1,2}, B = {3,4}): U = {x_1 ≥ 3, x_2 ≥ 3} y V = {x_3 ≥ 1, x_4 ≥ 1}.
  - P(U) = 130454071/1500000000, P(V) = 132695111/200000000, P(U∩V) = 57933367/1000000000.
  - Cov = 69392668253119/3·10¹⁷ ≈ 2,31·10⁻⁴ > 0.
  - Esta cuenta se rehízo de forma directa, sin el certificador, en `exp10_testigo_directo.py`.
- **Mecanismo:** el mismo de la Prop. 5.
  - Si un par vale ≥ 3 en las dos coordenadas, el par complementario suma ≤ 2, así que V exige que valga exactamente (1,1).
  - La ley de X pone esos eventos en emparejamientos distintos, y al mezclar aparece la covarianza positiva "entre emparejamientos".

**Lectura.** La prueba de la Prop. 2 de la fuente (y la de n ≤ 3) simetriza. Para NA con n ≥ 4 ese camino no sirve en general: la simetrización de una JM NA puede no ser NA. La pregunta de la fuente puede seguir teniendo respuesta afirmativa con otra construcción.

**Prop. 7 [D, exacto].** Para esa misma F hay una JM intercambiable NA (`exp12`). Es la mezcla de las ocho leyes de órbita con suma 8, con pesos racionales explícitos. Su peor covarianza exacta es 0. Entonces esta F **no** es un contraejemplo a la pregunta de Koike–Lin–Wang: lo que falla es la simetrización, no la existencia.

## 7. Marginales completamente mixables sin ninguna JM NA [D]
**Prop. 8.** Sean n = 4 y F con soporte en {0,1,3}, con F(0) = w/2, F(1) = 3(1−w)/4 y F(3) = w/2 + (1−w)/4, donde 0 < w < 1. Toda F con soporte en {0,1,3} y media 3/2 es de esta forma.
- F es 4-completamente mixable.
- Si w < 24/25, F no admite **ninguna** 4-JM NA (intercambiable o no).

*Prueba.*
- **Forma de las JM.** Una JM con valores en {0,1,3} y suma 6 sólo toma permutaciones de (3,3,0,0) y de (3,1,1,1).
  - Que P(X_i = 1) sea igual para todo i obliga a que el 3 de (3,1,1,1) caiga en cada lugar con la misma probabilidad (1−w)/4. Aquí w es la probabilidad total de (3,3,0,0).
  - Los pesos de (3,3,0,0), vistos como pesos en las aristas de K₄ (el par de lugares de los 3), tienen todos los grados iguales, porque P(X_i = 3) no depende de i. En K₄ eso obliga a pesos iguales en aristas opuestas.
  - Entonces la JM elige con probabilidades (q_1, q_2, q_3) una partición {P, Pᶜ} en dos pares, y pone los 0 en P o en Pᶜ con probabilidad 1/2 cada uno.
  - Existe: por ejemplo, la intercambiable con q = (1/3, 1/3, 1/3).
- **La covarianza positiva.** Sea {P, Pᶜ} la partición con q mínimo, de modo que q ≤ 1/3. Sea G_P = {ninguna coordenada de P vale 0}, que es creciente en X_P.
  - P(G_P ∩ G_{Pᶜ}) = P(el vector es (3,1,1,1)) = 1 − w.
  - P(G_P) = P(G_{Pᶜ}) = (1 − w) + wq/2.
  - Por lo tanto Cov(1_{G_P}, 1_{G_{Pᶜ}}) = (1−w) − (1−w+wq/2)² ≥ (1−w) − (1 − 5w/6)² = w(24 − 25w)/36 > 0. □
- **Numérico.** Lo mismo vale por reflexión para el soporte {0,2,3}. Coincide con `exp19` y `exp19b`: el mínimo de la peor covarianza sobre todas las JM es exactamente el valor intercambiable w(24−25w)/36 (por ejemplo, 0,1597 en w = 1/2).

**Lectura.**
- La pregunta de la fuente es no trivial justamente porque existen F completamente mixables sin JM NA.
- En todos los F "fuera de E" que encontró el muestreo (`exp17`), la marginal tiene un hueco en el soporte ({0,1,3} o {0,2,3}), y por la Prop. 8 tampoco están en N.
- En todos los F con soporte completo que se probaron hay una JM intercambiable NA [N]:
  - `exp17`: {0,1,2,3}, 6 muestras con soporte completo;
  - `exp16`;
  - `exp18`: vecinos de la F de la Prop. 6;
  - `exp11` y `exp12`.
