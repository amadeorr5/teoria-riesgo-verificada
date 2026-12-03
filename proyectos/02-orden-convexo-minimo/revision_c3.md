# Revisión independiente: Teorema C3 en el nivel c = 3 (μ ∈ [3,4))

Fecha: 2026-12-03. Textos revisados, en el commit `5b22ee0`:
- `teorema_c3.md`;
- `lema_sigma_cm.md`: Lemas 1–8, elección de π̄, K3 y la sección μ ≥ 3;
- `INTENTOS.md`, entradas 48–50;
- `experimentos/exp65_prueba_ciclos.py`, `exp67_mu_mayor_3.py`, `exp71_incompatibles.py`, `exp71_prueba.py`, `exp71_claseB.py`;
- los registros `exp71_prueba.txt`, `exp71_claseB_5.txt`, `exp72_c3_B.txt` y `exp72_c3_G16.txt`.

Script: `experimentos/revision_c3.py`. Las reglas, la R5, las ubicaciones, las columnas de Farkas, el catálogo y los LP están escritos de cero. El código del autor se usa sólo en dos lugares, ambos marcados:
- **D1T y D2:** se re-ejecuta su búsqueda para obtener el árbol, y todo lo que hay en él se verifica con código propio.
- **Control E:** se prueba su función `incompatible`.

## Resumen de veredictos

| Punto | Veredicto |
|---|---|
| (a) Reducción (G)+(B) ⇒ soporte en {3,4} ⇒ mínimo convexo | **Correcta.** Hay observaciones de redacción. |
| (b) Solidez de R5 (ubicaciones, ciclos, ramificación) | **Correcta.** Una afirmación del texto es inexacta (π̄ sí hace falta). |
| (c) Variante sin μ en x=3e_m, y=3e_i+2e_k | **Válida:** es un debilitamiento. Verificada hoja por hoja con ν = 0. |
| (d) Certificados de Farkas | **2646/2646 (exp71) + 56 (G16) + 29 (B), todos verificados en Q.** El árbol completo de la clase de 2636 hojas, re-ejecutado, usa sólo incompatibles confirmados por la R5 propia. |
| (e) Control numérico | **Sin contraejemplos.** El control de R5 tampoco encuentra fallas (ver números abajo). |
| (f) Uniformidad en n con R5 | **Se preserva.** |
| Reproducibilidad | **Hay un defecto:** con los parámetros por defecto de `exp71_claseB.py`, la clase y=3e_m+2e_i queda **ABIERTA**. |

## (a) La reducción

1. **Elección de π̄ y Σ-CM.**
   - El conjunto lexicográficamente óptimo para (E f₃, E S²) es una cara del politopo de acoplamientos: es el argmin de un objetivo lineal sobre el argmin de otro.
   - π̄ en su interior relativo es óptimo y tiene soporte máximo dentro de la cara.
   - Todo óptimo es Σ-CM por el Lema 2 con f₃ en lugar de f₂: f₃ es convexa y el argumento no cambia.
2. **Extremos.**
   - Sean x de suma mínima e y de suma máxima.
   - La Σ-CM frente a x da que toda coordenada con δ_j > 0 cumple δ_j ≥ D := S(z) − S(x). Como δ_j ≤ 3, D ≤ 3.
   - Entonces todo el soporte está en [max(S(y)−3, S(x)), min(S(x)+3, S(y))], y es correcto que el motor tome ese rango como `SMIN`/`SMAX`.
   - Un producto de intercambio neutro fuera del rango es una contradicción legítima, porque está en supp(π̄).
3. **Catálogo.** Mi fuerza bruta usa sólo Σ-CM, con n ≤ 6, y además n = 7 en (G). Da **exactamente** las 19 clases de (G) y las 7 de (B) del autor.
   - En (G) no aparecen pares con S(x) ≤ 1, porque D ≥ 4 es imposible.
   - En (B), S(x) ∈ {1, 2}.
   - "Sin mejora de par" coincide con Σ-CM: un intercambio que abre las sumas no mejora una función convexa.
4. **Cierre.** Los tres pasos son correctos.
   - μ < 4 (estricto) ⇒ hay un punto con S ≤ 3, y (G) da S ≤ 4.
   - Si hubiera un punto con S ≤ 2, S ≤ 4 junto con μ ≥ 3 obliga a un punto con S = 4, y (B) lo prohíbe.
   - Una ley entera en {3,4} con media μ es la mínima convexa: para t entero, E(S−t)₊ ≥ (μ−t)₊ por Jensen, con igualdad en esa ley, y la función es lineal entre enteros.

   La optimalidad lexicográfica **no** se usa para la minimalidad convexa. Es sólo el instrumento de contradicción, así que la conclusión vale para todo acoplamiento óptimo y además da existencia.
5. **Usos de μ ∈ [3,4).**
   - μ < 4 se usa en el cierre.
   - μ ≥ 3 se usa en (B).
   - Las hojas de exp71 usan ν(μ−3) ≥ 0 y ν'(4−μ) ≥ 0: 6/9 hojas en y=2e_m+3e_i, 1364/2636 en y=3e_m+2e_i y 1/1 en y=3e_m+3e_i.
   - G16 y B **no** usan μ. Lo comprobé: en D2 todas las hojas verifican con ν = ν' = 0.
   - No usa T > 1 ni el Lema 3.
6. **Redacción (no afecta la validez).**
   - En el cierre, decir que (G) y (B) se prueban **para π̄** y que la conclusión pasa a todo óptimo por inclusión de soportes, como en K3.
   - Agregar una línea con la cota D ≤ 3, que justifica el rango.
   - Con n = 2 y pmf no crecientes, μ ≥ 3 sólo es posible con las dos uniformes. Es trivial, pero conviene decirlo.

## (b) Solidez de R5

- **Ubicaciones.** `ubicaciones` de exp71 enumera, para cada valor genérico de cada tipo, una coordenada ya usada por un tipo anterior o una nueva, con coordenadas distintas dentro de un mismo tipo.
  - Eso cubre todas las coincidencias entre tipos, salvo renombre, y ninguna entre una genérica y una especial, que no puede darse por definición.
  - Mi enumeración es independiente: son particiones de los ítems (tipo, valor) con la restricción "distintos dentro de un tipo", en forma de *restricted growth strings*.
  - Con ella, la cantidad de incompatibles coincide: **28 / 0 / 118**.
  - El árbol re-ejecutado de la clase grande ramifica en cada nodo sobre un conjunto que **está** en mi lista (D1T).
- **El ciclo conserva las marginales y mejora estrictamente.** El reordenamiento coordenada a coordenada de k puntos distintos del soporte, con ε ≤ min π, conserva cada marginal. Una mejora estricta de (Σf₃, ΣS²) da una mejora estricta de (E f₃, E S²), contra la optimalidad de π̄.
  - En las genéricas los presentes valen 0 y cada tipo vale exactamente sus valores genéricos, así que la restricción a coordenadas especiales y usadas es exacta.
  - `hay_mejora` (DP sobre vectores de sumas) coincide con la fuerza bruta en 3000/3000 casos (parte M, con mi propia DP).
- **Cuantificadores.** El código implementa "∃ subconjunto de presentes, ∀ ubicación: mejora". El texto se puede leer también como "∀ ubicación, ∃ presentes". Las dos versiones son sólidas, porque la ubicación real es una de las enumeradas. Conviene fijar en el texto la que se usa.
- **La ramificación es exhaustiva.**
  - En un nodo E, si I ⊆ T∖E es incompatible, no todos los tipos de I están en supp(π̄), así que algún hijo E∪{t} cumple su hipótesis.
  - Las hojas cierran: col ≤ 0 en T∖E y Σ col(presentes) < 0 implican Σ_t π_t col(t) < 0, contra la combinación de desigualdades válidas.
  - El motor no reaplica R1–R3 tras excluir (T se calcula una vez en la raíz), lo que sólo debilita.
- **Afirmación inexacta.** El texto dice que "R5 no depende de la elección de π̄ más allá de que x, y sean extremos". R5 en sí no usa neutros, pero el conjunto de tipos T de la raíz se calcula con R3, que sí los usa, y las hipótesis de rama son sobre π̄. **Hace falta π̄ en el interior relativo**, como en K3. No es un error de la prueba, porque π̄ está fijado así, pero la frase hay que corregirla.
- **Falta un lema escrito.** "Lema 1 generalizado a ciclos" no está enunciado. Son dos líneas y hay que agregarlas.

## (c) Variante sin μ para x=3e_m, y=3e_i+2e_k

- Quitar los multiplicadores de media deja menos desigualdades válidas.
- Un certificado de Farkas sin ν sigue siendo un certificado.
- En el motor, `MEDIA` sólo afecta además al primal, que es una heurística de ramificación.
- La variante es entonces una prueba con menos hipótesis: **válida**.
- Verificado: las 16 hojas de esa clase, dentro de las 56 de G16, pasan mi verificación con ν = ν' = 0.

## (d) Certificados (verificación exacta propia)

**D1, exp71.** Para cada clase:
- recalculé los presentes (R4 propia: quedan {x, y}, sin mejora) y T con R1–R3 propias. Da |T| = 25 / 30 / 21, igual que el registro;
- recalculé los incompatibles con R5 propia;
- verifiqué en `Fraction` **todas** las hojas, no una muestra: **9/9, 2636/2636 y 1/1**.

**D1T.** El registro de la clase grande no alcanza para reconstruir el árbol. Con memo hay nodos internos cuyos hijos ya fueron todos visitados y que no dejan ninguna hoja en el registro. Mi intento de inferir la cobertura sólo desde el registro no concluye. Por eso re-ejecuté la búsqueda interceptando cada llamada, incluidos los aciertos de memo. Resultado:
- **3602 nodos internos**, cada uno ramificado sobre un incompatible de mi lista, disjunto de sus exclusiones;
- **2636 hojas** con Farkas verificado;
- las hojas y los λ coinciden exactamente con `exp71_claseB_5.txt`.

En la clase chica, la cobertura inferida desde el registro sí cierra.

**D2, G16 y B (exp72).** Esos registros sólo traen conteos. Re-ejecuté el motor (extremos, sin μ, profundidad 10) y reconstruí cada hoja desde su ruta: presentes agregados en las ramas "+", exclusiones de rama proyectadas y cierre R4 propio. Con reglas propias verifiqué:
- **56 hojas en G16 y 29 en B**, que coinciden con las sumas de `exp72_*.txt` (G: 1+6+1+1+3+1+1+1+1+6+4+1+11+16+1+1; B: 1+13+1+6+1+3+4);
- la cantidad de tipos permitidos coincide con el motor en cada hoja;
- el árbol (+t / −t) es completo.

**Reproducibilidad.** Las hojas de `exp71_claseB_5.txt` llegan a profundidad 19, pero `exp71_claseB.py` usa por defecto `prof=16`. Con el default, la re-ejecución da **ABIERTA (18 hojas)**. Con `prof=30` reproduce exactamente las 2636 hojas. El comando que generó el registro no está documentado.

## (e) Control numérico

Se resuelve el LP lexicográfico en {0..3}ⁿ en tres etapas, con tolerancia relativa del orden de 1e-9:
1. min E f₃;
2. min E S² sobre la cara anterior;
3. **máx P(S ∉ {3,4}) sobre la cara óptima.**

La tercera etapa controla todos los óptimos, no sólo un vértice.
- **pmf no crecientes, μ ∈ [3,4):** 200 instancias (n = 3, 4, 5: 60 cada uno; n = 6: 20). **Máx P(S ∉ {3,4}) = 8·10⁻⁸**, del orden de la tolerancia. Con n = 2 y pmf decrecientes, μ ≥ 3 sólo es posible con las dos uniformes.
- **Control negativo, pmf arbitrarias:** 32/40 instancias tienen P(S ∉ {3,4}) > 0 en la cara óptima. Muestra que el LP detecta soportes fuera de {3,4} cuando el teorema no aplica.
- **R5 en óptimos reales** (pmf arbitrarias, c = ⌊μ⌋, unión de soportes de varios vértices de la cara óptima): 40 instancias con n = 3..5: **3200 conjuntos que co-ocurren, 0 declarados incompatibles** (400 descartados por artefacto numérico, ver abajo).
  - El control prueba la `incompatible` del autor y la mía sobre conjuntos de 2–3 tipos que co-ocurren, con x, y del soporte como presentes.
  - En una primera corrida, con umbral de soporte 1e-9, ambas declaraban incompatibles algunos conjuntos. **No es un error de R5.** Los puntos concretos admitían una mejora directa (por ejemplo, c = 5, {(1,2,1,1,1), (1,0,2,2,0), (1,0,2,1,2), (1,0,2,3,1), (1,1,1,3,0)}): eran masas ~1e-7 dentro de la holgura del objetivo, un artefacto del LP.
  - La versión final sólo cuenta conjuntos cuyos puntos reales no admiten mejora con ningún subconjunto de presentes. Así el control mide exactamente la completitud de la enumeración de ubicaciones.

Todo esto es punto flotante: funciona como control, no como prueba.

## (f) Uniformidad en n

- R5 enumera ubicaciones de las genéricas de **un número acotado de tipos**: a lo sumo 3 tipos con a lo sumo 3 valores genéricos cada uno. No depende de cuántas genéricas haya.
- Si n es chico, algunas ubicaciones son irrealizables. Exigir mejora también en ellas sólo hace la regla más exigente, así que sigue siendo sólida.
- Los certificados siguen usando, en las genéricas, sólo las desigualdades agregadas con v = 1, 2. Comprobado en las 2646 hojas: λ tiene 3K+4 = 10 entradas, y las de las genéricas son p(1) ≥ p(2) y p(2) ≥ p(3). Nunca aparece p(0) ≥ p(1) en las genéricas.
- La media se usa sólo agregada, Σ_t π_t (S(t) − 3) ≥ 0, que no depende de n.
- **Se preserva.**

## Correcciones requeridas

1. **Reproducibilidad.** Documentar el comando exacto del registro de la clase y=3e_m+2e_i (`exp71_claseB.py 5 P` con P ≥ 19) o subir el default de profundidad. Con el default actual (16) queda ABIERTA.
2. **Registrar los nodos internos** (E, I elegido) en exp71. Sin eso, el registro no certifica por sí solo la cobertura del árbol con memo: hizo falta re-ejecutar.
3. Corregir en `teorema_c3.md` la frase "R5 no depende de la elección de π̄". T usa R3 (neutros) y las exclusiones son hipótesis sobre π̄, así que hace falta π̄ en el interior relativo.
4. Enunciar el "Lema 1 generalizado": reordenamiento coordenada a coordenada de k puntos distintos, ε ≤ min π, conserva las marginales. Fijar en el texto el orden de cuantificadores de R5 (∃ presentes ∀ ubicaciones, como en el código).
5. En la prueba, decir explícitamente que (G) y (B) se prueban para π̄ y pasan a todo óptimo, y agregar la cota D ≤ 3 que justifica el rango de sumas.
6. Opcional: guardar también los λ de G16 y B, que hoy sólo tienen conteos en `exp72_*.txt`.

Con 1 y 2 resueltos (son de documentación y registro, no de matemática), **el Teorema C3 para c = 3 queda correcto** como prueba asistida por computadora.

## Salida de `revision_c3.py`
```
python revision_c3.py   (partes corridas por separado; tiempos aprox.: A+M 27 s, D1 96 s, D1T 216 s, D2 110 s, E 990 s)
OK  A: catálogo (G) propio = 19 clases del autor (19 clases)
OK  A: catálogo (B) propio = 7 clases del autor (7 clases)
OK  A: n = 7 no agrega clases en (G)
OK  M: DP de mejoras = fuerza bruta en 3000 casos al azar
OK  D1 y=(2, 3): |T| propio = 25 (registro 25); incompatibles (≤4 puntos) = 28 (registro 28)
OK  D1 y=(2, 3): 9/9 certificados de Farkas verificados en Q; árbol cubre la raíz
OK  D1 y=(3, 2): |T| propio = 30 (registro 30); incompatibles (≤5 puntos) = 118 (registro 118)
OK  D1 y=(3, 2): 2636/2636 certificados de Farkas verificados en Q
    D1 y=(3, 2): cobertura inferida sólo del registro: False (no concluyente; ver D1T)
OK  D1 y=(3, 3): |T| propio = 21 (registro 21); incompatibles = 0; 1/1 certificado; árbol cubre la raíz
    exp71 re-ejecutado (prof=30): CERRADA (hojas 2636, |T|=30, |I|=118)   [con prof=16: ABIERTA, 18 hojas]
OK  D1T y=(3,2): árbol completo re-ejecutado: 3602 nodos internos con incompatible propio, 2636 hojas con Farkas verificado; coincide con exp71_claseB_5.txt: True
OK  D2 (G): 16 clases, 56 hojas reconstruidas y verificadas con reglas propias (sin mu); árbol completo
OK  D2 (B): 7 clases, 29 hojas reconstruidas y verificadas con reglas propias (sin mu); árbol completo
OK  E: monotonas, mu en [3,4), {3: 60, 4: 60, 5: 60, 6: 20}: máx P(S∉{3,4}) en la cara óptima = 8.0e-08
OK  E: control negativo (pmf no monótonas): 32/40 instancias con P(S∉{3,4}) > 0 en la cara óptima
OK  E: R5 (propia y del autor) en óptimos reales con pmf arbitrarias: 3200 conjuntos que co-ocurren, 0 declarados incompatibles (400 descartados por artefacto numérico)
RESULTADO: TODO OK
```
