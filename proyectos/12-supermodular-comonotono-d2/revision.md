# Revisión independiente — proyecto 12 (Côté–Wang, cota comonótona supermodular en d = 2)

**Fecha:** 2026-12-02. **Revisor:** referee adversarial independiente (IA usada como herramienta de revisión, a pedido de Amadeo).
**Objeto:** `TEOREMA.md` (80 líneas; las referencias `l. N` son a ese archivo), `README.md` y `lean/Potenciales.lean`.
**Fuentes que leí:**
- La fuente LaTeX de arXiv:2502.17803 (v3, tar del 27/02/2026, `main.tex`): introducción, Ej. 1, Teo. de sumas (`th:CX`), Cor. de Simons (`coro:Simons`), §5 entera (Def. de los tres órdenes, Props. de concordancia y de ⋄, Teo. contramonótono `th:counter-SM`) y la prueba del teorema para d ≥ 3.
- Para la novedad, Beiglböck–Goldstern–Maresch–Schachermayer, *Optimal and better transport plans* (arXiv:0802.0646; J. Funct. Anal. 2009), §1.2 y §3.
- No pude leer Cambanis–Simons–Stout (1976): el acceso es pago.

**Numérica:** escribí `experimentos/revision.py` sin abrir `exp01_potenciales.py`.

## Veredicto por afirmación

| Afirmación | Veredicto |
|---|---|
| La pregunta abierta está planteada así en el paper (l. 7–21) | **Sí.** Ver §1. Con una salvedad sobre medibilidad. |
| Paso 0: reducción por cuantiles a una cadena | **Correcto.** |
| Paso 1: potenciales de Rockafellar (finitos, Borel, ψ ≤ a ⊕ b, igualdad en la diagonal) | **Correcto.** |
| Paso 2: el Cor. 1 (Simons) se aplica tal cual, con potenciales no integrables | **Correcto.** El Cor. 1 del paper está enunciado y probado para esperanzas bien definidas, posiblemente infinitas. |
| Convenciones de esperanza extendida | **Correctas**, incluidos los casos triviales ±∞. |
| Cota inferior (contramonótona) | **Correcta.** |
| Corolario "X^ct ≤_sm X en toda dimensión" | **Correcto.** |
| Contraejemplos con colas pesadas | **No encontré ninguno.** P2–P4 muestran por qué el mecanismo de d = 3 no se traslada. |
| Lean `Potenciales.lean` | **Compila** sin `sorry`, con axiomas `propext`, `Classical.choice`, `Quot.sound`. **Es fiel.** |
| Novedad (l. 76–80) | **Hay que matizarla.** El Paso 2 es el argumento de truncamiento de Schachermayer–Teichmann y Beiglböck et al. (2009). Ver §6. |

**Conclusión.** La prueba es correcta. **(X, Y) ≤_sm (X^co, Y^co) y (X^ct, Y^ct) ≤_sm (X, Y) valen en (L⁰)² para φ supermodular Borel**, y la pregunta abierta de Côté–Wang queda respondida afirmativamente. Que φ sea Borel es la lectura estándar; ver la salvedad (a).

## 1. La pregunta, tal como está en el paper
- **Introducción** (`main.tex` l. 302): "many questions remain open, including whether (1.2) holds when d = 2". Allí, (1.2) es la desigualdad E φ(X) ≤ E φ(X^co) para toda φ supermodular "such that the two expectations are finite". Es decir, la versión ≤_sm^†.
- **§5, tras la Prop. de ⋄** (l. 861): "it is unclear to us whether (5.x) also holds for ≤_sm or ≤_sm^†".
- **Tras el Teo. contramonótono** (l. 926–930): no saben si X^ct ≤_sm X vale sin pedir 3 componentes no degeneradas. Dicen que "it boils down to whether the relations in Proposition [sm-main] hold for ≤_sm and ≤_sm^†".
- **Definición del orden:** Φ_sm^d es "el conjunto de todas las funciones supermodulares en ℝ^d" y ≤_sm pide que "las dos esperanzas estén bien definidas". Coincide con l. 10–12.
- Lo que TEOREMA §1 atribuye al paper coincide con lo citado arriba.

**Salvedad (a), medibilidad.** El paper **no** exige que φ sea Borel. TEOREMA sí lo exige (l. 25), y la prueba lo necesita: ψ tiene que ser Borel para que a y b lo sean.
- Hay supermodulares no Borel con φ(X, Y) medible. Por ejemplo, φ(x, y) = f(x) − f(y) con f no medible e Y = X, o f invariante bajo una rotación irracional con Y = X + α mod 1.
- En esos casos la parte no medible se cancela y no encontré cómo construir un contraejemplo.
- Lo correcto es enunciar "φ Borel", como hacen TEOREMA y casi toda la literatura, y agregar una frase: el paper no lo pide, y para φ no medibles la pregunta está mal planteada salvo en casos degenerados.

## 2. Ataque a la prueba
**Paso 0 (l. 33–38).**
- ψ(s, t) = φ(F⁻¹(σ(s)), G⁻¹(σ(t))) es supermodular, porque componer con funciones no decrecientes en cada coordenada preserva ∧ y ∨. También es Borel si φ lo es.
- Con la transformada distribucional de Rüschendorf, X = F⁻¹(U) e Y = G⁻¹(V) c.s., donde U y V son uniformes en (0, 1) c.s., así que σ⁻¹ está bien definida.
- El par comonótono es (F⁻¹(W), G⁻¹(W)). Además S, T y R tienen todas la ley logística.
- E φ(X, Y) = E ψ(S, T) por igualdad c.s., y la buena definición se transfiere. **Correcto.**

**Paso 1 (l. 40–47).**
- **Ciclos ≤ 0.** Con m el máximo del ciclo y vecinos a (antes) y c (después), la desigualdad K(m,a) + K(c,m) ≤ K(c,a) es exactamente supermodularidad en los puntos (m, a) y (c, m), cuyo ínfimo es (c, a) y cuyo supremo es (m, m), porque m ≥ a, c. La inducción por longitud es correcta.
- **Finitud.** −∞ < K(u, 0) ≤ a(u) ≤ −K(0, u) < ∞.
- **ψ ≤ a ⊕ b.** a(u) ≥ a(v) + K(u, v) y b(v) = ψ(v,v) − a(v) dan a(u) + b(v) ≥ ψ(u, v). La igualdad en la diagonal es por definición.
- **Medibilidad.** Para 0 ≤ u ≤ u', g(u') − g(u) ≥ K(u',u) − ψ(u',0) + ψ(u,0) ≥ 0, por supermodularidad en el rectángulo [u, u'] × [0, u]. Para u ≤ u' ≤ 0, lo simétrico. Como g es monótona a cada lado, es Borel, y por lo tanto a y b también. **Correcto**: lo rehíce a mano y coincide con `g_mono` y `g_anti`.

**Paso 2 (l. 49–54): el punto delicado.**
- **El Cor. 1 del paper** (`coro:Simons`, l. 646) dice, textualmente: "Consider X, Y, Z, W ∈ L⁰ and suppose X =ᵈ Z and Y =ᵈ W. If E[X+Y] and E[Z+W] are both well-defined, then E[X+Y] = E[Z+W]".
  - Su prueba usa ≤_cx con esperanzas posiblemente infinitas, y el paper lo aclara en l. 655.
  - Revisé el caso E[X+Y] = +∞. Las primas stop-loss dan E[(ct)⁻] ≤ E[(X+Y)⁻] < ∞, así que E[ct] está bien definida. Las funciones x y −x dan E[ct] = E[X+Y] = +∞, y lo mismo con (Z, W).
  - **Se aplica exactamente en la forma usada**, con X = a(S), Y = b(T), Z = a(R) y W = b(R). Las marginales coinciden porque S =ᵈ R =ᵈ T.
- **Buena definición.**
  - Si E ψ(S, T) > −∞ y está bien definida, entonces E ψ(S, T)⁻ < ∞. Como a(S) + b(T) ≥ ψ(S, T), vale E[(a(S) + b(T))⁻] < ∞, así que E[a(S) + b(T)] ∈ (−∞, ∞] y está bien definida.
  - a(R) + b(R) = ψ(R, R) tiene esperanza bien definida por hipótesis.
  - Los casos E ψ(S, T) = −∞ y E ψ(R, R) = +∞ son triviales. **No encontré huecos.**
- **No hace falta integrabilidad de a(S) ni de b(T)**, y en general no la hay; P2 da un ejemplo explícito. Ese es justamente el aporte del Cor. 1.

**Cota inferior (l. 56).** χ(u, v) = −ψ(u, −v) es supermodular. −T tiene ley logística, y la versión contramonótona en coordenadas s es (R, −R) porque σ⁻¹(1 − w) = −σ⁻¹(w). **Correcto.**

## 3. Corolario en toda dimensión (l. 61)
- Con exactamente 2 componentes no degeneradas, se fijan las constantes. La restricción de φ a la sección es supermodular y Borel, y las 2 componentes de X^ct forman un par contramonótono. Así que se aplica el teorema de d = 2.
- Con ≤ 1 componente no degenerada, la ley del vector no depende del acoplamiento.
- Con ≥ 3, es el Teo. contramonótono del paper.
- **Correcto.** Es la misma reducción que el paper usa para sumas en la prueba de su teorema para d ≥ 3 (`main.tex` l. 1502). Hereda la salvedad (a).

## 4. Búsqueda de contraejemplos (numérica propia)
- **P1, potenciales en grillas exactas.** Usé aritmética entera, 300 grillas, incrementos de rectángulo Pareto(0,7) sin media y entradas de hasta 3·10⁷. Hay 0 fallas en: ciclos ≤ 0, ψ ≤ a ⊕ b, igualdad en la diagonal y monotonía de g a cada lado del punto base.
  - **Advertencia metodológica.** Mi primera versión, en punto flotante, dio 21 "ciclos positivos" de hasta 10⁻³. Al revisar, todos los 2- y 3-ciclos medían ≤ 6·10⁻¹⁴: Floyd–Warshall en (max, +) duplica en cada paso los ciclos de +10⁻¹⁴ que deja el redondeo. El autor tuvo el mismo problema con Bellman-Ford (INTENTOS, intento 4). Los controles de este tipo tienen que ser exactos.
- **P2, Simons en el régimen no integrable.** Ley p_n = 1/(n(n+1)) en ℕ, sin media. Acoplamiento "de renovación": n → n+1 con masa p_{n+1} y n → 1 con el resto; sus marginales son p.
  - Con h(n) = n^β, h(X) no es integrable si β ≥ 1. Aun así, E[h(X) − h(Y)] está bien definida si β < 2, porque las partes positiva y negativa son finitas con términos O(n^{β−3}).
  - La suma parcial telescopa exactamente a S_N = −p_{N+1}(h(N+1) − h(1)) → 0, lo verifiqué con Fractions. Entonces E = 0 = valor comonótono, como exige Simons.
  - Si β > 2, las dos partes son infinitas y no está definida.
  - Al sumar −|arctan x − arctan y| (supermodular acotada), E_π φ = −0,0927 ≤ 0 = E_co φ.
  - **Advertencia:** sumar estas series lentas con `mpmath.nsum` da valores falsos, por ejemplo E = −4,29 con β = 1,9. La evaluación correcta es la telescópica.
- **P3, control en d = 3.** Reproduje el Ej. 1 del paper: 2 log 2 = 1,386294361120 > 0. El mecanismo sí rompe la cota con tres sumandos.
- **P4.** 40 casos con acoplamientos de salto j ∈ {1, 2, 3} con retorno, parte separable n^β con β ∈ (0,3; 1,95) e interacción supermodular acotada al azar. No hubo violaciones: el máximo de E_π − E_co fue −0,025.
- **Lectura.** En d = 2, toda la parte separable queda "trabada" por Simons y la interacción es la clásica. Coincide con la observación de l. 62 sobre la frontera d = 2 / d = 3 (bien rotulada como observación).

## 5. Lean (`lean/Potenciales.lean`)
- `lake env lean …` compila sin errores ni `sorry`. `#print axioms` de `existen_potenciales` y `cyc_nonpos` da `[propext, Classical.choice, Quot.sound]`.
- **Fidelidad:**
  - `Supermod` es la condición de rectángulos (x ≤ x', y ≤ y' ⇒ ψ x' y + ψ x y' ≤ ψ x' y' + ψ x y), que en ℝ² equivale a la supermodularidad reticular.
  - `pathSum` es Σ K(y_{i+1}, y_i), y `cyc` le agrega la arista de cierre.
  - `pot` es el `sSup` de las sumas de caminos desde u₀, acotado por `cyc_nonpos`.
  - `Measurable (Function.uncurry ψ)` es Borel en ℝ².
  - `existen_potenciales` es exactamente el Paso 1.
- **Queda fuera de Lean (declarado):** el Paso 0, el Paso 2 (Simons y las esperanzas extendidas) y la cota inferior.

## 6. Novedad: qué es nuevo y qué no
- **El Paso 2 no es nuevo como técnica.** "Plan fuertemente c-monótono (potenciales Borel φ ⊕ ψ ≤ c, con igualdad en el soporte) ⇒ óptimo, **sin integrabilidad de los potenciales**" es la Prop. 2.1 de Schachermayer–Teichmann (2009). Beiglböck–Goldstern–Maresch–Schachermayer (2009, Prop. 1.5) la extiende a c Borel.
  - La prueba trunca los potenciales y es, en esencia, el argumento de Simons.
  - Allí el costo es c ≥ 0 y el plan óptimo tiene costo finito. Acá el costo, −ψ, no está acotado inferiormente, y se pide sólo buena definición. Eso es justo lo que cubre el Cor. 1 de Côté–Wang.
- **El Paso 1 es Rockafellar** aplicado a la diagonal de un costo supermodular, cuya c-monotonía cíclica es el clásico reordenamiento.
- **Lo nuevo** es la combinación aplicada a la pregunta explícita de Côté–Wang: la cota comonótona y contramonótona para ≤_sm y ≤_sm^† en (L⁰)², y el corolario en toda dimensión. Ni Côté–Wang ni el proyecto citan a Schachermayer–Teichmann, Beiglböck et al. ni Cambanis–Simons–Stout (1976).
- **Pedido:** antes de difundirlo, leer Cambanis–Simons–Stout (1976, Z. Wahrsch. verw. Geb. 36, 285–294), donde el propio G. Simons trata E k(X, Y) con k cuasi-monótona y esperanzas posiblemente infinitas. Hay que confirmar que sus hipótesis no cubren ya el caso. No lo pude leer.
- **Presentación:** como nota corta que cite ST09, BGMS09 y CSS76, con la contribución formulada como "cierre de la pregunta de Côté–Wang".

## 7. Pedidos al autor
1. Agregar al enunciado la salvedad (a): φ Borel, el paper no lo pide, y la observación correspondiente.
2. En l. 53 y l. 80, citar a Schachermayer–Teichmann (2009, Prop. 2.1) y a Beiglböck et al. (2009, Prop. 1.5) como antecedentes del Paso 2. Leer y citar Cambanis–Simons–Stout (1976).
3. Opcional: incorporar el ejemplo de renovación de P2 a la nota, porque ilustra el régimen en que a(S) no es integrable y el teorema igual vale.
