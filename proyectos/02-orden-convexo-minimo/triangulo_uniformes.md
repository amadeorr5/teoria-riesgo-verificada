# Lema del triángulo (T) y caso (A2) de D_L

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para buscar literatura, escribir y correr las verificaciones exactas y explorar las reducciones.

Este archivo es nuevo y no modifica nada del proyecto. Retoma `DL.md` y `hacia_DL_y_KL.md` §1.4–1.5. Notación: U_k es la uniforme en {0,…,k}, y una familia es **mezclable (JM)** con suma M si tiene un acoplamiento con suma ≡ M.

## Resumen

- **(T) ya está en la literatura.** Además, la versión publicada cubre cualquier n, no sólo tres componentes: Perchet, Rigollet y Le Gouic, Prop. 15.
  - *Situación precisa (2026-12-03, tras `revision_triangulo.md`).* El **enunciado** se cita a ellos. La **prueba de arXiv** (v3, y v2 que es igual) tiene un error reparable: en el caso 1 los pesos suman más que 1, los casos 2–3 tienen erratas y no se verifican las marginales. La versión publicada en OR no la pude leer. **Nuestra prueba completa está en `triangulo_prueba.md`** [D], con la construcción verificada de forma exacta para todo A ≤ B ≤ C ≤ 40.
  - Con esa cita, **(A1) queda cerrado para todo L** (ver §3).
  - Lo verifiqué con certificados exactos para todo A ≤ B ≤ C ≤ 12, en los casos par e impar.
  - [D por cita, más N/certificado propio.]
- **(A2) sigue abierto en general.** Lo que sí está:
  - lo reduje a dos familias base de 3 y 4 componentes. La reducción para 4 o más uniformes está probada [D];
  - las dos bases están verificadas con acoplamientos exactos en rangos amplios [N + certificados];
  - no tengo prueba a mano de las bases.
- **Consecuencia.** D_L para todo L todavía no está probado: depende de (A2).

## 1. (T): enunciado exacto

**(T, par).** Sean 0 ≤ A ≤ B ≤ C con A+B+C par. Entonces (U_A, U_B, U_C) es JM con suma (A+B+C)/2 **si y sólo si C ≤ A+B**, con la desigualdad no estricta.
- *Necesidad.* El evento {Z = C} obliga a X+Y = (A+B−C)/2 ≥ 0.
- *Caso C = A+B.* Es la construcción por partición de §1.2.

**(T, impar).** Sean 0 ≤ A ≤ B ≤ C con A+B+C impar y m = (A+B+C)/2. Hay un acoplamiento con suma en {m−½, m+½} **si y sólo si C ≤ A+B+1**.
- *Suficiencia.* La terna ordenada de (A+1, B, C) es par y cumple el triángulo:
  - C ≤ (A+1)+B;
  - A+1 ≤ B+C;
  - B ≤ A+1+C.

  Por (T, par) hay un acoplamiento (X′, Y, Z) con X′ ~ U_{A+1} y suma m+½. Dado X′, la fusión de Pólya (§1.1) en sentido inverso (pegado condicional) da X ~ U_A y E ~ U_1 con X + E = X′. Entonces X + Y + Z = m + ½ − E ∈ {m−½, m+½}.
- *Necesidad* (corregida 2026-12-03 según `revision_triangulo.md`). En {Z = C}, X+Y = S − C ≥ 0 para algún valor S ≤ m+½ de la suma. Entonces C ≤ m+½, es decir C ≤ A+B+1.

**Verificación propia** (`experimentos/tri_01_triangulo.py 12`):
- Recorre todas las 455 ternas 0 ≤ A ≤ B ≤ C ≤ 12.
- En las ternas donde la condición vale, el acoplamiento se certifica de forma exacta:
  - LP (HiGHS) sobre los puntos con la suma admitida;
  - re-solución en `Fraction` sobre el soporte;
  - comprobación exacta de las marginales, la no negatividad y las sumas.
- En las ternas donde la condición falla, el LP es infactible (en flotante).
- Resultado: par/sí 140, par/no 91, impar/sí 154, impar/no 70. Ninguna discrepancia.
- La condición es exactamente "C ≤ A+B" en el caso par y "C ≤ A+B+1" en el impar.

Salida:
```
N = 12: ternas 455, {'par_si': 140, 'par_no': 91, 'impar_si': 154, 'impar_no': 70}; discrepancias = 0
```

## 2. Literatura

- **Perchet, Rigollet y Le Gouic**, "An algorithmic solution to the Blotto game using multimarginal couplings", *Operations Research* 72(5) (2024) 2061–2075; arXiv:2202.07318. **Proposición 15:** las uniformes discretas Unif{0,…,k_i}, i = 1..n, son JM si y sólo si sus análogas continuas Unif[0,k_i] son JM y Σk_i es par.
  - Por Wang–Wang (2016), Teorema 3.1, la condición continua es la desigualdad del polígono max k_i ≤ Σ_{j≠i} k_j.
  - La prueba está en el apéndice: reduce a n = 3 por inducción, como en el caso continuo, y para n = 3 hace una inducción en el máximo con descomposiciones explícitas en tres casos (A = B = C; A < B = C; B < C).
  - Leí el enunciado y la estructura de la prueba en la versión de arXiv (descargada al scratchpad, `p02tri_prl/`), pero **no la verifiqué línea por línea**. La versión publicada pasó referato.
  - **Actualización 2026-12-03.** La revisión encontró que la prueba de arXiv v3 no está completa: en el caso 1 los pesos dan masa total > 1 (8/7 con ℓ = 6, 29/27 con ℓ = 8); los casos 2–3 tienen erratas; las marginales de las piezas nunca se verifican. Es reparable. arXiv v2 (NSF-PAR) tiene la misma prueba. La versión de OR y su apéndice no están accesibles (403 en INFORMS; HAL sólo tiene noticias sin archivo). Por eso escribí una prueba propia completa, en `triangulo_prueba.md`.
  - La reducción de n > 3 a n = 3 necesita fusionar **las dos longitudes más chicas**: así el polígono se conserva, porque ℓ_1+ℓ_2 ≤ ℓ_3+ℓ_4. Fusionar otro par puede romperlo; por ejemplo, (1,1,1,3) → (4,1,1). Ver `triangulo_prueba.md` §5.
- **Keevash y Lim**, arXiv:2605.00816 ("On the largest sum-free subset of the lattice cube"); corregido 2026-12-03, antes decía por error "Lepsveridze, Sun y sucesores", a quienes ellos citan por el método. Citan exactamente esto como Lemma 2.1 ("[12, Proposition 15] … jointly mixable iff r+s+t is even and r,s,t satisfy the triangle inequality") y lo usa como base de una inducción. Es una confirmación independiente de que el enunciado se usa y se acepta.
- **Bellini, Karaşan y Pınar**, "Joint mixability of some integer matrices", *Discrete Optimization* 20 (2016) 90–104 (Zenodo 14466220). Tratan matrices cuyas columnas son permutaciones de {0,…,m}, es decir el caso de todas las k_i iguales (Lemas 3–4 y teorema para "complete consecutive integers matrices"), y el gap 0/1. No cubren k_i distintos.
- **Wang–Wang**, MOR 41(3) (2016) 808–826. El Teorema 3.1 es el caso continuo de uniformes, con una construcción de 6 piezas. El Teorema 3.2 es el caso de densidades decrecientes. Su prueba es por aproximación (clases M_n(K,C) con error C → 0 y límites), así que no pasa directamente al retículo.
- **Zenodo** (API, 2026-12-03). Busqué "joint mixability", "jointly mixable", "complete mixability", "completely mixable", "\"discrete uniform\" mixability", "mixability uniform integers", "\"joint mix\" uniform", "Blotto mixability" y "mixability".
  - El único registro sobre el tema discreto es el de Bellini–Karaşan–Pınar.
  - Los demás son de Shmalo (mezclabilidad completa continua, n grande), Martinevski y Jayadevan (continuos) y Anonymous 21881537 (agregación multiclase). Ninguno trata uniformes discretas de distinto largo ni mezclas λU_a + (1−λ)U_b.
- **No encontré** una versión discreta del Teorema 3.2 de Wang–Wang (pmf no crecientes), que es lo que pide (A2).

## 3. (A1) para todo L, cerrado por cita [D]

- Una familia (A1) de `DL.md` es una tupla (U_{k_i}) con k_i ≤ L ≤ m = Σk_i/2.
  - Entonces max k_i ≤ L ≤ m, y por lo tanto max k_i ≤ Σ_{j≠i} k_j: vale el polígono.
  - Si Σk_i es par, es JM por la Prop. 15 de Perchet–Rigollet–Le Gouic. La prueba completa propia está en `triangulo_prueba.md` §4–§5.
  - Si es impar, se agrega U_1 como en §1. La familia aumentada cumple el polígono y tiene suma par, así que S ∈ {m−½, m+½}.
- Esto sustituye la prueba en dos pasos de `hacia_DL_y_KL.md` §1.3: allí, la fusión más (T) con n = 3. Esa prueba también es correcta con (T) citado.

## 4. (A2): enunciado, movidas y reducción

**(A2-gen) [C].** Familia (U_{k_1},…,U_{k_n}, W), con W = λU_a + (1−λ)U_b, 0 ≤ a < b, λ ∈ (0,1) y media total M entera. Sea S = Σk_i + b, y llamemos ℓ a cada uno de k_1,…,k_n, b.
- La condición es **(N):** max ℓ ≤ M, y M ≤ S − ℓ para cada ℓ.
- Si vale (N), la familia es JM con suma M.
- (N) es necesaria por los soportes.
- Con d = b−a y t = (1−λ)d, la integralidad de M obliga a t = 2M − Σk − a ∈ {1,…,d−1}.

**En D_L, (N) vale siempre.** M ≥ L ≥ max ℓ. Además cada componente tiene media ≤ ℓ/2, y la de W es < b/2, así que S > 2M y S − ℓ > 2M − ℓ ≥ M. Por lo tanto (A2-gen) implica el caso (A2) de `DL.md`.

**Movidas.** Son fusiones en la dirección libre: si la familia fusionada es JM con suma M′, la original es JM con suma M, por pegado condicional sobre el componente fusionado.
- **m1.** (U_p, U_q), con p ≤ q, se fusiona en j + U_{p+q−2j}, con 0 ≤ j ≤ p, y M′ = M − j.
  - Por (T, par) con la terna (p, q, C = p+q−2j), que cumple el triángulo y tiene suma par, X+Y+Z ≡ p+q−j. Entonces X+Y = j + (C−Z), con C−Z ~ U_C.
- **m2.** (U_k, W) se fusiona en j + (λU_{a+k−2j} + (1−λ)U_{b+k−2j}), con 0 ≤ j ≤ min(k,a), y M′ = M − j.
  - Se hace por ramas: con peso λ, (T) para (k, a, a+k−2j); con peso 1−λ, (T) para (k, b, b+k−2j).
  - En las dos ramas la marginal de U_k es U_k. La mezcla resultante tiene el mismo λ y el mismo d.

**Lema R [D].** Si la familia cumple (N) y tiene n ≥ 4 uniformes, la movida m1 sobre los dos k más chicos p ≤ q, con algún j entero, deja una familia que cumple (N) y tiene n−1 uniformes.

*Prueba.* Sea O el resto (las otras uniformes y b). La familia nueva cumple (N) si y sólo si j está en

  [max(0, p+q−M, M−Σ_O), min(p, M − max_O, min_{i∈O}(S − ℓ_i − M))].

Hay que ver que cada cota inferior es ≤ cada cota superior. Todas son enteras.
- **Las que salen de (N).** 0 ≤ p, 0 ≤ M − max_O y 0 ≤ S − ℓ_i − M salen de (N). También M − Σ_O ≤ p, que equivale a M ≤ S − q.
- **p+q−M ≤ p.** Equivale a q ≤ M.
- **p+q−M ≤ S − ℓ_i − M.** Equivale a p + q + ℓ_i ≤ S.
- **M − Σ_O ≤ M − max_O.** Trivial.
- **M − Σ_O ≤ S − ℓ_i − M.** Como 2M = Σk + a + t ≤ Σk + b − 1 < S = p+q+Σ_O, alcanza con ℓ_i ≤ Σ_O.
- **p+q−M ≤ M − max_O.**
  - Si max_O es una uniforme k*, entonces p+q+k* ≤ Σk < 2M.
  - Si max_O = b, alcanza con p+q ≤ M, porque b ≤ M. Con n ≥ 4 uniformes, los dos k más chicos suman a lo sumo Σk/2 < M. ∎

**Consecuencia [D].** (A2-gen) se reduce a familias con 2 o 3 uniformes.
- **1 uniforme.** No ocurre: (N) daría M ≤ k y M ≤ b, pero M = k/2 + E W < k/2 + b/2.
- **3 uniformes, k₁ ≤ k₂ ≤ k₃.** La prueba anterior sigue valiendo, salvo la última desigualdad cuando b > k₃ y k₁+k₂+b > 2M.

Quedan dos bases:
- **(A2-3):** U_A, U_B y W, con max(A,B,b) ≤ M ≤ min(A+B, A+b, B+b). Así se escribe (N) para tres componentes.
- **(A2-4\*):** 3 uniformes k₁ ≤ k₂ ≤ k₃ < b, más W, con (N) y k₁+k₂+b > 2M; equivalentemente, k₃ + a + t < b.

Algunas (A2-4\*) se reducen igual con otra movida (otro par u otro j en m2). En los rangos chequeados, las que no admiten ninguna movida son exactamente las (A2-4\*) en las que falla la canónica. Para k ≤ 10 y b ≤ 10 hay 49, por ejemplo:
- (3,3,3; a=0, b=5, M=5);
- (4,4,4; 0,7, M=7);
- (5,5,5; 2,9, M=9).

Las hay para todos los tamaños.

**Chequeo combinatorio de R** (`tri_03_reduccion.py 9 5 9`): en 160 991 familias (N), con hasta 5 uniformes, k ≤ 9 y b ≤ 9, la fusión canónica falla sólo con 3 uniformes, en 29 familias, y son justo las que no tienen ninguna movida. Coincide con el Lema R.

## 5. Verificación de las bases [N + certificados exactos]

- **(A2-3)**, con `tri_02_mezcla3.py 10 8`: todos los A ≤ B ≤ 10, 0 ≤ a < b ≤ 8 y t admisible.
  - Bajo la condición: 1206 casos, todos con acoplamiento exacto.
  - Fuera de ella: 1554 casos, todos con LP infactible.
  - La condición conjeturada es exactamente la necesaria. Coincide con el 0/432 de `hacia_DL_y_KL.md` §1.5.
  ```
  NAB=10, Nb=8: casos {'si': 1206, 'no': 1554}; discrepancias = 0
  ```
- **(A2-4\*)**, con `tri_05_base4.py 10 13`: 216 familias con k ≤ 10 y b ≤ 13, todas con acoplamiento exacto. Las 141 "atascadas" con k, b ≤ 12 (`tri_04_atascadas.py 12 12`) también tienen acoplamiento exacto.
  ```
  Kmax=10, bmax=13: familias (A2-4*) = 216; con acoplamiento exacto = 216
  Kmax=12, bmax=12: atascadas = 141; con acoplamiento exacto = 141
  ```

## 6. Qué falta y qué intenté

- **Falta una prueba de (A2-3) y (A2-4\*) para todos los parámetros.** Con eso, D_L queda probado para todo L sin cómputo: las reducciones de `DL.md` (vértices y pares), más §3, más el Lema R.
- **(A2-3) no admite fusiones.** Cualquier fusión deja 2 componentes, y una mezcla estricta nunca es JM con una sola uniforme. Hace falta una construcción directa.
  - Una reformulación útil: (A2-3) equivale a acoplar X ~ U_A con W de modo que X + W ~ U{M−B,…,M}.
  - Otra: acoplar U_A con U_B de modo que M − (X+Y) ~ W.
- **Descomponer con pesos comunes (Lema 1 de `DL.md`) en ternas de uniformes en intervalos no alcanza tal cual.**
  - U_A sólo se parte en dos uniformes de intervalo con pesos (j+1)/(A+1).
  - Todo acoplamiento de dos uniformes cuya suma es uniforme da una ventana centrada en (A+B)/2. La ley de M − W es una escalera no simétrica, así que no es mezcla de ventanas centradas.
  - Partir en mitades superior e inferior obliga a A+B+2 = b−a, que es imposible.
  - Hay que usar piezas de intervalo con solapamiento, o una recursión en λ, como hacen Perchet–Rigollet–Le Gouic para (T).
- **Idea a probar.** Una inducción explícita en b, o en A+B+b, al estilo de su Prop. 15, buscando por LP las descomposiciones con piezas (T) y (A2-3) más chicas y generalizándolas.
- **Lo que no sirve:**
  - el redondeo del caso continuo de Wang–Wang (el error es de una unidad por componente);
  - acoplar primero los "largos" K_i de la representación como mezcla de uniformes. Falla: con p = 0,3δ₀ + 0,7U_L tres veces y L = 4, haría falta que exactamente dos K_i valgan L con probabilidad 1.

## 7. Estado

| Afirmación | Estado |
|---|---|
| (T) par: JM ⇔ C ≤ A+B | **[D] revisado** (de35131); enunciado **conocido** (Perchet–Rigollet–Le Gouic 2024, Prop. 15, para todo n), con la prueba de arXiv incompleta pero reparable; **[D] prueba propia en `triangulo_prueba.md`**, construcción verificada exacta para C ≤ 40 |
| (T) impar: suma en dos enteros ⇔ C ≤ A+B+1 | **[D]**, probado en `triangulo_prueba.md` §3 y §6 (revisado, de35131) |
| (A1) de D_L para todo L | [D] por la cita y por `triangulo_prueba.md` |
| Movidas m1, m2 y Lema R (≥ 4 uniformes → 3) | [D]; chequeo combinatorio coincide |
| (A2-4\*) | **[D]** se reduce a (A2-3) por el Lema de absorción (`a2_bases.md` §7, 2026-12-03, pendiente de revisión) |
| (A2-3) | [C], con verificación exacta en los rangos de §5 y cadenas explícitas (`a2_bases.md` §2) |
| D_L para todo L | [C], equivale a (A2-3) sola (`a2_bases.md` §7) |

## Archivos
- `experimentos/tri_comun.py`: LP más certificado exacto.
- `experimentos/tri_01_triangulo.py`: (T) en los casos par e impar.
- `experimentos/tri_02_mezcla3.py`: (A2-3).
- `experimentos/tri_03_reduccion.py` y `tri_03_reduccion_lib.py`: movidas y Lema R.
- `experimentos/tri_04_atascadas.py`: familias sin movida.
- `experimentos/tri_05_base4.py`: (A2-4\*).
- `experimentos/tri_06_prueba_T.py`: construcción explícita de (T) de `triangulo_prueba.md` (sin LP) y verificación exacta.
- Las salidas están copiadas en este archivo. No dejo `.txt` sueltos para no agregar archivos fuera de los pedidos.
