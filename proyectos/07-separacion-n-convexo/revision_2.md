# Segunda revisión independiente — commit e8212ef (Proyecto 07), 2026-12-02

**Alcance:**
- `TEOREMA.md` §4–§5;
- `lean/ContraejemploN6.lean`, `lean/ContraejemploN8.lean` y `lean/Casco.lean`;
- la afirmación sobre n impar.

**Método:**
- No usé los scripts ni los JSON del autor. Mi verificación está en `experimentos/revision_2.py`.
- Los pares se copiaron de `TEOREMA.md` (§5.1 y §5.2) y, para n = 8, del encabezado de `ContraejemploN8.lean`.
- Los certificados Ψ los lee mi propio parser directamente del texto Lean, porque eso es lo que hay que auditar.
- Todo se verifica en aritmética exacta con un método distinto del Bernstein del autor:
  - factorización libre de cuadrados;
  - conteo exacto de raíces reales (Sturm) en cada trozo, incluidos los trozos no acotados;
  - un autotest con controles negativos.
- `python experimentos/revision_2.py` corre la parte exacta; con `--n5` corre además la búsqueda.

**Veredicto global:**
- Los tres contraejemplos nuevos (n = 4 con soporte en el casco, n = 6 y n = 8) son correctos, y sus archivos Lean son fieles al paper.
- Las reducciones de la Conj. 5.2 y el lema de confinamiento para n par son correctos.
- La conjetura de que 5.1 vale para n impar es creíble: mi búsqueda independiente con n = 5 tampoco encontró contraejemplos. Pero es evidencia numérica débil, no una prueba.
- Hay dos frases desactualizadas en `TEOREMA.md` (§5 de este informe).

## 1. Conjetura 5.2 (TEOREMA l. 74–78)

Definición del paper (§5): X ≤_{(n,m)-cx} Y si F̄_X^{[n]} ≤ F̄_Y^{[n]} en ℝ y E X^k = E Y^k para k = 1..m, con 0 ≤ m < n. Para n = 4, la 5.2 tiene exactamente cuatro instancias no triviales:
- 5.2(1) con m = 2 y con m = 1;
- 5.2(2) con (k, m) = (3, 2), (3, 1) y (2, 1).

| Caso | Veredicto | Comentario |
|---|---|---|
| 5.2(1) (4,2) y 5.2(2) (4,3,2) (l. 75) | **Correcto** | Son literalmente la 5.1 con n = 4. |
| 5.2(1) (4,1) (l. 76) | **Correcto** | Detalle abajo. |
| 5.2(2) (4,3,1) (l. 77) | **Correcto** | Z ≤_{(4,3)} Y da E Z² = E Y² = E X². Junto con E Z = E X y F̄^{[3]}_X ≤ F̄^{[3]}_Z, eso es X ≤_{3-cx} Z, y el Teorema 1 lo excluye. |
| 5.2(2) (4,2,1) no refutada (l. 78) | **Correcto** | Z = X cumple X ≤_cx X ≤_{(4,2)} Y. |

Detalle del caso (4,1):
- La cadena tiene n − m − 1 = 2 variables intermedias: X ≤_{(2,1)} Z₁ ≤_{(3,2)} Z₂ ≤_{(4,3)} Y.
- De ahí, E Z₁² = E Z₂² = E Y² = E X².
- (2,1)-cx es el orden convexo, así que E Z₁ = E X y F̄^{[2]}_X ≤ F̄^{[2]}_{Z₁}.
- La Prop. 2.2 del paper con n = 3 (que pide medias iguales y L², ambas cosas disponibles) da ∫(F̄^{[2]}_{Z₁} − F̄^{[2]}_X) = (E Z₁² − E X²)/2 = 0.
- El integrando es continuo y ≥ 0, así que es idénticamente 0. Como F̄^{[2]}(x) = E(X−x)₊ tiene derivada lateral −P(X > x), las leyes coinciden: Z₁ =d X.
- Queda X ≤_{3-cx} Z₂ ≤_{4-cx} Y, imposible por el Teorema 1.
- X ≤_{(4,1)} Y vale porque 4-wcx implica (4,1)-cx.

El argumento está completo.

## 2. Lema de confinamiento según la paridad (TEOREMA l. 131–133)

- **n par:** (t−z)₊^{n−1} = (z−t)₊^{n−1} − (z−t)^{n−1}, porque n−1 es impar. Con los momentos 1..n−1 iguales queda E(t−Z)₊^{n−1} ≤ E(t−Y)₊^{n−1}. Con t = min Y el lado derecho es 0, así que Z ≥ min Y c.s. Con t = max Y en la definición, Z ≤ max Y. **Correcto.**
- **n impar:** la identidad es (t−z)₊^{n−1} = (z−t)^{n−1} − (z−t)₊^{n−1}, y da E(t−Z)₊^{n−1} ≥ E(t−Y)₊^{n−1}. No hay cota por abajo; sólo Z ≤ max Y. **Correcto.**
- Verifiqué las dos identidades en casos z < t, z = t y z > t para n = 3..9 (`revision_2.py`, parte C).
- Matiz que conviene escribir: con n impar, el momento n−1 (que es par) está fijo. Eso limita cuánta masa puede ir lejos a la izquierda, aunque no haya cota de soporte.

## 3. Pares nuevos: verificación exacta y Lean

Los tres pares pasan todos los chequeos en aritmética exacta (`revision_2.py`, parte B, "TODO OK"):

| Chequeo | Casco, n = 4 (§5.1) | n = 6 (§5.2) | n = 8 (§5.3) |
|---|---|---|---|
| Leyes de probabilidad | OK | OK | OK |
| Momentos iguales | 1..2 (409/125, 6011/500) | 1..4 (89/20, 2761/100, 19459/100, 29321/20) | 1..6 (109/20, …, 15645641/100) |
| Momento n−1, X < Y | 5998/125 < 72461/1500 | 230327/20 < 519861841/45100 | 25713013/20 < 1653431716093/1285940 |
| X ≤_{n-wcx} Y para todo t real | OK | OK | OK |
| Ψ ≤ 0 en todo ℝ | OK | OK | OK |
| Signos: colas (z−t)₊^{n−2} con coef. > 0 y colas (z−t)₊^{n−1} con coef. < 0 | OK | OK | OK |
| val | ≈ 1,073·10⁻³ | ≈ 0,01597 | ≈ 0,04429 |
| Nodos μ / ν | 13/4, 7/2, 4, 17/4 / 11/4 | 11/2, 23/4, 29/4, 15/2 / 4 | 13/2, 7 / 11/2 |
| supp X ⊂ [min Y, max Y] | {1..5} ⊂ [0,6] | ⊂ [0,9] | — |

Notas:
- Los valores de val coinciden con los que declara TEOREMA (l. 100, 117 y 127).
- Ninguno de los tres certificados usa un término de confinamiento explícito. Ψ ≤ 0 en ℝ sale sola del signo de los términos dominantes. Está bien: el certificado sólo necesita restricciones que valgan, no todas.

**Lean:**
- Compilé los tres archivos con `lake env lean`, sin errores. `#print axioms no_existe_Z` da `[propext, Classical.choice, Quot.sound]` en los tres (N6 l. 370, N8 l. 395, Casco l. 318).
- No hay `sorry`, `admit`, `native_decide` ni `axiom`.

Fidelidad, comprobada mecánicamente parseando el texto Lean y comparándolo con el par:
- `SX` y `SY` son E(X−t)₊^{n−1} y E(Y−t)₊^{n−1}, con exponentes 3, 5 y 7. `AX` es E(X−t)₊^{n−2}, con exponentes 2, 4 y 6. Los átomos y pesos son exactamente los del par (N6 l. 26–28, N8 l. 28–30, Casco l. 24–26).
- `momentos` afirma igualdad de los momentos 1..n−2 y desigualdad estricta en n−1. Junto con `orden_wcx` (∀ t : ℝ), da X ≤_{n-wcx} Y según la Def. 2.1.
- `no_existe_Z` (N6 l. 333–340, N8 l. 360–369, Casco l. 285–290):
  - μ es cualquier medida de probabilidad en ℝ con |z|^{n−1} integrable, es decir, la ley de cualquier Z ∈ L^{n−1};
  - hm1..hm(n−1) son los momentos de Y, que para k ≤ n−2 también son los de X, como exige (n−1)-cx;
  - `hlow : ∀ t, AX t ≤ ∫ pp(z−t)^{n−2} dμ` es la desigualdad de colas de X ≤_{(n−1)-cx} Z;
  - `hup : ∀ t, ∫ pp(z−t)^{n−1} dμ ≤ SY t` es la de Z ≤_{n-cx} Y.

  Son exactamente las consecuencias de la cadena. Las integrales son genuinas: `int_pp` e `int_pow` prueban la integrabilidad a partir de `hd`.
- **No vacuidad:** la ley de Y cumple los momentos y `hup` y viola `hlow` en algún t, en los tres casos. Las hipótesis no son contradictorias por separado.
- **Igual que en la primera revisión:** el paso de Z a su ley es informal, y los órdenes no están definidos como `def` en Lean.

**Veredictos:**
- **Proposición 2 (TEOREMA l. 94–104): correcta.** La condición supp X ⊂ [min Y, max Y] no alcanza. El ejemplo depende de una masa chica (1/1000) de Y en 0. Es legítimo, pero conviene decirlo en el enunciado, como ya hace l. 104.
- **Teorema 3, n = 6 (l. 106–117): correcto.**
- **n = 8 (l. 127): correcto.** Este par no figura en TEOREMA.md, sólo en el encabezado del Lean y en el JSON. Convendría escribirlo en TEOREMA.md.

## 4. n impar (TEOREMA l. 119–136, README l. 43)

**Mi búsqueda (`revision_2.py --n5`):**
- X tiene pesos al azar en {0..N} (Dirichlet α = 0,3 o 3, redondeados a 10⁻⁴).
- Y es un vértice aleatorio del poliedro {momentos 1..3 = los de X, Bernstein de grado 4 de d(t) ≥ 0 en cada [j, j+1], E Y⁴ ≥ E X⁴ + 0,05}. Eso es una condición suficiente de 5-wcx para todo t.
- Para Z planteo un LP que minimiza la violación máxima, con filas normalizadas:
  - grilla de paso 1/4 en [L, N] con L = −10, sin cota inferior impuesta;
  - momentos 1..4 iguales a los de Y;
  - colas de orden 3 (≥ X) y de orden 4 (≤ Y) en una grilla de t de paso 1/4.

| Prueba | Resultado |
|---|---|
| **Control positivo**, el mismo buscador con n = 4 | N = 5: 0 de 117 pares válidos; N = 6: 4 candidatos de 119, 3 de ellos siguen infactibles con L = −80. El buscador sí detecta el fenómeno par. |
| **n = 5**, 520 pares (N = 5, 6, 8, 10; dos dispersiones), 509 con Y válida | **0 candidatos.** |
| **n = 5 con Z ≥ 0 artificial**, N = 6, 100 pares | 2 infactibles. Con Z ≥ −1, 0. Con Z ≥ −10, 0. |

La última fila reproduce cualitativamente el 9 % → 0 % de l. 134.

En el control con n = 4, uno de los cuatro candidatos pasa a factible con L = −80. Teóricamente no puede pasar, porque con n par Z queda confinada a [min Y, max Y]. Es un artefacto numérico: las filas tienen escala 80⁴. Indica que la tolerancia de 10⁻⁷ del LP flotante es frágil con grillas anchas, y es otra razón para tratar la parte D sólo como indicio.

**Veredicto sobre "no hay contraejemplo para n impar" (Conj. 3, l. 136):** es **creíble como conjetura** y está bien etiquetada [N, C]. Pero la evidencia es débil por varias razones:
1. La búsqueda es aleatoria y de soporte chico (N ≤ 12). Con n = 4 la tasa de contraejemplos ya es baja (≈ 3 %) y depende mucho de la geometría, por ejemplo de una masa chica de Y en un extremo (l. 104).
2. Con n = 7 son sólo 150 pares (l. 129).
3. Mi LP impone las colas sólo en una grilla de t. Eso relaja el problema de Z, así que podría ocultar una infactibilidad que aparezca sólo entre nodos. Discretizar Z va en el sentido contrario, así que el sesgo neto no es claro.
4. No hay argumento teórico. El paper prueba n = 3 con una construcción específica. Notar además que, para n impar, nada impide a priori un certificado Ψ ≤ 0 en ℝ con coeficiente principal par negativo. La ausencia de confinamiento por abajo explica el fenómeno, pero no prueba nada.

Recomiendo mantener [C] y no afirmar en público más que "no encontramos contraejemplos para n = 5, 7".

## 5. Observaciones menores (frases desactualizadas, no errores matemáticos)

1. **TEOREMA l. 80** todavía propone como posible caracterización [C] "si vale cuando supp X ⊂ [min Y, max Y]". La Proposición 2 (l. 94–102) refuta exactamente eso. Hay que tacharla o reemplazarla.
2. **TEOREMA l. 73** dice "n ≥ 5 … [pendiente]" y que para n impar "el certificado tiene que usar otra cosa". Está desactualizado frente a §5.3, y la segunda frase sugiere que hay un contraejemplo impar por certificar.
3. **README l. 43** habla de "unos 2700 pares" con n impar; la tabla de TEOREMA suma unos 2650 (~2500 + 150). Es una diferencia menor.
4. **Encabezado de §5 (l. 82):** "sin revisión independiente todavía". Con esta revisión se puede actualizar.

## Veredictos por afirmación

- Conj. 5.2, los cuatro casos de n = 4 (l. 74–78): **correctos**, incluido el argumento de que Z₁ =d X.
- Confinamiento con n par y su ausencia con n impar (l. 131–133): **correcto**.
- Proposición 2: la condición de soporte no alcanza (l. 94–104, `Casco.lean`): **correcta** (exacto y Lean).
- Teorema 3, n = 6 (l. 106–117, `ContraejemploN6.lean`): **correcto** (exacto y Lean).
- n = 8 (l. 127, `ContraejemploN8.lean`): **correcto** (exacto y Lean). Falta escribir el par en TEOREMA.md.
- Lean de los tres archivos: **compilan**, sólo con los axiomas estándar. Los exponentes n−1 y n−2, los momentos y los cuantificadores son fieles, y las hipótesis no son vacías.
- "n impar: 5.1 vale" (Conj. 3, l. 136): **creíble pero no demostrado**. Lo confirma mi búsqueda (0 de 520 con n = 5, con un control positivo con n = 4). La evidencia es limitada (§4).
- TEOREMA l. 73 y l. 80: **desactualizadas** (§5).
