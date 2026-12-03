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
