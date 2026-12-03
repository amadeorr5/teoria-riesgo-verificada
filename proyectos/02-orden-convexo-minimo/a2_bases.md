# (A2): bases (A2-3) y (A2-4*), y una conjetura más fuerte

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar recursiones, escribir y correr las búsquedas exactas y por LP, y buscar literatura.

Archivo nuevo (2026-12-03). Sigue a `triangulo_uniformes.md` §4–§6 y `triangulo_prueba.md`. **Estado:**
- **Nuevo [D]:** el Lema de absorción (§7). Toda familia (A2-4\*) se reduce a una (A2-3). Por lo tanto **D_L para todo L depende ya sólo de (A2-3).** Revisado y aceptado (`revision_absorcion.md`).
- (A2-3) sigue [C]. Hay cadenas explícitas verificadas en rangos [N], pero todavía no hay una regla canónica (§6).
- WW-disc [C, N] equivale a (A1) + (A2-gen) (§3).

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

**WW-disc equivale a (A1) + (A2-gen)** [D].
- Para pmf no crecientes, la media es ≤ L_i/2. Por eso 2M ≤ ΣL_i, y la cota superior M ≤ ΣL − max L vale siempre: ΣL − M ≥ M ≥ max L. La condición se reduce a **max L_i ≤ M**.
- Escribo p_i = Σ_k μ_{i,k} U_k. El punto μ está en el politopo Π_i (símplex de {0..L_i}) ∩ {Σ medias = M}.
- Sus vértices tienen a lo sumo una coordenada en una arista, es decir dos niveles; las demás son uniformes U_{k_i} con k_i ≤ L_i.
- En cada vértice vale la condición:
  - max k ≤ max L ≤ M;
  - para vértices sin componente de dos niveles, Σk = 2M;
  - para los que tienen una, (N) vale como en "En D_L, (N) vale siempre" de `triangulo_uniformes.md` §4.
- Por el Lema 1 (pesos comunes), WW-disc ⇔ (A1) + (A2-gen). Como enunciado, WW-disc **no es más fuerte** que (A2-gen). Sólo puede convenir como clase para la inducción.

**Por qué conviene como hipótesis inductiva.**
- La clase "no crecientes" es cerrada bajo los recortes naturales: sacar la masa del tope de una coordenada deja otra pmf no creciente.
- La condición es lineal en M y en los L_i.
- A diferencia de (A2-3), no obliga a que la recursión se quede con una sola mezcla, que es justo lo que falló en §1.

**Lo que no funciona para probarla.** Acoplar primero los "largos" K_i (p_i = Σ_k μ_{i,k} U_k) y después aplicar (T) condicional falla. Ya está registrado en `triangulo_uniformes.md` §6: con 0,3δ₀ + 0,7U_4 tres veces haría falta que exactamente dos K_i valgan 4 con probabilidad 1.

## 4. Literatura (2026-12-03)

- **Zenodo** (API). Busqué "joint mixability monotone", "jointly mixable decreasing", "joint mixability discrete" y "mixability lattice". Sólo aparecen trabajos de Shmalo sobre mezclabilidad completa continua (24147256, 24237598, 24432236, 24432310). Nada sobre pmf discretas monótonas.
- **Búsqueda web.** No encontré un criterio discreto para pmf no crecientes en el retículo. Wang–Wang (MOR 2016) Thm 3.2 es el caso continuo. Hay resultados discretos sólo para Bernoulli (arXiv:2604.17490, "Joint exclusivity") y para todas las uniformes del mismo largo (Bellini–Karaşan–Pınar 2016).
- **Puccetti–Wang, "Detecting complete and joint mixability"** (J. Comput. Appl. Math. 2015). El PDF de la página del autor da 404. Según el resumen, es un procedimiento numérico, basado en el algoritmo de reordenamiento, para detectar mezclabilidad con un nivel de confianza. Wang–Wang 2016 lo citan sólo como "verificación numérica del Teorema 3.2 por discretización". No hay enunciado en el retículo.
- **R. Wang, "Current open questions in complete mixability"** (arXiv:1411.6190v3, leído).
  - Las distribuciones discretas en Z aparecen sólo como herramienta de aproximación: la mezclabilidad se conserva por límites débiles.
  - Cita a Haus (2015): decidir si uniformes discretas *arbitrarias* en Z son JM es NP-completo. Esto no contradice WW-disc: allí los soportes no son intervalos.
  - No hay versión en el retículo del Teorema 3.2.
  - Recuerda que, para densidades decrecientes, el mínimo en orden convexo de la suma existe (Jakobsons–Han–Wang 2016). Es el análogo continuo de K_L de este proyecto.
- **Wang–Wang 2016, prueba del Teorema 3.2 (§5.2, leída).** No da enunciados en el retículo.
  - Trabaja con "mezclabilidad aproximada con error C" (clases M_n(K,C), Lema 5.2) y cierra los casos chicos (L_1+L_2+L_3−2M ≤ 6) por aproximación.
  - Pela bloques continuos de ancho proporcional a un t pequeño. Las piezas son U_i = (U[M−(1−β_i)t, M] en la coordenada i, U[0, β_j t] en las otras), ternas de borde del Lema 5.1, con pesos D_i t.
  - Las β_i salen del sistema lineal del Lema 5.7.
  - La inducción es en el número de escalones.
  - **Lo que sí se traslada es la estructura:** cada densidad cede su parte alta, cerca de M, contra el fondo de las otras dos, con proporciones β_i comunes. En el retículo, t no puede ser chico y las β_i t tienen que ser enteros, así que hace falta otro mecanismo para elegir los anchos.

## 5. Próximos pasos (planteados al abrir el archivo; ver §6–§8 para lo que pasó)

1. Buscar una **regla canónica** en E2, o directamente para WW-disc, al estilo del caso S de (T).
   - Por ejemplo: sacar la masa del tope de la coordenada de mayor L_i, con las otras dos antítonas sobre segmentos inferiores, más piezas (T) que rellenen.
   - Herramienta: calcular para muchos estados el conjunto de **todas** las primeras movidas exitosas y buscar una que esté siempre.
2. Probar WW-disc para n = 3 por inducción en ΣL_i, y para n ≥ 4 fusionando como en (T).
   - Ojo: la fusión de dos no crecientes por Pólya no es directa. Hay que ver qué fusión conserva la monotonía.
3. Mirar Puccetti–Wang 2015 antes de invertir más en la prueba.

## 6. Búsqueda de una regla canónica (2026-12-03) [N, negativo]

- **Clase N3** (pmf no crecientes con cualquier cantidad de escalones). La búsqueda de todas las primeras movidas explota: no terminó para A ≤ B ≤ 4 en más de 20 minutos. Se abandonó y el script se borró.
- **En E2** (`a2_04_cadenas.py`), primeras movidas exitosas para los 48 casos con A ≤ B ≤ 4 y b ≤ 5:
  - "Sacar el tope de W (W ≡ b) con X e Y antítonas en [0..M−b]" es una primera movida exitosa en 45 de 48 casos.
  - Las 3 excepciones tienen M = B. Ahí el punto (0, B, 0) es forzado, con masa 1/(B+1), y es él mismo una movida exitosa.
- **Pero como regla aplicada en toda la cadena falla.**
  - "Si hay una L_i = M, el punto forzado; si no, el tope de una coordenada con las otras antítonas abajo": se atasca en el paso 1 en 187 de 198 casos, sea cual sea la coordenada elegida.
  - Causa: después del primer paso, X e Y quedan **crecientes**, y sacar su fondo genera tres niveles o un resto negativo de W.
- **Reglas codiciosas en E2** (A ≤ B ≤ 6, b ≤ 6):
  - "máxima holgura del resto": 52/198 llegan a (T);
  - "máximo θ": 132/198.
  - Ninguna es canónica.
- **Wang–Wang** (§4) resuelven el problema análogo restando tres piezas a la vez, U_i = (i arriba, las otras dos abajo), con anchos que dejan los tres restos con la misma forma corrida.
  - En el retículo la pieza U_i = (i en [M−s_j−s_k..M], j en [0..s_j], k en [0..s_k]) es una terna de borde de Pólya exacta para cualquier s_j, s_k.
  - Pero sólo lleva peso en las coordenadas con L_i = M, el caso justo. Con holgura, Wang–Wang pasan a su caso "D0 > 0", que tratan por aproximación.
  - Queda como idea para (A2-3).

## 7. Lema de absorción y reducción de (A2-4\*) a (A2-3) [D, más verificación exacta; revisado y aceptado en `revision_absorcion.md`, a959f7c]

**Lema de absorción (movida m3).** Sean W = λU_a + (1−λ)U_b, d = b−a, t = (1−λ)d ∈ {1,…,d−1}, y k ≥ 0 con k + a + t ≤ b. Hay un acoplamiento de X ~ U_k y V ~ W con

  X + V ~ W′ := (1−ω)·Unif[0..a+k] + ω·Unif[a+k+1..b],  ω = t/(b+1).

W′ es un escalón no creciente. Si k + a + t < b, W′ = λ′U_{a+k} + (1−λ′)U_b con el **mismo t**, es decir λ′ = 1 − t/(d−k). Si k + a + t = b, W′ = U_b.

*Prueba.*
1. **W por bloques.** W = (1−ω)·U_a + ω·Unif[a+1..b]. En efecto, la masa de W en [a+1..b] es (1−λ)·d/(b+1) = t/(b+1) = ω, y en cada bloque W es constante.
2. **Rama 1** (peso 1−ω). (X, V) con la ley de Pólya de (U_k, U_a) (Lema P de `triangulo_prueba.md`). X ~ U_k, V ~ U_a y X+V ~ U_{a+k} = Unif[0..a+k].
3. **Rama 2** (peso ω).
   - Como k + a + t ≤ b y t ≥ 1, vale k ≤ d−1. Tomo (X, S′) con la ley de Pólya de (U_k, U_{d−1−k}) y pongo V = b − (X + S′).
   - X+S′ ~ U_{d−1}, así que V ~ Unif[b−d+1..b] = Unif[a+1..b].
   - X + V = b − S′ ~ Unif[a+k+1..b].
4. **Mezcla.** X ~ U_k en las dos ramas, V ~ (1−ω)U_a + ω·Unif[a+1..b] = W, y X + V ~ W′.
5. **W′ es no creciente.** Las densidades de los bloques son (1−ω)/(a+k+1) y ω/(b−a−k). La desigualdad

   (b+1−t)/(a+k+1) ≥ t/(b−a−k)

   equivale a (b+1−t)(b−a−k) ≥ t(a+k+1), es decir (b+1)(b−a−k) ≥ t(b+1), o sea k + a + t ≤ b. Es estricta si k + a + t < b.
6. **Forma de W′.** Un escalón de dos niveles con quiebre en a+k es λ′U_{a+k} + (1−λ′)U_b. Su media es (a+k)/2 + ω(b+1)/2 = (a+k+t)/2, así que t′ = (1−λ′)(d−k) = t. ∎

Es la movida m2 de `triangulo_uniformes.md`, pero partiendo W **por bloques** en lugar de por componentes anidadas, y con j distinto en cada rama: j = 0 abajo, j = k arriba.

**Corolario [D].** Toda familia (A2-4\*) se reduce a una (A2-3) con la misma M.
- Sean U_{k1}, U_{k2}, U_{k3}, W con (N) y k₃ + a + t < b. Tomo cualquier i, y llamo k_j, k_l a los otros dos.
- Absorbo U_{k_i} en W: (U_{k_i}, W) → W′ = λ′U_{a+k_i} + (1−λ′)U_b, con el mismo t. Es una fusión en la dirección libre (pegado condicional), así que si (U_{k_j}, U_{k_l}, W′) es JM con suma M, la familia original también.
- **La terna nueva es una (A2-3) válida.**
  - 2M = k_j + k_l + (a+k_i) + t.
  - t ≤ d − k_i − 1, porque k_i + a + t < b.
  - max(k_j, k_l, b) ≤ M por (N) de la familia original.
  - Las cotas M ≤ k_j + k_l, M ≤ k_j + b y M ≤ k_l + b valen porque, para familias no crecientes, la cota superior de (N) es automática (§3): la media de W′ es < b/2.

**Consecuencia.** Con el Lema R (`triangulo_uniformes.md` §4), (A2-gen) se reduce a (A2-3). Con `triangulo_prueba.md` ((A1) para todo L) y las reducciones de `DL.md`, **D_L para todo L ⇐ (A2-3)**. Esto también se lee como: WW-disc para todo n ⇐ WW-disc para n = 3 ⇔ (T) + (A2-3).

**Verificación exacta** (`experimentos/a2_09_absorcion.py 25 12`, en Fraction): la construcción da exactamente X ~ U_k, V ~ W y X+V ~ W′.
```
Absorción, b <= 25: 20150 casos (k + a + t <= b), fallas: 0 []
(A2-4*) con k <= 12, b <= 15: 498 familias; absorber cualquier U_k da (A2-3) válida: sí, en todas
```

**Antes de encontrar la construcción, por LP** (`experimentos/a2_08_fusion4.py`):
- en las 231 familias (A2-4\*) con k ≤ 10 y b ≤ 13, fusionar cualquier U_{k_i} con W da una ley no creciente con soporte ≤ M;
- con b ≤ 12, (U_k, W) → W′ exacto fue factible en los 715 casos con k + a + t < b.

## 8. Lo que queda: (A2-3)

- (A2-3) es lo único que falta para D_L. No admite fusiones, porque quedarían dos componentes.
- **Construcción parcial con la misma idea de bloques.** Si b = B: rama baja (U_A, U_a) con ventana j₁ = M−B; rama alta (U_A, Unif[a+1..b]) con j₂ = A+b−M. Las dos ventanas tilean [M−B..M] con las densidades justas: B+1−t y t puntos.
  - Hace falta j₁ ≤ a y j₂ ≤ d−1, así que cubre sólo una subfamilia. Sin verificar todavía.
- Siguiente idea: tilear el blanco Unif[M−B..M] con ventanas de ramas (bloques de W) × (subintervalos de X), eligiendo los cortes para que los pesos coincidan, como en los pesos racionales del caso S de (T).

## Archivos
- `experimentos/a2_03_recursion.py`: recursión en la clase de una mezcla (70/198).
- `experimentos/a2_04_cadenas.py`: cadenas en la clase E2 (198/198); con `--anillo`, sólo piezas de anillo.
- `experimentos/a2_05_ww_discreta.py`: WW-disc exhaustiva en la clase de dos niveles.
- `experimentos/a2_06_ww_azar.py`: WW-disc al azar con escalones generales, n = 3, 4, 5.
- `experimentos/a2_08_fusion4.py`: fusiones a leyes no crecientes en las bases (A2-4\*), por LP.
- `experimentos/a2_09_absorcion.py`: Lema de absorción, construcción y verificación exacta, y la reducción (A2-4\*) → (A2-3).
