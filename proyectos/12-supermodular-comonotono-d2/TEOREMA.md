# Proyecto 12 — La cota comonótona en orden supermodular vale en dimensión 2 sin media finita

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas, buscar literatura y llevar la demostración a Lean.

Etiquetas: **[D]** demostrado en papel · **[L]** verificado en Lean · **[N]** numérico · **[C]** conjetura.

## 1. La pregunta (Côté–Wang, *On convex order and supermodular order without finite mean*, IME 128 (2026) 103234, arXiv:2502.17803)

φ: ℝ^d → ℝ es supermodular si φ(x) + φ(y) ≤ φ(x∧y) + φ(x∨y). El paper define tres órdenes (Def. 3):
- X ≤_sm Y si E φ(X) ≤ E φ(Y) para toda φ supermodular con las dos esperanzas **bien definidas**;
- ≤_sm^† si se piden las dos esperanzas **finitas**;
- ≤_sm^◇ si se pide φ acotada y continua a derecha.

Lo que muestra el paper:
- (Ej. 1 y Prop. 6) En d ≥ 3, X ≤_sm X^co **falla**, incluso con X acotado: el contraejemplo es una φ separable que no es integrable en cada sumando.
- (Prop. 5) En d = 2, (X^ct, Y^ct) ≤_sm^◇ (X, Y) ≤_sm^◇ (X^co, Y^co).

Lo que el paper deja abierto:
- (Introducción) "many questions remain open, including whether (1.2) holds when d = 2";
- (Sec. 5) "it is unclear to us whether [la cadena de la Prop. 5] also holds for ≤_sm or ≤_sm^†";
- (tras el Teo. 7) si X^ct ≤_sm X vale sin pedir 3 componentes no degeneradas.

## 2. Teorema [D] (núcleo determinístico [L])

**Teorema.** Sean X, Y variables aleatorias cualesquiera, sin supuestos de momentos, y φ: ℝ² → ℝ supermodular y Borel. Si E φ(X, Y) y E φ(X^co, Y^co) están bien definidas, entonces

  E φ(X, Y) ≤ E φ(X^co, Y^co).

Es decir, (X, Y) ≤_sm (X^co, Y^co) en (L⁰)², y por lo tanto también vale para ≤_sm^†. Simétricamente, (X^ct, Y^ct) ≤_sm (X, Y).

*Prueba.*

**Paso 0 (reducción a una sola cadena).**
- Sean F y G las distribuciones de X e Y, y σ(s) = 1/(1 + e^{−s}).
- ψ(s, t) := φ(F^{-1}(σ(s)), G^{-1}(σ(t))) es supermodular y Borel en ℝ², porque se compone con funciones no decrecientes en cada coordenada.
- Por la transformada distribucional de Rüschendorf, en un espacio ampliado hay (U, V) con marginales uniformes y X = F^{-1}(U), Y = G^{-1}(V) c.s.
- Sean S = σ^{-1}(U) y T = σ^{-1}(V). Si W es uniforme y R = σ^{-1}(W), entonces (F^{-1}(W), G^{-1}(W)) es la versión comonótona.
- Con esto, E φ(X,Y) = E ψ(S,T) y E φ(X^co,Y^co) = E ψ(R,R), con S, T y R de la misma ley.

**Paso 1 (potenciales; Lean: `existen_potenciales`).** Existen a, b: ℝ → ℝ **Borel** tales que

  ψ(u, v) ≤ a(u) + b(v) para todo (u, v),  y  ψ(u, u) = a(u) + b(u).

- Construcción: sea K(u, v) = ψ(u, v) − ψ(v, v). Se define a(u) como el supremo de Σ K(y_{i+1}, y_i) sobre las cadenas finitas 0 = y₀, …, y_k = u, y b(v) = ψ(v, v) − a(v).
- **Todo ciclo tiene suma ≤ 0** (`cyc_nonpos`). Si m es el máximo del ciclo y a, c son sus vecinos, la supermodularidad da K(c, m) + K(m, a) ≤ K(c, a); se saca m y se sigue por inducción. Por eso a es finita.
- Agregando un paso a una cadena se obtiene a(u) ≥ a(v) + K(u, v), que es la desigualdad pedida (`pot_paso`, `potencial`).
- **Medibilidad.** u ↦ a(u) − ψ(u, 0) es no decreciente en [0, ∞) y no creciente en (−∞, 0] (`g_mono`, `g_anti`; cada paso es un incremento de rectángulo). Como las funciones monótonas son Borel, a es Borel (`pot_medible`, `b_medible`).

**Paso 2 (Simons).**
- Si E ψ(S,T) = −∞, o si E ψ(R,R) = +∞, no hay nada que probar.
- Si no, ψ(S,T)⁻ es integrable. Como a(S) + b(T) ≥ ψ(S,T), también (a(S) + b(T))⁻ es integrable, y E[a(S) + b(T)] está bien definida, con E[a(S) + b(T)] ≥ E ψ(S,T).
- Además a(R) + b(R) = ψ(R,R) tiene esperanza bien definida.
- Como a(S) =d a(R) y b(T) =d b(R), el **corolario de Simons** (Simons 1977; Côté–Wang, Cor. 1, demostrado en L⁰) da E[a(S) + b(T)] = E[a(R) + b(R)]. Ese corolario dice que si dos sumas de dos variables tienen las mismas marginales y las dos esperanzas están bien definidas, las esperanzas coinciden.
- Entonces E φ(X,Y) = E ψ(S,T) ≤ E[a(S) + b(T)] = E ψ(R,R) = E φ(X^co, Y^co). ∎

**Cota inferior.** χ(u, v) := −ψ(u, −v) es supermodular. Aplicando el teorema a χ, con el par (S, −T), sale E φ(X^ct, Y^ct) ≤ E φ(X, Y), con las mismas condiciones de buena definición.

## 3. Consecuencias [D]

1. **La Prop. 5 del paper vale para ≤_sm y ≤_sm^†,** no sólo para ≤_sm^◇. Esto responde la pregunta de la introducción y la de la Sec. 5.
2. **X^ct ≤_sm X vale en toda dimensión d, siempre que exista una versión contramonótona.** El Teo. 7 del paper cubre el caso con ≥ 3 componentes no degeneradas. Con 2, se fijan las constantes y φ restringida es supermodular en dos variables, así que se aplica el teorema anterior. Con ≤ 1, la ley no depende del acoplamiento.
3. **Por qué d = 3 es distinto.** El Paso 1 se generaliza a d variables (potenciales separables a₁ + … + a_d). Lo que falla es el Paso 2: Simons es falso para tres sumandos (Ej. 1 del paper). La frontera d = 2 / d = 3 del paper es exactamente la frontera de Simons. Esto último es una observación, no un teorema.

## 4. Lo que sigue abierto [C]

El paper pregunta además si ≤_sm, ≤_sm^† y ≤_sm^◇ (equivalente a la concordancia) coinciden en (L⁰)². El teorema lo resuelve para los pares extremos: ser comonótono o contramonótono contra cualquier (X, Y). No dice nada de dos pares concordantes cualesquiera, porque ahí no hay un soporte-cadena que dé potenciales con igualdad.

*Sobre "φ Borel".* La pedimos para que a(S) y b(T) sean variables aleatorias: el Paso 1 da a medible sólo si ψ lo es (`pot_medible` usa la medibilidad de la sección ψ(·, 0) y de la diagonal). El paper no la pide en la Def. 3 (dice "all supermodular functions"), aunque está implícita para que E φ(X) tenga sentido.

## 5. Verificación

- [L] `lean/Potenciales.lean` compila sin `sorry` y sólo usa axiomas estándar. Cubre:
  - el reordenamiento cíclico (`cyc_nonpos`);
  - la existencia de potenciales Borel con igualdad en la diagonal, para toda ψ supermodular y medible en ℝ² (`existen_potenciales`).
- Fuera de Lean quedan la reducción por cuantiles, la transformada distribucional y el corolario de Simons. Este último está demostrado en el paper, pero no está en Mathlib.
- [N] Aviso: la primera corrida de `exp01` dio 6 "fallas" que eran falsos positivos de punto flotante (Bellman-Ford cortado por `allclose` relativo con valores grandes). Con rondas completas, 0 fallas. Los chequeos numéricos con colas Cauchy son sensibles a la tolerancia.
- [N] `exp01`: 400 grillas con ψ supermodular al azar y partes separables con colas Cauchy. En las 400 se cumplen la potencial y la igualdad en la diagonal, la monotonía de g y la desigualdad para permutaciones.

## 6. Novedad (rebajada tras la revisión del 02/12/2026)

- **El paso de Simons no es una idea nueva.** Es en esencia el argumento de truncación de Schachermayer–Teichmann (2009, Prop. 2.1) y de Beiglböck–Goldstern–Maresch–Schachermayer (2009, Prop. 1.5, arXiv:0802.0646): un plan c-cíclicamente monótono es óptimo aunque los potenciales no sean integrables.
- **Lo nuestro:** cerrar la pregunta explícita de Côté–Wang (d = 2, ≤_sm y ≤_sm^†), con costos no acotados inferiormente y esperanzas sólo bien definidas; y el corolario X^ct ≤_sm X en toda dimensión.
- **Pendiente para Amadeo (antes de cualquier afirmación pública):** revisar Cambanis–Simons–Stout (1976, Z. Wahrsch. verw. Gebiete 36), que trata desigualdades de este tipo para funciones supermodulares y podría contener el resultado. Está detrás de un muro de pago.
- Citas del paper en OpenAlex (02/12/2026): 9; ninguna trata la cota supermodular en d = 2.

## 7. Cambanis–Simons–Stout (1976), por fuentes abiertas (2026-12-03)

- No se leyó el original (acceso pago). Su teorema principal aparece reformulado en Kołodziejek, *On perpetuities with light tails*, Adv. Appl. Probab. 50(4) (2018), Teo. 2.2 de la versión arXiv:1711.08912:
  - f continua y supermodular en ℝ²;
  - (X, Y) y (X′, Y′) con las mismas marginales y P(X ≤ x, Y ≤ y) ≤ P(X′ ≤ x, Y′ ≤ y);
  - **si E f(X, y₀) y E f(x₀, Y) son finitas para algún x₀, y₀**, entonces E f(X, Y) ≤ E f(X′, Y′), siempre que las esperanzas existan, aunque sean infinitas.
- Consecuencia: con esa condición de integrabilidad de las secciones, la cota comonótona y la contramonótona en d = 2 ya están en CSS (para f continua).
- Nuestro teorema elimina la condición sobre las secciones (y pide φ Borel en vez de continua), sólo en la comparación con los extremos. Ejemplo [D]: la ley p_n = 1/(n(n+1)), el acoplamiento de renovación y φ = x − y + 1{x ≥ 2, y ≥ 2} dan E φ = 1/3 ≤ 1/2, ambas finitas, con E φ(X, y₀) = ∞ para todo y₀.
- El reporte técnico de Cambanis–Simons (Mimeo Series 1263, NCSU) describe el teorema 1 de CSS como válido para "quasi-monotone functions ... for which the expectations ... are defined and which satisfy certain minor regularity conditions". No da las condiciones exactas.
- **Sigue pendiente para Amadeo:** leer el original. Puede haber variantes del teorema con otras condiciones.
