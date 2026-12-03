# (A2): bases (A2-3) y (A2-4*), y una conjetura más fuerte

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar recursiones, escribir y correr las búsquedas exactas y por LP, y buscar literatura.

Archivo nuevo (2026-12-03). Sigue a `triangulo_uniformes.md` §4–§6 y `triangulo_prueba.md`. **Estado:**
- (A2-3) y (A2-4\*) siguen [C].
- Hay cadenas explícitas, verificadas en rangos [N].
- Hay una conjetura más fuerte y más limpia que las contiene, WW-disc [C, N].

Notación como en `triangulo_uniformes.md`:
- W = λU_a + (1−λ)U_b, con d = b−a, t = (1−λ)d ∈ {1,…,d−1} y 2M = A+B+a+t;
- (N): max(A, B, b) ≤ M ≤ min(A+B, A+b, B+b).

## 1. Lo que ya no sirve o no alcanza

**Recursión dentro de la clase "dos uniformes + una mezcla"** (`experimentos/a2_03_recursion.py`).
- La movida es: una pieza (T) = (U_n entera, Unif J con J un segmento extremo, una parte de W), y el resto debe quedar en la misma clase o ser (T).
- Partes de W que dejan el resto de W uniforme:
  - U_a con peso λ;
  - U_b con peso 1−λ;
  - **el bloque Unif[a+1..b] con peso ω = t/(b+1)** (nuevo).
- Se corrigió un error de la versión anterior, `a2_02` (descartada, nunca commiteada). Cuando el resto de Y quedaba uniforme en un subintervalo, que es justo el caso que termina en (T), no se aceptaba.
- Resultado: con A ≤ B ≤ 6 y b ≤ 6, **70 de 198** casos tienen cadena (a2_02 daba 0).
- **No alcanza, y se ve por qué.** En (2,2; a=0, b=3, t=2; M=3), resuelto a mano, el único acoplamiento pone la pieza (X, Y) ∈ [1..2]² antítona con W ≡ 0 (peso ½). El resto queda (½δ₀ + ½U_2, ½δ₀ + ½U_2, 1+U_2): **dos** mezclas. La clase con una sola mezcla no es cerrada.

**Pelar los extremos de una uniforme, al estilo del caso S de (T).**
- La idea: pelar Y ∈ {0, B} con piezas antítonas, más piezas (T) con Y interior, más el resto (A, B−2, W) con suma M−1, que tiene el mismo t.
- Con A ≤ B ≤ 6 y b ≤ 6 (LP de prueba, sin script en el repo), en 78 de 198 casos el resto viola (N) tanto pelando Y como X. En otros 14 casos la reducción es infactible aun con todas las piezas de Pólya.
- No es una reducción universal.

## 2. Cadenas en la clase ampliada [N]

**Clase E2.** Ternas (P_1, P_2, P_3) con suma M, en las que cada P_i es uniforme o un escalón monótono de dos niveles, decreciente (mezcla anidada) o creciente (reflejo).

**Movida.** Una pieza (Unif I_1, Unif I_2, Unif I_3) con:
- cada I_i un segmento extremo o entero;
- (T)-válida con suma M;
- peso θ tomado entre los valores en que un nivel del resto se anula o se junta con otro;
- los tres restos en E2.

La cadena termina cuando las tres marginales son uniformes ((T), ya demostrado). Script: `experimentos/a2_04_cadenas.py`.

| rango | casos (A2-3) | con cadena |
|---|---|---|
| A ≤ B ≤ 4, b ≤ 5 | 48 | 48 (largo máx 12) |
| A ≤ B ≤ 6, b ≤ 6 | 198 | **198** (largo máx 42) |
| A ≤ B ≤ 4, b ≤ 5, sólo piezas "de anillo" (una coordenada fija en un extremo) | 48 | 46 |

Cada cadena es una prueba explícita del caso, porque cada pieza es JM por (T) y se aplica el Lema 1 de mezcla. Pero las cadenas que encuentra la búsqueda en profundidad no tienen un patrón visible todavía. Hace falta una regla canónica de movida para que esto sea una prueba general.

## 3. Conjetura WW-disc (versión discreta del Teorema 3.2 de Wang–Wang) [C, N]

**Conjetura WW-disc.** Sean p_1,…,p_n pmf **no crecientes**, con p_i en {0,…,L_i} y p_i(L_i) > 0, y supongamos que M = Σ_i media(p_i) es entero. Entonces (p_1,…,p_n) es JM con suma M si y sólo si

  max_i L_i ≤ M ≤ Σ_i L_i − max_i L_i.

- **Necesidad** (fácil, por soportes). En {X_i = L_i}, que tiene probabilidad positiva, las demás suman M − L_i ≥ 0. En {X_i = 0}, las demás suman M ≤ Σ_{j≠i} L_j.
- **Contiene a (A2-gen).** Uniformes y mezclas λU_a + (1−λ)U_b son no crecientes, y (N) es exactamente esta condición. Por lo tanto **WW-disc implica (A2-3), (A2-4\*) y, con `DL.md` y `triangulo_prueba.md`, D_L para todo L.**
- Es el análogo exacto del Teorema 3.2 de Wang–Wang (MOR 2016): densidades decrecientes son JM si y sólo si vale la condición de medias. Su prueba es por aproximación y no pasa al retículo.

**Evidencia** (LP en flotante; la factibilidad se compara con la condición):

| chequeo | familias | condición = JM |
|---|---|---|
| exhaustivo, n = 3, clase de dos niveles (uniforme o λU_a + (1−λ)U_b), L ≤ 5 (`a2_05_ww_discreta.py 5`) | 1638 | **todas** |
| ídem, L ≤ 7 (`a2_05_ww_discreta.py 7`) | 22 880 | **todas** |
| al azar, n = 3, escalones generales (hasta 3 escalones), L ≤ 5, 9, 12 (`a2_06_ww_azar.py`) | 300 + 300 + 300 | **todas** |
| al azar, n = 4, L ≤ 4 | 200 | **todas** |
| al azar, n = 5, L ≤ 3 | 150 | **todas** |

Desglose del caso L ≤ 7, como (n.º de mezclas, condición, JM): cantidad.
```
((0,F,F),20) ((0,T,T),40) ((1,F,F),602) ((1,T,T),406) ((2,F,F),4407) ((2,T,T),1977) ((3,F,F),11960) ((3,T,T),3468)
```

**Por qué conviene como hipótesis inductiva.**
- La clase "no crecientes" es cerrada bajo los recortes naturales: sacar la masa del tope de una coordenada deja otra pmf no creciente.
- La condición es lineal en M y en los L_i.
- A diferencia de (A2-3), no obliga a que la recursión se quede con una sola mezcla, que es justo lo que falló en §1.

**Lo que no funciona para probarla.** Acoplar primero los "largos" K_i (p_i = Σ_k μ_{i,k} U_k) y después aplicar (T) condicional falla. Ya está registrado en `triangulo_uniformes.md` §6: con 0,3δ₀ + 0,7U_4 tres veces haría falta que exactamente dos K_i valgan 4 con probabilidad 1.

## 4. Literatura (2026-12-03)

- **Zenodo** (API). Busqué "joint mixability monotone", "jointly mixable decreasing", "joint mixability discrete" y "mixability lattice". Sólo aparecen trabajos de Shmalo sobre mezclabilidad completa continua (24147256, 24237598, 24432236, 24432310). Nada sobre pmf discretas monótonas.
- **Búsqueda web.** No encontré un criterio discreto para pmf no crecientes en el retículo. Wang–Wang (MOR 2016) Thm 3.2 es el caso continuo. Hay resultados discretos sólo para Bernoulli (arXiv:2604.17490, "Joint exclusivity") y para todas las uniformes del mismo largo (Bellini–Karaşan–Pınar 2016).
- **Pendiente de mirar:** Puccetti–Wang, "Detecting complete and joint mixability" (J. Comput. Appl. Math. 2015), que trata casos discretos de forma algorítmica.

## 5. Próximos pasos

1. Buscar una **regla canónica** en E2, o directamente para WW-disc, al estilo del caso S de (T).
   - Por ejemplo: sacar la masa del tope de la coordenada de mayor L_i, con las otras dos antítonas sobre segmentos inferiores, más piezas (T) que rellenen.
   - Herramienta: calcular para muchos estados el conjunto de **todas** las primeras movidas exitosas y buscar una que esté siempre.
2. Probar WW-disc para n = 3 por inducción en ΣL_i, y para n ≥ 4 fusionando como en (T).
   - Ojo: la fusión de dos no crecientes por Pólya no es directa. Hay que ver qué fusión conserva la monotonía.
3. Mirar Puccetti–Wang 2015 antes de invertir más en la prueba.

## Archivos
- `experimentos/a2_03_recursion.py`: recursión en la clase de una mezcla (70/198).
- `experimentos/a2_04_cadenas.py`: cadenas en la clase E2 (198/198); con `--anillo`, sólo piezas de anillo.
- `experimentos/a2_05_ww_discreta.py`: WW-disc exhaustiva en la clase de dos niveles.
- `experimentos/a2_06_ww_azar.py`: WW-disc al azar con escalones generales, n = 3, 4, 5.
