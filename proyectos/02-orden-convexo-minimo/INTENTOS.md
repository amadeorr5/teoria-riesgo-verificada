# Registro de intentos: DJM → C3 → C1

Cada intento de demostración, con qué se probó, qué pasó y por qué se descarta o se sigue.
Formato: número, fecha, idea en una línea, resultado, archivo.

## Objetivo
- **DJM** (ver BITACORA, 02/12): pmf decrecientes en {0..L_i}; S ∈ {c, c+1} alcanzable ⇔ (i)–(iv).
- **C3**: pmf decrecientes heterogéneas ⇒ existe la suma mínima en orden convexo.
- **C1**: pmf log-cóncavas ⇒ existe la suma mínima.

## Intentos

1. **(02/12) Arcos apilados para μ > 2 en {0,1,2}** (exp18): F_i como arcos consecutivos y G_i por flujo. Falla (52/300 con n = 3). Descartado.
2. **(02/12) Reducción a uniformes** (exp24): toda pmf decreciente es mezcla de uniformes U{0..m}; acoplar los índices de mezcla para que cada combinación sea mezclable con el mismo c. Falla en 48/135 casos donde DJM vale. La descomposición es demasiado rígida. Descartado.
3. **(02/12) Paso de inducción con dos riesgos** (en papel): con dos riesgos, X_1 + X_2 ∈ {c, c+1} es alcanzable ⇔ c − X_2 ≤_st X_1 ≤_st c + 1 − X_2 (acoplamiento por cuantiles). Correcto, pero inducir sobre n deja un subproblema de la misma dificultad. En pausa.
4. **(02/12) Facetas para soportes {0..3}** (exp25): todas las facetas no triviales tienen coeficientes 0/±1, o sea son desigualdades de conteo sobre conjuntos de niveles. Apoya la conjetura H en general.
5. **(02/12) Construcción nivel por nivel** (exp26): exigir que cada B_t = #{i: X_i ≥ t} tome dos valores falla en la mitad de los casos. Descartado.
6. **(02/12) Fusión de decrecientes** (exp27): dos pmf decrecientes se pueden acoplar con suma decreciente (300/300), y U{0..a} + U{0..b} puede ser exactamente U{0..a+b} (a, b < 10). Verificado numéricamente, sin demostración (el greedy por antidiagonales y la construcción con pisos no sirven). Útil para una inducción por fusiones.
7. **(02/12) DJM es FALSA tal como estaba enunciada.** Contraejemplo con n = 2: X_1 ∝ (0.3214, 0.2857, 0.2381, 0.1548) en {0..3}, X_2 ∝ (0.359, 0.3333, 0.3077) en {0..2}, c = 2, μ = 2.175. Cumple (i)–(iv) pero no es alcanzable: falla P(X_1 ≥ 1) + P(X_2 ≥ 2) ≥ 1, una desigualdad de conteo que mezcla niveles de dos riesgos. Las condiciones de "una sola cola" del Lema no alcanzan. Los barridos de exp22–23 no lo encontraron porque es raro al azar. **Hay que corregir el enunciado** (intento 8).
8. **(02/12) Corrección de DJM con desigualdades de conteo** (exp28, exp29).
   - Familia de intervalos de niveles (para cada i, I_i = {s+1..s+k}; funcional E min((X_i − s)_+, k)): caracteriza la factibilidad con pmf decrecientes en 250/250 casos; con pmf arbitrarias falla en 2/250 (ahí hacen falta conjuntos no intervalos, consistente con H).
   - **Familia prefijo/sufijo** (para cada i, o bien E min(X_i, k_i) o bien E (X_i − k_i)_+): caracteriza en **400/400** casos decrecientes, n = 2, 3, 4.
   - **Conjetura DJM2 (reemplaza a DJM):** con pmf decrecientes, S ∈ {c, c+1} es alcanzable ⇔ para toda partición {1..n} = P ∪ Q y todos los k_i, 
     m ≤ Σ_{i∈P} E min(X_i, k_i) + Σ_{j∈Q} E (X_j − k_j)_+ ≤ M,
     con m, M el mínimo y máximo de esa misma suma evaluada en los patrones x con Σx ∈ {c, c+1}. El "sólo si" es inmediato (cada desigualdad es necesaria). Contiene a (i)–(iv) (P o Q vacíos con k iguales) y al contraejemplo del intento 7.
   - Plan de prueba en dos partes: (H) las desigualdades de conteo describen el poliedro para cualquier marginal; (R) con τ_{i,t} = P(X_i ≥ t) convexa y decreciente en t, las de prefijo/sufijo implican todas las demás.
9. **(02/12) Conjetura H con marginales arbitrarias** (exp30): para soportes {0..L_i} con L_i ≤ 3, n = 2, 3: factibilidad ⇔ todas las desigualdades de conteo (subconjuntos arbitrarios de niveles) en **300/300** casos. H es la pieza general: daría un criterio exacto para cualquier marginal, y serviría también para C1.
   - Con n = 2, H se reduce al criterio de banda c − X_2 ≤_st X_1 ≤_st c + 1 − X_2 (desigualdades con un nivel por riesgo), que ya está demostrado. **H vale para n = 2.**
   - Observación para (R) con n = 2: con τ_i convexas, h(t) = τ_1(t) + τ_2(c+2−t) es convexa, así que "h ≤ 1" se chequea en los extremos; pero "g(t) = τ_1(t) + τ_2(c+1−t) ≥ 1" es una cota inferior de una convexa y NO se reduce a extremos ni a promedios de ventanas. Ahí está la dificultad.
10. **(02/12) H en instancias más grandes** (exp31): facetas de conv{patrones} para L = (4,4,4) (todo c) y (3,3,3,3) (c ≤ 6): todas con coeficientes 0/±1. Apoyaba H... hasta el intento 13.
11. **(02/12) Soporte {0,1,2}, decrecientes: estructura de tres componentes** (exp32): se puede exigir a la vez N_A = #{X_i ≥ 1} ∈ {⌊T⌋, ⌈T⌉}, N_B = #{X_i = 2} ∈ {⌊Q⌋, ⌈Q⌉} y S ∈ {c, c+1}: 356/356 casos (n = 2..6). Sigue.
12. **(02/12) B en arcos consecutivos + P por flujo** (exp33, exp34): B_i = {X_i = 2} como arcos consecutivos (CUALQUIER orden) y P_i = {X_i = 1} elegido por un LP de transporte fuera de B_i con N_P + 2N_B ∈ {c, c+1}: factible en 171/171 (todos los órdenes) y 584/584 (orden al azar, n ≤ 9, incluidas leyes planas y extremas). Más fuerte (exp34): vale para CUALQUIER conjunto aleatorio β = {X_i = 2} con |β| ∈ {G, G+1} (peor caso por LP sobre las leyes de β, 135/135). Por Hoffman/Gale esto se reduce a dos familias de desigualdades (U), (L) indexadas por J ⊂ {1..n}; las más ajustadas son siempre J = todo. **Ruta de prueba del caso L = 2 completo (μ > 2).** Sigue en el intento 14.
13. **(02/12) La conjetura H es FALSA** (exp31b, exp35). Para L = (5,4,3), c = 5, qhull da 6 facetas con coeficiente 2 (también para (5,5,4), c = 5: 22). Contraejemplo exacto: X_1 ∝ (150, 43, 100, 207, 36, 164)/700, X_2 ∝ (150, 36, 314, 93, 107)/700, X_3 ∝ (300, 93, 100, 207)/700, μ = 4113/700: cumple TODAS las desigualdades de conteo (holgura mínima 1/700) pero viola la faceta τ_{1,2}+τ_{1,3}+2τ_{2,1}+2τ_{2,3}+τ_{3,1}+τ_{3,3}... ≤ 4 (válida en todos los patrones: certificado de Farkas), así que S ∈ {5,6} no es alcanzable. El LP lo confirma. Coincide con la advertencia del radar (R6, X-ray polytope: facetas con coeficientes > 1). **H se descarta para marginales arbitrarias**; DJM2 (sólo decrecientes) queda abierta y hay que testearla con L ≥ 5.
14. **(02/12) DEMOSTRADO: C3 con soporte {0,1,2} (Teorema A), para todo n y todo μ.** Prueba en `teorema_L2.md`.
   - Los "2" se ponen como cualquier conjunto de Bernoulli β con |β| ∈ {G, G+1}.
   - Los "1" se ponen por flujo fuera de β, con |π| ∈ {c+1−2|β| − 1, c+1−2|β|}.
   - Por Hoffman, el flujo existe si y sólo si valen (U) y (L) para todo J ⊂ {1..n}.
   - Cada desigualdad se prueba con un certificado puntual: combinación convexa de "átomos" que vienen de r ≥ p, r ≥ 1/3, p ≥ q, μ < c+1, μ ≥ c y T > 1. Hay casos generales para c ≥ 3G+2 o 3G+3 y familias explícitas en G para c ∈ {3G, 3G+1, 3G+2}.
   - Verificación exacta de los certificados: `verifica_lema_P.py` (G ≤ 40, unos 4,8 millones de desigualdades, todas OK).
   - Control directo del Lema P por LP con β no de arcos: `exp36`, 373/373.
   - Estado: demostrado en papel, sin Lean.
15. **(02/12) Capas de arriba hacia abajo con L = 3** (exp37): fijar {X_i = 3} como arcos consecutivos, en orden al azar, no pierde factibilidad (113/113 casos factibles, n = 2..4). Es la primera pieza de una inducción por capas. Falta el análogo del Lema P con dos niveles debajo.
16. **(02/12) DJM2 es FALSA** (exp38). Contraejemplo con n = 2: X_1 ∝ (17, 11, 11, 8)/47 y X_2 ∝ (2, 2, 1, 1)/6, ambas decrecientes; c = 2, μ ≈ 2.379. Cumple todas las desigualdades prefijo/sufijo, pero no la de banda P(X_1 ≥ 1) + P(X_2 ≥ 2) ≥ 1 (30/47 + 1/3 < 1). El nivel 2 de X_2 es intermedio (L_2 = 3), así que no es ni prefijo ni sufijo. En exp29 no apareció porque los soportes eran cortos.
17. **(02/12) Conjetura DJM3: familia de INTERVALOS de niveles** (exp39). Con pmf decrecientes, n = 3 y L ≤ 5 (leyes con escalones y mezclas de uniformes): 200/200. Con n = 2 está **demostrada**: los niveles sueltos son intervalos, todos los intervalos son necesarios y la banda alcanza. Con pmf arbitrarias falla (exp28: 2/250). **Reemplaza a DJM2.**
18. **(02/12) Teorema A con Bernoulli arbitrarias** (exp40): si se agregan Bernoulli con p > 1/2 (no decrecientes), S ∈ {⌊μ⌋, ⌈μ⌉} deja de ser alcanzable (18/373). La hipótesis de monotonía en cada componente no se puede sacar.
19. **(02/12) Estructura del mínimo con L ≤ 3 cuando no alcanzan dos puntos** (exp41): con T > 1 la mínima vive en tres enteros consecutivos, {c, c+1, c+2} (cola superior excluyente; 39 casos) o {c−1, c, c+1} (8 casos). En el segundo tipo el dual óptimo de m_k está formado por potenciales de conteo. Sigue abierto cómo probarlo.
20. **(02/12) Verificación simbólica del Lema P** (`verifica_lema_P_simbolico.py`): las 9 familias paramétricas de certificados valen para todo G ≥ G_0, con polinomios en G de coeficientes ≥ 0 tras desplazar a G_0. Los G chicos están en `verifica_lema_P.py`. Con esto la prueba del Teorema A queda completa (en papel + chequeo mecánico).
21. **(02/12) Marginales iguales y decrecientes** (exp42): el mínimo existe en 150/150 casos y coincide con la ley explícita "cola superior excluyente + cuerpo en dos enteros" (leyes_G) en 149/150. Hay una excepción, así que tampoco ahí la forma explícita es universal. No se sigue por ahora.
22. **(02/12) L = 3: qué conteos por nivel pueden ser de dos valores** (exp43): N_3 = #{X=3} y N_2 = #{X ≥ 2} se pueden fijar de dos valores sin perder factibilidad (133/133). En cambio, #{X = 2} de dos valores falla 8/133, y los tres N_t juntos fallan 28/133.
23. **(02/12) Capas anidadas A3 ⊂ A2 ⊂ A1 con la del medio ARBITRARIA** (exp44): A3 en arcos, D = A2 minus A3 elegido por LP con objetivo al azar (N_2 de dos valores) y los 1 por flujo. La última etapa falla 11/103 casos (16/131 con μ ≥ 3). **A diferencia del caso L = 2, la capa del medio no puede ser cualquiera.**
24. **(02/12) Peso de las capas de arriba V = 2N_2 + N_3** (exp45): exigir V en una ventana de ancho 2 (o 1) pierde factibilidad en la mayoría de los casos. La capa de abajo tiene que compensar una variación grande de V.
25. **(02/12) Reducción de L = 3 al Teorema A por estados de la capa de arriba** (exp46). Se piden pmf condicionales decrecientes en {0,1,2} en cada estado de A3, con la media en la ventana. Pierde 65 de 157 casos factibles, con cualquier orden de arcos. Causa (caso testigo): cuando X_1 = 3, los demás deben valer 0; eso consume masa en 0 y el cuerpo condicional deja de ser decreciente. Hace falta un Teorema A para leyes "decrecientes con déficit en 0".
26. **(02/12) La construcción del Teorema A con pmf ARBITRARIAS en {0,1,2}** (exp47): β en arcos más flujo falla 27/227 con un orden al azar y 5/227 con cualquier orden. Con leyes generales, la capa de los 2 tiene que elegirse con más cuidado.
27. **(02/12) Forma de la mínima con L ≤ 3 cuando no alcanzan dos puntos** (exp48). Con n ≥ 3 y T > 1 es SIEMPRE la ley explícita G_3: los {X_i = 3} son excluyentes y dan S = 3, y el cuerpo vive en {1,2}. Pasa con c = 1 (71 casos) y con c = 2 (13). Las 3 excepciones tienen n = 2, donde el mínimo existe por contramonotonía.
28. **(02/12) μ ≥ 3 con L ≤ 3** (exp49): S ∈ {c, c+1} es alcanzable en 198/198 casos (n = 3..7).
29. **(02/12) Dicotomía P/Q con L ≤ 3** (exp50). Sea W = Σ P(X_i = 3).
   - **(Q)** Si μ − 2 ≤ W, G_3 es alcanzable en 71/71 casos con n ≥ 3. Coincide exactamente con las condiciones del teorema c = 1 (leyes arbitrarias) aplicadas al cuerpo; candidata a prueba elemental.
   - **(P)** Si μ − 2 ≥ W, dos puntos alcanzan en 319/320 casos con n ≥ 3. La excepción, X_1 = (.7,.1,.1,.1), X_2 = (.479,.292,.188,.042), X_3 = (.421,.404,.175,0), μ = 2.146, no es ni dos puntos ni G_3. Su mínima es {1,2,3} con P(S=3) = .1498 > max(W, μ−2), un **tercer régimen no explícito**.
   - Estructura conjeturada para L ≤ 3, T > 1:
     - si μ ≥ 3, dos puntos;
     - si μ < 3, la mínima es un acoplamiento con S ∈ {1,2,3} que minimiza P(S = 3).
30. **(02/12) Conjetura K3** (exp51): con pmf decrecientes, L ≤ 3, T > 1 y μ < 3, hay un acoplamiento con S ∈ {1,2,3} que minimiza E(S−2)_+ entre TODOS los acoplamientos: 213/213. Equivale a que el mínimo exista con soporte en {1,2,3}. Cubre los regímenes "dos puntos", "G_3" y el tercero, no explícito. Ojo: (Q) del intento 29 no siempre vale (con n = 3, perturbando un caso de n = 2, G_3 no es alcanzable), pero K3 sí.
31. **(02/12) Vía Σ-contramonotonía** (exp52). Sea π* el acoplamiento que minimiza E S² entre los que alcanzan m_2. Es Σ-contramonótono, porque cualquier intercambio que reduzca la dispersión baja E S² sin subir E(S−2)_+.
   - **DEMOSTRADO:** si π es Σ-CM y T > 1, entonces S ≥ 1 c.s., para cualquier marginal en ℕ. Si el vector 0 estuviera en el soporte, la condición de Σ-CM entre 0 e y obliga a que y tenga una sola coordenada no nula, para todo y del soporte; eso es exclusividad, y daría T ≤ 1.
   - Numérico: todo acoplamiento Σ-CM generado por descenso de intercambios, con pmf decrecientes, L ≤ 3, T > 1 y μ < 3, tiene S ≤ 3 (114/114). Si se prueba S ≤ 3 para Σ-CM, sale K3, y con eso C3 para L ≤ 3 cuando μ < 3.
32. **(02/12) "Σ-CM ⇒ mínimo" es falso aun con pmf decrecientes** (exp53): 4 de 60 acoplamientos Σ-CM no son el mínimo, uno de ellos con L = 4. La Σ-CM sólo sirve combinada con la optimalidad para un k (como en π*).
33. **(02/12) Correcciones del Teorema A según la revisión independiente** (`revision_teorema_A.md`: correcto, con 6 huecos de redacción). Cambios en `teorema_L2.md`:
   1. los cuatro casos de corte de la red de Hoffman, con fuente σ y sumidero τ;
   2. (F0) μ ≤ n;
   3. la ley conjunta P(β=b)·w_b(π), con el politopo restringido a b^c;
   4. se saca el comentario vacuo "m < G" y se justifica que t = G es alcanzable en (La);
   5. se dice explícitamente que los casos sueltos y los de G chico se verifican por enumeración exacta finita (`verifica_lema_P.py`);
   6. el LP de 755 casos queda como control, no como parte de la prueba.
34. **(02/12) ¿Σ-CM sola alcanza para la forma de la mínima?** (exp54). Con L ≤ 3 y μ ≥ 3, los 14 acoplamientos Σ-CM generados son de dos puntos. Pero con L ≤ 2 aparece uno Σ-CM que NO es de dos puntos: X ∝ (12,9,3), (9,9,6), (13,11), con S = 3 > c+1. **La Σ-CM sola no basta**, ni siquiera en el caso del Teorema A: hay que combinarla con la optimalidad para un k, como en π* (mínimo de E S² entre los acoplamientos que alcanzan m_2).
    - Para S ≤ 3 en K3, las configuraciones locales que deja la Σ-CM (con el punto de suma mínima) son pocas: por ejemplo y = 3e_i + e_m frente a x = e_m, o y = 2e_i + 2e_j frente a x = 2e_m. La contradicción tiene que venir de las marginales decrecientes, no de pares aislados.
    - Queda abierto. Es el próximo paso concreto.
35. **(02/12) Archivo de prueba `lema_sigma_cm.md`.** Contiene:
    - Lema 1, el intercambio por bloques: preserva las marginales, y E φ(S) no sube si φ es convexa;
    - Lema 2: π* (mínimo de E S² en Π_2) existe y es Σ-CM;
    - Lema 3: Σ-CM y T > 1 implican S ≥ 1, para marginales arbitrarias;
    - Lema 4: con S(x) = 1 y S(y) ≥ 3 no hay intercambio con d = 1;
    - la reducción "K3 ⇐ (S ≤ 3 en el soporte de π*)".

    **DEMOSTRADO** (en papel, sin cálculos).
36. **(02/12) Configuraciones de pares (x, y) con S(y) ≥ 4 y S(x) ≤ 2 que sobreviven a la Σ-CM** (exp55, parte a). La enumeración en {0..3}^n con n ≤ 5 es exhaustiva, porque un par sin coordenadas muertas usa a lo sumo 4 coordenadas. Hay **9 clases** módulo permutación, listadas como pares (x_i, y_i) por coordenada:
    - S(x)=1: {(1,1),(0,3)}, es decir y = x + 3e_i;
    - S(x)=2, S(y)=4: {(1,1),(1,0),(0,3)}, {(1,1),(1,1),(0,2)}, {(1,3),(1,1)}, {(2,0),(0,2),(0,2)}, {(2,1),(0,3)}, {(2,2),(0,2)};
    - S(x)=2, S(y)=5: {(1,1),(1,1),(0,3)}, {(2,2),(0,3)}.

    Regla general (demostrada): toda coordenada con δ_i = y_i − x_i > 0 tiene δ_i ≥ S(y) − S(x). La regla d = 1 del Lema 4 ya está implicada por la Σ-CM, así que no agrega nada.

    **La Σ-CM sola NO alcanza para K3** (exp55, parte b; MILP con marginales libres decrecientes). Con n = 3 hay una ley Σ-CM con P(S = 4) ≈ 1/3: marginales ≈ uniformes en {0,1,2}, μ = 3 − ε y S ∈ {2,3,4}. Con n = 2 no hay ninguna. Esa ley alcanza m_2 (S ≥ 2 c.s.), pero no es π*: le gana S ≡ 3. Hace falta usar la optimalidad de E S².
37. **(02/12) π* con S ≥ 4: MILP sobre marginales libres** (exp56). Se pregunta si existen pmf decrecientes en {0..3} con T > 1 y μ < 3, y un minimizante lexicográfico π* (E f_2, luego E S²) con P(S ≥ 4) > 0. La optimalidad se codifica con la holgura complementaria de las dos etapas (big-M).
    - Resultado: **infactible para n = 2, 3, 4**, también con cotas duales grandes (B = 500) y ε = 1e-5.
    - Controles positivos: sin μ < 3, o sin monotonía, el MILP encuentra ejemplos, y el LP directo los valida.
    - Debilitando la monotonía (sólo p0 ≥ p1, sólo moda en 0, p0 ≥ p1 ≥ p2, etc.) aparecen ejemplos, siempre con soportes con huecos ({0,2}) o con p3 > p2. **Hace falta la cadena completa.** T > 1 NO hace falta.
38. **(02/12) Propiedad del hueco (GAP) y Lema 6.** Sea π* el minimizante lexicográfico (f_k, luego S²).
    - **GAP(L, k):** π* nunca tiene a la vez puntos con S ≤ k y con S ≥ k+2. El MILP (exp57, sin pedir μ ni T) da infactible para (L,k) = (3,2), (3,3), (3,4), (2,1) y (2,2) con n = 3, y encuentra ejemplos para (3,1), (4,2), (4,1), (5,2) y (5,3). Patrón conjeturado: GAP vale si k ≥ L − 1.
    - **Lema 6 (DEMOSTRADO; `lema_sigma_cm.md`):** con L ≤ 3, pmf decrecientes, si π* tiene un punto con S ≤ 1, entonces S ≤ 3 en todo su soporte.
      - Ingrediente nuevo: los intercambios **neutros** (que permutan las sumas) mantienen la optimalidad, así que los puntos nuevos también tienen que cumplir el catálogo del Lema 5.
      - Así sale {X_m = 0} ⊆ {3e_j}, {X_j = 1} = {e_j+e_m} y {X_j = 2} = {2e_j+e_m}.
      - El conteo da P(X_m = 1) ≥ π(x)+π(y)+2a > a ≥ P(X_m = 0), contradicción.
    - **K3 queda reducida a la Afirmación Z:** con pmf decrecientes en {0..3} y μ ≤ 3, si hay un acoplamiento con S ≥ 2, hay uno con S ∈ {2,3}. La razón: si π* no tiene puntos con S = 1, entonces S ≥ 2 c.s. y π* minimiza E S² entre los acoplamientos con S ≥ 2.
39. **(02/12) Evidencia para Z y GAP.**
    - exp58: Z vale en 1221/1221 casos, incluida la versión general con soporte {0..L}, c ≥ L − 1 y μ ≤ c + 1. Con c < L − 1, Z falla (por ejemplo c = 1 con L = 3).
    - exp59: GAP(3,2) vale en 250/250 instancias al azar con n entre 3 y 6. Se usa que el conjunto de los π* es convexo, así que GAP equivale a que no valgan a la vez max P(S ≤ 2) > 0 y max P(S ≥ 4) > 0.
    - Intento de prueba local del caso S_min = 2 con x = e_m + e_l e y = x + 2e_i: se obtiene {X_m = 0} ⊆ {3e_j, e_l+2e_j, e_l+3e_j}, con su simétrico en l, pero el conteo no cierra por los átomos 3e_m y 3e_l. Esos átomos no se eliminan con ciclos de 3 puntos, porque {2,3,4} no se puede reordenar a {3,3,3}. Queda abierto.
40. **(02/12) Lema 7: caso S_min = 2, sub-casos C2 y C7 (DEMOSTRADO; `lema_sigma_cm.md`).** Con x = e_m + e_l e y = x + 2e_i (C2) o y = x + 3e_i (C7) a la vez en el soporte de π*, se llega a contradicción.
    - Método: el mismo del Lema 6, con intercambios estrictos y neutros en las coordenadas m y l, más el conteo P(X_m=1)+P(X_l=1) > P(X_m=0)+P(X_l=0).
    - Verificación independiente (exp61): cada inclusión usada en los Lemas 6 y 7 se chequeó por MILP con n = 4, marginales libres, sin monotonía y con x, y forzados. La masa máxima que viola cada inclusión es 0 en los 10 casos.
    - Para cerrar la Afirmación Z faltan C1, C3, C4, C5, C6 y C8.
41. **(02/12) ¿Alcanzan pares y conteo para las 6 clases que faltan?** (exp62 y exp63, n = 4).
    - **Método.** Para cada clase (x, y) se calcula por MILP el conjunto Poss(x, y) de puntos que pueden aparecer en algún π* que contenga a x e y (marginales libres, S ≥ 2). Después se resuelve un LP: ¿hay una ley con pmf decrecientes soportada en Poss?
    - **Clases que salen por conteo:** C2, C7, C4 y C8 son infactibles, así que se cierran con monotonía sobre Poss. Ejemplo C8 (x = 2e_m, y = 2e_m+3e_i): P(X_m=2) ≥ π(x)+π(y)+Σ_k π(2e_m+e_k) ≥ π(x)+π(y)+Σ_k a_k > P(X_m=0). Pero para justificar Poss en C8 ya hace falta un ciclo de 3 puntos: {2e_m, 2e_m+3e_i, 2e_k+2e_k'} se reordena a {3e_i, 2e_m+2e_k, 2e_m+2e_k'} y Σ S² baja de 45 a 41.
    - **Clases que no salen:** C1, C3, C5 y C6 son FACTIBLES en la relajación, aun exigiendo Σ-CM entre todo par de puntos usados y prohibiendo las clases ya resueltas (exp63). La contradicción (que el MILP completo confirma) necesita ciclos de 3 o más puntos con varios puntos de suma 3.
    - **Conclusión.** La vía "catálogo de pares + conteo" no cierra Z por sí sola. Cerrarla exige un análisis de ciclos. Para n ≤ 4, GAP(3,2) y K3 quedan verificados por MILP (con punto flotante); para n ≤ 6, por instancias al azar.
    - Además (exp60): con μ ≥ 3 y L ≤ 3, todo minimizante lexicográfico π*_c (con E f_c, c = ⌊μ⌋) está soportado en {c, c+1} (196/196). Para μ ≥ 3, entonces, el mismo esquema (GAP(3,c) más la cota inferior) daría C3 sin construcción por capas.
42. **(02/12) Vía perturbación para el caso S_min = 2** (exp64). **Descartada.**
    - **Idea.** Si una perturbación decreciente f_ε → f hiciera infactible S ≥ 2, entonces π*_ε tendría un punto con S = 1. El Lema 6 daría S ≤ 3, y en el límite (compacidad, más la continuidad de m_2) saldría K3 sin la Afirmación Z.
    - **Resultado.** S ≥ 2 suele ser factible con holgura: sólo en 34 de 898 casos se rompe al mezclar con δ_0, sea en una coordenada o en todas. En los demás, f está en el interior de la región factible, así que ninguna perturbación chica sirve.
43. **(02/12) Qué ciclos matan las soluciones de la relajación por pares** (exp63, búsqueda exhaustiva de reordenamientos de 3 y 4 puntos). En los cuatro casos, Σ S² baja y E f_2 no cambia.
    - **C5 y C6:** alcanza con ciclos de 3 puntos, en los dos casos de suma 2+3+4 a 3+3+3. Ejemplos:
      - C5: {e_m+e_l+e_i, 2e_m, 2e_m+2e_l} → {e_m+2e_l, 2e_m+e_l, 2e_m+e_i};
      - C6: {e_i+2e_j, e_m+3e_l, 2e_m} → {3e_l, 2e_m+e_i, e_m+2e_j}.
    - **C1 y C3:** hacen falta ciclos de 4 puntos, con sumas {2,3,4,4} → {3,3,3,4}. Por ejemplo, en C3: {2e_l+e_j, e_m+2e_j, e_m+e_l, 3e_m+e_l} → {3e_m, e_l+2e_j, e_m+2e_l, e_m+e_l+e_j}.
    - Una prueba a mano de Z tiene que incorporar ciclos de 3 y 4 puntos. Es un análisis finito pero largo; queda pendiente.
44. **(02/12) Motor de prueba mecánica independiente de n** (`exp65_prueba_ciclos.py`).
    - Abstracción por **tipos**: especiales más un multiconjunto de valores en coordenadas genéricas, con 2 ≤ S ≤ 5 por el Lema 5.
    - Reglas: R1 (intercambios de pares), R2 (ciclos de 3 puntos), R3 (punto fijo por intercambios neutros), R4 (cierre de los presentes y ciclos de 3 o 4 puntos).
    - Hojas: certificado de Farkas con multiplicadores de monotonía. En las genéricas sólo se usan v = 1, 2; así la columna depende sólo del tipo y el certificado vale para todo n. Se verifica en racionales exactos.
    - Si no hay certificado, se ramifica sobre un tipo: excluido o presente.
    - Resultado: **las 8 clases cierran** (50 nodos, 29 hojas, todas con certificado exacto). Registro en `exp65_registro.txt`.
45. **(02/12) Controles del motor** (exp66).
    - Solidez de R1–R3 en π* reales al azar con n ≤ 5: ningún punto del soporte queda excluido (ver los números en el intento 46).
    - Control negativo: con monotonía débil (sólo p0 ≥ p1), C6 y C4 quedan ABIERTAS, como corresponde, porque ahí GAP es falsa.
    - **Con esto, el Lema 8 y el Teorema K3 quedan DEMOSTRADOS** (prueba asistida por computadora; plantilla escrita en `lema_sigma_cm.md`). C3 vale para L ≤ 3 con μ < 3.
46. **(02/12) Aceleración del motor sin cambiar su lógica** (exp65).
    - `hay_mejora` se calcula por programación dinámica sobre los vectores de sumas parciales, en vez de enumerar reordenamientos. Coincide con la fuerza bruta en 3000/3000 casos al azar.
    - R1 usa la misma DP para pares.
    - R3 precalcula los productos neutros de cada tipo.
    - Resultado: K3 pasa de minutos a segundos, y la nueva corrida reproduce exactamente los mismos nodos y hojas (C1: 15/8, C3: 15/8, C6: 11/6, ...).
47. **(02/12) Vía μ ≥ 3 con el motor, nivel c fijo** (`exp67_mu_mayor_3.py`).
    - **Esquema.** Sea π*_c el lexicográfico (f_c, S²).
      - (G) GAP(3,c): no hay a la vez S ≤ c y S ≥ c+2.
      - (B) Si todo S ≤ c+1, no hay S ≤ c−1 junto con S = c+1.
      - Con μ ∈ [c, c+1), (G) y (B) dan soporte en {c, c+1}, es decir, la suma mínima de dos puntos.
      - Raíces: catálogo de pares calculado por computadora. Para c = 2 reproduce exactamente las 9 clases del Lema 5. Para c = 3 da 19 clases en (G) y 7 en (B).
      - Opción "extremos": x de suma mínima e y de suma máxima, así que todo el soporte cae en [S(x), S(y)]. Es una partición válida en casos.
    - **c = 2, G, sin suponer S ≥ 2:** las 9 clases CIERRAN. Es una segunda prueba mecánica de GAP(3,2) que cubre también el Lema 6.
    - **c = 3, B: las 7 clases CIERRAN**, en dos variantes:
      - con μ ≥ 3 y rango [S(y)−3, c+1];
      - con extremos y sin usar μ.

      (Con extremos y μ a la vez, una rama quedó abierta a profundidad 10 por la heurística de ramificación; no afecta, porque las otras dos variantes cierran.)
    - **c = 3, G: 16 de 19 clases CIERRAN** con extremos. Las tres con x = 3e_m e y ∈ {2e_m+3e_i, 3e_m+2e_i, 3e_m+3e_i} no cierran en tiempo razonable: la búsqueda agrega una y otra vez puntos e_m + 3e_j con j genérica nueva. Parece que los multiplicadores simétricos en las genéricas, sin v = 0, no alcanzan ahí.
    - **Obstáculo para c general:** con c grande, x tiene ~c/3 coordenadas no nulas. La abstracción por tipos necesita entonces clases de coordenadas "comunes" (donde x_j = y_j > 0), y los puntos pueden desviarse de y en muchas de ellas (por ejemplo, P = {2}^k, Q = {−2}^{k−1} cumple Σ-CM con D' = 2). Con la abstracción actual no hay uniformidad en c.
48. **(02/12) Controles finales y estado de μ ≥ 3.**
    - **exp66, control del motor, versión con coordenadas genéricas:** en π* reales al azar con n ≤ 5 se tomaron como presentes dos puntos del soporte, con sus coordenadas como especiales y el resto como genéricas. Se probaron 2720 pares y **ningún punto del soporte quedó excluido**. Control negativo: con monotonía débil, C6 y C4 quedan ABIERTAS, como debe ser.
    - **c = 3, (G), las tres clases con x = 3e_m**, con extremos, μ ∈ [3,4) y profundidad 7: siguen abiertas. Ejemplo: x = 3e_m, y = 2e_m + 3e_i, abierta tras 49 nodos. La hoja abierta acumula puntos 3e_j, e_m+3e_j y 2e_m+3e_j en coordenadas genéricas nuevas, una cadena que no termina.
    - **GAP(3,3), evidencia numérica:**
      - 100/100 instancias al azar con n de 4 a 7 y μ ∈ [3,4) (exp68);
      - MILP con n = 3: infactible (intento 38);
      - MILP con n = 4: se cortó en el límite de 900 s sin encontrar solución, así que no concluye.
    - **c = 4, (G): 30/32 clases cierran** a profundidad 10; las dos abiertas también tienen x con una coordenada igual a 3. La parte (B) con c = 4 no terminó dentro de esta sesión.
    - **Conclusión para μ ≥ 3:** el esquema es correcto y cierra la mayoría de las clases, pero las clases donde x tiene una coordenada igual a 3 piden otra herramienta. Además falta uniformidad en c. **Queda abierto.**
49. **(02/12) Correcciones de la revisión de K3** (`revision_K3.md`, commit 4186ef4).
    - Laguna real en R3: las exclusiones de rama se aplicaban a otro óptimo π′. Reparación: fijar π̄ en el interior relativo de la cara lexicográficamente óptima (su soporte contiene al de todo óptimo) y trasladar el resultado a todo π* por inclusión de soportes. Escrito en el Lema 8 y en la prueba de K3.
    - ε < min(π(a), π(b)) en los intercambios neutros; caso s = 0 en el Lema 6 (no usa T > 1); desigualdad 2(S(z) − 3) ≤ 0; fuera "por simetría".
    - `exp65_registro.txt` regenerado con el motor actual: mismos 50 nodos y 29 hojas, λ con 3K+4 entradas.
    - La misma semántica (π̄) quedó anotada en exp67.
50. **(02/12–03/12) μ ∈ [3,4): Teorema C3 para c = 3, DEMOSTRADO (asistido por computadora)** (`teorema_c3.md`).
    - **Diagnóstico (exp69, exp70).** MILP con n = 4 y 5: las tres clases duras (x = 3e_m) no tienen ningún lexicográfico real. La solución primal del motor, realizada como acoplamiento verdadero (exp70), no es óptima: le falta un ciclo de mejora entre dos o tres tipos **no presentes** (por ejemplo 3e_j, 2e_m+e_j+e_k y 3e_m+2e_i), que R1–R3 no ven porque miran un solo tipo por vez.
    - **R5 (exp71).** Conjuntos de 2 o 3 tipos incompatibles: para toda ubicación relativa de sus valores genéricos, junto con a lo sumo 5 − |I| presentes, hay un reordenamiento que mejora. Ramificación "excluir algún tipo de I" con hojas de Farkas exactas y memo por conjunto de excluidos.
    - **Resultados.** y = 3e_m+3e_i: cierra en la raíz. y = 2e_m+3e_i: 9 hojas (incompatibles de ≤ 4 puntos). y = 3e_m+2e_i: hace falta ≤ 5 puntos (con ≤ 4 queda una hoja cuya realización tiene un ciclo de mejora de 5 puntos); cierra con 2636 hojas, todas Farkas exacto.
    - Con las 16 clases restantes de (G) (exp67, extremos, sin μ) y las 7 de (B): **para pmf no crecientes en {0..3} con μ ∈ [3,4), el soporte de π̄ está en {3,4} y existe el mínimo convexo.** Pendiente: revisión independiente de R5.
    - Detalle: con extremos + μ, la clase x = 3e_m, y = 3e_i+2e_k quedó abierta a profundidad 10 en el motor de exp65 (heurística de ramificación), pero cierra sin μ (31 nodos); se usa esa variante.
51. **(03/12) Correcciones de la revisión de c = 3** (`revision_c3.md`, d70ffd8; el teorema se mantiene: 2646 hojas y 3602 nodos internos re-verificados).
    - `teorema_c3.md`: Lema C (Lema 1 para ciclos de k puntos distintos, ε ≤ min π); R5 con el orden de cuantificadores del código (∃ presentes ∀ ubicaciones); corregida la frase falsa "R5 no depende de π̄" (T usa R3 y las ramas son hipótesis sobre π̄); (G) y (B) se prueban para π̄ y pasan a todo óptimo; cota S(z) − S(x) ≤ 3 escrita.
    - Reproducibilidad: `exp71_claseB.py` con default prof = 30 y el comando documentado (hace falta prof ≥ 19). `exp71` registra ahora cada nodo interno (E, I); registros regenerados: `exp71_claseB_5.txt` = 2636 hojas + 3602 nodos internos (coincide con la revisión).
    - λ de G16 y (B) guardados en `exp72_c3_lambdas.txt` (opción `registro=` de exp67): 85 hojas, todas Farkas exacto.
    - Apunte: c = 3 marcado como revisado; nueva subsección con el lema de pegado.
52. **(03/12) Reducción de todos los niveles a c = 4..7** (`reduccion_niveles.md`, en papel).
    - Lema de pegado: dos leyes de dos puntos consecutivos acopladas contramonótonamente dan una ley de dos puntos consecutivos; con condicionales se pegan dos familias.
    - Como E X_i ≤ 3/2, si μ ≥ 15/2 hay una partición en dos grupos con μ_J ≥ 3. Por inducción en n: N_3, …, N_7 ⇒ N_c para todo c ≥ 3.
    - Por qué no menos: con μ < 3 la mínima no es de dos puntos (LP: 99 de 547 familias con T > 1 no admiten S ∈ {⌊μ⌋, ⌈μ⌉}), así que las partes deben tener μ ≥ 3; y hay familias con μ ∈ [6, 7.5) sin partición (μ_i = (1.4 ×4, 0.7); 1.45 ×5).
    - Descartado: partir por T (partes con T_J > 1, μ_J < 5) andaría con c ≤ 4 (búsqueda exhaustiva: 0 familias sin partición en 4000), pero las partes con μ_J < 3 no son de dos puntos.
    - Control: N_c numérico, 198/198 familias al azar con n = 4..7 y μ ≥ 3 admiten S ∈ {⌊μ⌋, ⌈μ⌉}.
53. **(03/12) Nivel c = 4 y R5 "perezosa"; un nivel completo con un solo método** (en curso).
    - **c = 4 con el motor de exp65** (extremos, sin μ; `exp73_c4_{G,B}.txt`, λ en `exp73_c4_lambdas.txt`): G 0–19 y B 0–12 cierran, 123 nodos y 78 hojas, todas Farkas exacto.
    - **c = 4 con R5 (exp71 vía `exp75_c4_R5.py`)**: B13 (7 hojas), B14 (1916 hojas), G31 (2529 hojas), todas Farkas exacto. Precalcular todos los tríos incompatibles es lento con |T| ~ 100.
    - **R5 perezosa** (`exp76_r5_perezoso.py`; exp71 no se toca): misma regla y misma ramificación, pero los incompatibles se buscan sólo entre los tipos del soporte primal de cada nodo, con caché. Registra hojas y nodos internos. Con μ ∈ [c, c+1] en los certificados, muchas clases cierran en la raíz.
    - **Control: c = 3 entero con exp76/exp77** (`exp77_nivel.py 3`): las 26 clases cierran en ~4 min (segunda verificación de c = 3, con un solo método).
    - **c = 4 con exp76**: G21–G28 cierran (G23: 2973 hojas; G28: 3643; el resto en la raíz). G20 (x = 3e_1+e_2, y = 3e_3+3e_4, |T| = 112, 6 presentes) llega a profundidad 40 sin cerrar: la búsqueda en profundidad excluye tipos de a uno; se re-corre con profundidad 150. G29, G30 en curso.
    - **c = 5 con exp77** (75 clases): 74 cierran; B17 es la misma forma que G20 de c = 4 (profundidad 40 insuficiente), se re-corre con 150.
    - **c = 6** (116 clases) lanzado.
    - **Actualización.** c = 4: G29 cierra con 162 597 hojas (registro comprimido `exp76_c4_G29.txt.gz`, 374 MB sin comprimir; sha256 en `exp76_c4_G29_resumen.txt`) y G30 en la raíz. **Estado de c = 4: 46 de 47 clases cerradas; falta G20** (x = 3e_1+e_2, y = 3e_3+3e_4).
54. **(03/12) R5 + R3 con exclusiones** (`exp78_r5_r3.py`): en cada nodo se propaga R3 a las exclusiones de rama, es decir, se quita un tipo si un intercambio neutro con un presente produce un tipo excluido. Es válido por la elección de π̄, igual que en el motor de exp65. En c = 3 baja las hojas de 2389 a 542 (G17) y de 403 a 334 (G13). Corriendo con profundidad 150: c = 4 G20, c = 5 B17 (la misma forma) y c = 6 entero (`MOTOR_R5=exp78_r5_r3 exp77_nivel.py 6`). En c = 6 cerraron 67 de 116 clases; la más lenta es G11 (x = (2,2,2,0,0,0,0), y = (0,0,0,2,2,2,2), 7 especiales).
55. **(03/12) hay_mejora acelerada; c = 4 y c = 5 completos** (`exp80_rapido.py`, `exp80_motor.py`).
    - Diagnóstico (cProfile): con exp78 en G20 (c = 4) cada nodo tardaba 20–60 s, casi todo en `hay_mejora` (programación dinámica sobre vectores de sumas parciales de hasta 8 puntos). Las corridas de exp78 con profundidad 150 se cortaron; un híbrido motor-de-exp65 + R5 tampoco avanzó y se descartó.
    - Aceleración **equivalente**, sin tocar los archivos revisados (se reemplaza `M.hay_mejora` en ejecución): (i) memo por (sumas S, multiconjunto de columnas no constantes); (ii) estados de la programación dinámica **ordenados**. Es exacto porque el conjunto de vectores alcanzables es cerrado por permutar los puntos (misma permutación en todas las columnas) y el criterio (Σf_c, ΣS²) es simétrico. Control: 0 discrepancias con la versión original en 3000 casos al azar (k ≤ 4 puntos, ≤ 5 coordenadas). Unas 100 veces más rápido en G20.
    - **c = 4, G20** (x = 3e_1+e_2, y = 3e_3+3e_4, |T| = 112): CERRADA con 23 161 hojas, todas Farkas exacto, y 23 714 nodos internos. **c = 4: 47 de 47 clases.**
    - **c = 5, B17** (la misma forma): CERRADA con 20 179 hojas, todas Farkas exacto, y 20 492 nodos internos. **c = 5: 75 de 75 clases.**
    - Registros con nodos internos, comprimidos: `exp80_c4_G20.txt.gz` y `exp80_c5_B17.txt.gz`, con sha256 del texto y del .gz en `exp80_*_resumen.txt`.
    - c = 6 y c = 7 con `MOTOR_R5=exp80_motor exp77_nivel.py c 2 150`: cierran 115/116 y 170/172 (registros `exp77_c{6,7}_registro_exp80.txt.gz`, más las B de c = 6 en `exp81_c6_resto_registro.txt.gz`). Las que faltaban se cerraron en el intento 56.
    - Para la revisión: exp80 es una reimplementación de `hay_mejora`. Su solidez depende del argumento de simetría de arriba; conviene re-verificar algunas hojas con la versión original. Control hecho: c = 3, G13 (x = 3e_1, y = 3e_2+2e_3) con exp78 original y con exp80 da registros **idénticos** (334 hojas y 379 nodos internos, mismos certificados), en 120 s contra 9 s.
56. **(03/12) Elección del incompatible por peso primal (`exp83_peso.py`): los niveles c = 3..7 cierran enteros.**
    - Misma regla que exp78 (R5 + R3 con exclusiones, hojas de Farkas exacto), con la `hay_mejora` acelerada de exp80. Entre los conjuntos incompatibles del soporte primal se elige el de **mayor peso primal mínimo**; antes se tomaba el primero en orden lexicográfico. Sólo cambia el orden de ramificación. Ejemplos: c = 3 G13 baja de 334 a 112 hojas; c = 6 B37, de 8986 a 90.
    - Las tres clases que faltaban cierran en segundos: c = 6 G73 (x = (3,3,0), y = (3,3,2)) con 270 hojas; c = 7 G107 (x = (3,3,1), y = (3,3,3)) con 182; c = 7 B63 con 310.
    - **Corrida completa con un solo método** (`exp83_niveles.sh` = `MOTOR_R5=exp83_peso exp77_nivel.py c 3 150`). Todas las hojas son Farkas exacto y ninguna queda ABIERTA:

      | c | clases (G + B) | hojas | nodos internos |
      |---|---|---|---|
      | 3 | 26/26 | 601 | 568 |
      | 4 | 47/47 | 34 908 | 36 344 |
      | 5 | 75/75 | 17 701 | 18 466 |
      | 6 | 116/116 | 590 | 508 |
      | 7 | 172/172 | 714 | 575 |

      Registros con nodos internos en `exp77_c<c>_registro_exp83.txt.gz`, sha256 en `exp83_registros_sha256.txt` (commit 79ae3e1).
    - **Re-verificación con la `hay_mejora` original** (`exp84_verifica_nivel.py`): raíz (presentes y T) igual con las dos versiones, todo incompatible elegido confirmado con la original, y todas las hojas Farkas. c = 3: 165 conjuntos, 0 fallas; c = 4: 844, 0 fallas; c = 5: 728, 0 fallas; salida en `exp84_c3a5.txt`. Para c = 6 y 7 la re-verificación se cortó sin resultado, para dejarles la CPU a los revisores; queda a cargo de la revisión independiente.
    - **Catálogo.** `exp77` arma el catálogo con el filtro `par_valido` bajo f_2 (todavía no fijó f_c). Comprobé que con f_c el catálogo es idéntico para c = 3..7. La completitud para todo n está escrita en `teorema_niveles.md`.
    - Consecuencia: con el Teorema R, K3, c = 3 y el caso T ≤ 1, **C3 para L = 3 queda verificada por computadora** (`teorema_L3.md`). **Los niveles 4–7 no tienen revisión independiente todavía**; hasta entonces no se informa como demostrada.
    - Descartado: un híbrido (rama "t presente" del motor de exp65 + R5), probado antes de acelerar `hay_mejora`, que no avanzó.
57. **(03/12) Revisiones de los niveles 4–5 y 6–7: aceptados.**
    - `revision_niveles_4_5.md` (ee1d768) y `revision_niveles_6_7.md` (89af55f) aceptan los cuatro niveles como demostrados, asistidos por computadora. Las dos revisiones reconstruyeron el catálogo por su cuenta y salió idéntico; verificaron todas las hojas y todos los nodos internos con código exacto propio, con 0 fallas, y coinciden los sha256.
    - Observaciones de redacción aplicadas en `teorema_niveles.md` y `teorema_L3.md`: el filtro de pares no depende de f, pero el catálogo depende de c por los rangos de sumas; a qué corrida corresponde cada conteo; las reglas sólo usan la convexidad de f_c; los .gz son la referencia de los registros.
    - El control de `exp80_rapido.py` ahora vacía la caché en cada caso (la clave no incluye c). El motor no cambió. Sigue con 0 discrepancias en 3000 casos.
    - **Teorema L3 (C3 con L = 3): demostrado, asistido por computadora, con todas las piezas revisadas** (`teorema_L3.md`).
58. **(03/12) L = 4 (soporte {0..4}): estimación antes de correr** (sin corridas pesadas).
    - **Arquitectura.** Se repite tal cual, con tres piezas:
      - el caso T ≤ 1, que ya vale para cualquier soporte;
      - un "K4" para μ chico;
      - los niveles N_c y un Teorema R para L = 4.

      El pegado no depende de L. En la partición, ahora E X_i ≤ 2 (la uniforme en {0..4}). Si el comportamiento de dos puntos vale desde μ ≥ m₀, el reparto codicioso deja μ_J < m₀ + 2, así que hace falta μ ≥ 2m₀ + 2 y los niveles a probar son m₀..2m₀+1. Con m₀ = 4 son c = 4..9 (seis niveles, uno más que con L = 3); con m₀ = 5, c = 5..11.
    - **Catálogo** (script descartable; el filtro es la Σ-CM del par, que no depende de f, y S(y) − S(x) ≤ L). Como control reproduce exactamente las clases de L = 3 (19/7, 32/15, 48/27, 75/41 y 108/64). Para L = 4:
      - c = 4: 88 G + 26 B;
      - c = 5: 154 + 60;
      - c = 6: 269 + 110;
      - c = 7: 426 + 204;
      - c = 8, 9: no terminaron en 3 min; extrapolando el factor de ~1,6 por nivel, unas 1000 y 1600.

      En total unas 3500 clases para c = 4..9, contra 436 para L = 3 con c = 3..7, es decir unas 8 veces más.
    - **Motor.** exp65 tiene fijados los valores 0..3: la enumeración de tipos, las filas de monotonía de Farkas (especiales v = 0..2, genéricas v = 1, 2) y R5. Hay que generalizarlo a valores 0..4 (especiales v = 0..3, genéricas v = 1..3), lo mismo exp80 y exp83, y eso necesita otra revisión. Por clase, |T| crece del orden de (5/4)^K por especial y bastante más por los multiconjuntos genéricos; el LP de Farkas y las ubicaciones de R5 crecen en proporción.
    - **Costo estimado.** L = 3 (c = 3..7) llevó unos 37 min de CPU sumados con exp83. Para L = 4 serían 8 veces más clases, nodos de 3 a 10 veces más caros y árboles desconocidos: del orden de **10 a 100 horas de CPU**, más el código y su revisión.
    - **Antes de eso, dos chequeos baratos por LP** (minutos):
      1. ¿vale N_c (soporte en {⌊μ⌋, ⌊μ⌋+1}) para L = 4 con μ ≥ 4 en familias al azar con n = 3..6? Eso fija m₀ y la cantidad de niveles;
      2. para T > 1 y μ < m₀, ¿qué forma tiene la mínima? Eso dice qué enunciado tendría "K4" (con L = 3 fue soporte en {1,2,3}).

      Sólo si los dos dan bien vale la pena generalizar el motor y probar primero un nivel (c = 4).
59. **(03/12) L = 4: chequeos baratos por LP y búsqueda adversaria** (`exp85_L4_lp.py`, `exp86_L4_adversario.py`, `exp87_L4_vertices.py`; un proceso, minutos).
    - **(1) Ley de dos puntos.** Se busca un acoplamiento con S ∈ {⌊μ⌋, ⌊μ⌋+1}, midiendo con un LP la masa máxima que puede caer en esos dos valores. Marginales exactas, con denominador 60 o mezclas de uniformes.
      - Al azar, n = 3..6: con μ ≥ 4, **375/375 OK** (`exp85_dos_a.txt`, `exp85_dos_b.txt`). Con μ ∈ [3,4) falla a veces.
      - **Vértices del cono** (las uniformes U_k en {0..k}, todas las familias con n = 2..5) y **mezclas de dos vértices** con pesos j/4, para n ≤ 3 (5425 familias; `exp87_*`): con μ ≥ 4, **0 fallas en 737 familias**. Con μ ∈ [3,4) hay 446 fallas y con μ ∈ [2,3), 1508.
      - Fallas exactas con μ = 3, verificables a mano:
        - **U(2) + U(4)** (uniformes en {0,1,2} y {0,..,4}): con probabilidad 1/5 vale X₂ = 0, y entonces S ≤ 2. La masa máxima en {3,4} es 4/5.
        - **U(1) + U(1) + U(4)**: con X₃ = 0 vale S ≤ 2. La masa máxima en {3,4} es 4/5.
      - El ascenso adversario sobre la masa en {c, c+1} no sirve: el objetivo vale 1 en casi todo el espacio y no tiene pendiente. Por eso se usaron los vértices y las mezclas ralas.
      - **Control con L = 5** (n = 3, 4, al azar): hay fallas con μ ∈ [4,5) (por ejemplo μ = 4, masa 0,9875; `exp85_dos_L5.txt`) y ninguna con μ ≥ 5 (128 casos).
      - **Patrón (conjetura D_L):** para pmf no crecientes en {0..L}, μ ≥ L implica un acoplamiento con S ∈ {⌊μ⌋, ⌊μ⌋+1}; para L = 3 es lo probado (N_3 vale y debajo de 3 falla). Para L = 4 eso da m₀ = 4.
    - **(2) Forma de la mínima con T > 1 y μ < 4** (`exp85_forma*`; gap de existencia y soporte de S*). **Siempre existe** (gap 0) y:
      - μ < 2: soporte ⊆ {1,2,3,4};
      - μ ∈ [2,3): ⊆ {1,2,3,4} (a veces {2,3,4} o {2,3});
      - μ ∈ [3,4): ⊆ {2,3,4}.

      **Candidato K4:** pmf no crecientes en {0..4}, T > 1 y μ < 4 ⇒ existe la mínima, con S* ∈ {1,..,4}. La versión refinada, todavía sin chequeo sistemático, es S* ∈ {max(1, ⌊μ⌋−1), ..., 4}. Es el análogo exacto de K3 ({1,2,3} con μ < 3).
    - **(3) Contraejemplos a C3 con L = 4** (existencia de la mínima, T > 1): **ninguno**. El gap es 0 en las 4969 mezclas de vértices con T > 1, en todas las familias de vértices puros con n ≤ 5, y en las 370 familias al azar adelgazadas hacia 0 (μ chico). La "forma explícita" de C3 (colas excluyentes más cuerpo {t*−1, t*}) ya se sabía falsa en ~7 % de los casos con n = 3 (sección de conjeturas del apunte); lo que se sostiene es la existencia. Para L = 4 la forma que aparece es la de arriba: dos puntos si μ ≥ 4, y soporte en {1..4} si μ < 4.
    - **Costo refinado** para una prueba con la misma arquitectura:
      - con m₀ = 4, la reducción (E X_i ≤ 2, codicioso) pide los niveles c = 4..9, porque una familia con μ ≥ 10 se parte en dos con μ_J ≥ 4;
      - catálogos: 114, 214, 379 y 630 clases para c = 4..7, y unas 1000 y 1600 para c = 8, 9, más K4 (pares con S(x) ≤ 3 y S(y) ≥ 5, del orden de los niveles chicos). Son unas 4000 clases;
      - con L = 3, exp83 promedió unos 5 s por clase;
      - con nodos de 3 a 10 veces más caros y árboles de 2 a 5 veces más grandes, el total da **30 a 300 horas de CPU**, más generalizar el motor (valores 0..4: tipos, filas de Farkas, R5, exp80, exp83) y una revisión nueva.
      - Calibración recomendada antes de comprometerse: generalizar el motor y correr sólo L = 4, c = 4 (114 clases).
    - **Alternativa más valiosa:** probar a mano la conjetura D_L (μ ≥ L ⇒ dos puntos) para todo L. Junto con el pegado, eso daría todos los niveles de una vez y para todo L. Los datos con L = 3, 4, 5 la apoyan; no tengo prueba.
60. **(03/12) D_L por vértices y pares: probado para L = 2..5, verificado para L = 6, 7** (`DL.md`, `exp88_DL_vertices.py`).
    - Reducción en papel:
      - D(c) es convexo;
      - los vértices de P_c son tuplas de uniformes, (A1), o tuplas con una componente en una arista, (A2);
      - los pares U_v, U_v se quitan por inducción Q(n).
    - Familias irreducibles con acoplamiento exacto en Q: L = 2: 8+3; L = 3: 24+36; L = 4: 64+207; L = 5: 148+894; L = 6: 317+3153; L = 7: 639+9696. **0 fallas.** Control con umbral L−1 = 3 para L = 4: 31 fallas.
    - **Revisión** (`revision_DL.md`, 2af197a; chequeo independiente asistido por IA): **aceptado para L = 2..5**. Vértices por enumeración exacta (390); listas de irreducibles idénticas; 1384 acoplamientos re-verificados. L = 6, 7 sin revisión independiente.
    - Consecuencias:
      - segunda prueba, independiente, de la parte μ ≥ 3 del Teorema L3;
      - con L = 4, 5 y μ ≥ L, la suma mínima existe y es de dos puntos;
      - para C3 con L = 4, 5 faltan K4 y K5.
61. **(03/12) D_L a mano para todo L: avances parciales** (`hacia_DL_y_KL.md` §1).
    - **Probado:** lema de fusión de Pólya, U_a ⊕ U_b → U_{a+b} (beta-binomial con P ∼ U[0,1]); construcción por partición en grupos de igual suma (éxitos y fracasos de los mismos ensayos); reducción de todo (A1) al **lema del triángulo**, fusionando los dos menores (se conserva la desigualdad del polígono) y agregando U_1 cuando la suma es impar.
    - **Abierto:** el triángulo con C < A+B (LP sin fallas para C ≤ 9) y el caso (A2), que es la versión discreta del Teorema 3.2 de Wang–Wang. Lo leí: su prueba continua del triángulo usa 6 piezas explícitas, y la de densidades decrecientes, una reducción por funciones escalón.
    - Lo que falló: partir en (x,y), (x,z), (y,z) da un ciclo impar de restricciones; el paso (A−1,B−1,C) → (A,B,C) con β y 1−β falla en 451/672 vértices; el redondeo de un latente continuo pide pesos que dependen de k.
62. **(03/12) K_L: formulación convexa y fórmula de particiones Φ** (`hacia_DL_y_KL.md` §2, `exp89_cotas_phi.py`).
    - La existencia de la mínima no es una condición convexa: φ_k es convexa y la mezcla de óptimos da ≥.
    - Con una cota inferior ψ_k afín por celdas, "∃π con S ∈ {1..L} y E(S−k)_+ ≤ ψ_k" es convexo en cada celda, y alcanzan los vértices. Es lo que hace D_L.
    - **Conjetura Φ:** para pmf no crecientes, φ_k = max sobre particiones de Σ g_k(B), con: singletons E(X_i−k)_+; pares, el valor contramonótono; bloques ≥ 3, μ_B − k. La cota es válida siempre, por superaditividad.
    - Evidencia: igualdad en todos los k en 200 familias por L = 3..6 (T > 1, μ < L, n = 2..5, consola), 300/300 con L = 5 y 500/500 con L = 4 sin filtro (n = 3..5).
    - **Control:** con pmf no monótonas falla (2/400).
63. **(03/12) Conjetura Φ REFUTADA, y también sus extensiones Φ′ (reflexión) y Φ″ (umbrales)** (`hacia_DL_y_KL.md` §2.2–2.4, `exp90_*`).
    - Contraejemplos con φ_k exacto en Q (acoplamiento racional y dual racional verificado en toda la grilla; `exp90_exacto.txt`):
      - Φ: U1,U1,U6, k = 3, con φ = 8/7 > 1;
      - Φ′: U2,U2,U6, k = 5, con φ = 4/21 > 1/7;
      - Φ″: L = 4, k = 2, brecha 0,067 en la región de K4; y L = 6, k = 3, brecha 0,085.
    - Los barridos al azar y de vértices no fallaban. El ascenso adversario falla con L = 3, 4, 6 (236, 72 y 73 candidatas). El dual de L = 4 es de tipo Bonferroni: 1[x=0] + 1[y=0] − 1.
    - **Conclusión:** no hay fórmula cerrada de particiones para φ_k, y la ruta "celdas + vértices" para K4 queda descartada.
    - Literatura: K_L es el análogo en el retículo de Jakobsons–Han–Wang (SAJ 2016, Teorema 3.1): cola "uno grande, los demás bajo umbrales" más un cuerpo con mezcla conjunta (condición D), probado por cuantiles y no por una fórmula de E(S−k)_+.
    - Ruta recomendada: JHW discreta. Próximo chequeo barato: ver si las mínimas por LP de L = 4 tienen la estructura cola + cuerpo.
64. **(03/12) Integración del lema del triángulo en D_L** (`DL.md` estado y "Consecuencias", `teorema_L3.md`, `README.md`).
    - (T) para uniformes discretas tiene prueba propia completa (`triangulo_prueba.md`, del otro probador), aceptada en revisión independiente (`revision_triangulo_prueba.md`, de35131; chequeo independiente asistido por IA). El enunciado se acredita a Perchet–Rigollet–Le Gouic (OR 72(5) 2024, Prop. 15); su prueba de arXiv tiene un error de pesos reparable.
    - **Consecuencia:** (A1) de D_L vale para todo L sin cómputo (reducción en `triangulo_uniformes.md` §3).
    - **Estado preciso:** D_L para todo L ⟸ (A2-3) y (A2-4\*), las dos familias base de `triangulo_uniformes.md` §4 (Lema R [D]); verificadas con acoplamientos exactos, sin prueba a mano. No toqué los archivos del otro probador.
65. **(03/12) Ruta JHW discreta: cota de cuantiles en el retículo y forma cola + cuerpo de las mínimas** (`JHW_discreto.md` §1–§4; `exp91`, `exp92`, `exp93`).
    - **Forma en valores** (exp91, umbrales enteros b_i ≤ a_i): falla en 8 de 500 familias (L = 3, n = 3: 3/190 con cola; L = 4, n = 3: 5/160). Las mínimas parten átomos entre la cola y el cuerpo.
    - **Cota de cuantiles [D]** (Prop. 1): φ_k ≥ ψ_k = sup Σ_i [Top_i(p_i) + Bot_i(c − p_i)] − kc, con Σ p_i = c. Es la prueba de JHW (unión de eventos superiores) con umbrales en el nivel uniforme. Vale para marginales cualesquiera. ψ_k se calcula exacta en Q por vértices.
    - **Igualdad [D]** (Prop. 2): un acoplamiento alcanza ψ_k si y sólo si el evento superior de nivel k es una unión disjunta de "uno grande (cuantil superior p_i), los demás chicos (cuantil inferior c − p_j)". Es la cola de JHW: (E1) Σp_i = c y (E2) ancho c − p_j.
    - **Conjetura Ψ [C, N]:** ψ_k = φ_k para pmf no crecientes. Sin brechas en 300 (L = 4, n = 3), 200 (L = 3, n = 4) y 150 (L = 6, n = 3), ni en los contraejemplos exactos a Φ, Φ′ y Φ″. **Control:** con pmf cualesquiera falla en 78/300 (brecha hasta 0,371).
    - **Forma en cuantiles [N]** (exp93, t tomado de los maximizadores exactos de ψ_{c+1}): todas las familias con cola la tienen, 245/245, incluidas las 8 fallas de exp91 (ahí la cola toca S = c+1, versión "débil").
66. **(03/12) Cuerpo de la ruta JHW, convexidad por celdas y K3** (`JHW_discreto.md` §5–§7; `exp94`).
    - **Cuerpos** (exp94_cuerpos_jhw, L = 4, n = 3, 84 familias): anchos iguales en 81/84, como JHW. Primer átomo cortado en 9/84. **Ninguno cumple la condición de media de D_L / Wang–Wang (0/84).** El cuerpo no es (A2) ni D_L: vive por debajo del umbral.
    - **Hipótesis autónomas para el cuerpo** (exp94_cuerpo): (M) + soporte (S) falla en 48/400 y 64/400. (M) + Wang–Wang (W) da 0/600 con piezas monótonas (es D_L corrido) y 27/300 y 17/300 fallas con el primer átomo libre. Queda planteado (B_t), condicional exacto: no coincide con (A2-3) ni con (A2-4\*).
    - **Convexidad por celdas [D]:** con tipo combinatorio σ_k fijo, ψ_k es afín en las marginales. "∃π con E_π(S−k)_+ ≤ A_{σ_k,k}" es convexo, y alcanzan los vértices de cada celda; eso prueba a la vez la existencia de la mínima y ψ = φ en la celda. Es la cota afín por celdas que faltaba en el intento 62. No implementado.
    - **K3:** todavía no hay segunda prueba corta. El chequeo por celdas sirve para cada (L, n). Falta una reducción en n como la de quitar pares de D_L.
    - Ascensos adversarios sobre max_k(φ_k − ψ_k), del mismo tipo que rompió Φ″: L = 3, 15 ascensos (844 evaluaciones); L = 4, 8 ascensos (483). Ninguna brecha (máx. 1,6e-15).
67. **(03/12) Ψ con n = 2: DEMOSTRADA** (`JHW_discreto.md` §3.1, Teorema 3; `exp95_psi_n2.py`). **Incluye el traspaso de lo pendiente.**
    - **Prueba [D].**
      - Para p no creciente, F^{-1} = ⌊H⌋, con H la poligonal convexa por (F(v−1), v); la pendiente es 1/p(v), no decreciente.
      - Entonces g(u) = F_1^{-1}(u) + F_2^{-1}(1−u) cumple g(u_2) ≤ max(g(u_1), g(u_3)) + 1 para u_1 < u_2 < u_3.
      - Así {g > k}, con los empates g = k a elección, es (0, p_2) ∪ (1−p_1, 1). Eso es la cola JHW, y por la Prop. 2 el contramonótono alcanza ψ_k ≤ φ_k. No hace falta citar a Tchen.
    - **Chequeo exacto en Q**, todas las pmf Σ(w_k/Q)U_k y todos los pares: 0 brechas (L = 3 con Q = 4, 6, 8; L = 4 con Q = 4; unos 20 000 pares). Con los empates como comodines, 0 patrones estrictos (<k, >k, <k).
      - La primera versión del test no trataba los empates como comodines y daba miles de "no en U" falsos.
    - **TRASPASO (lo que pidió el coordinador y queda sin hacer):**
      - (1) **Chequeo por celdas, L = 3, n = 2, 3: NO implementado.** Plan:
        - enumerar los tipos σ (qué quiebre de Top/Bot usa cada coordenada; el valor de corte de cada Top_i/Bot_i) como en `exp93.vertices`, pero guardando los índices simbólicos;
        - para cada k, la celda R_σ son las desigualdades lineales en los pesos sobre U_0..U_3;
        - enumerar los vértices de ∩_k R_{σ_k} (pycddlib o un LP por vértice) y resolver en cada vértice el LP "E_π(S−k)_+ ≤ A_{σ_k,k}", con certificado en Fraction como en exp88.
        - Atajo con n = 2: el Teorema 3 ya da ψ = φ y la existencia de la mínima (es el contramonótono), así que para n = 2 el chequeo es redundante. Lo útil es n = 3.
      - (2) **Ψ con n = 3: abierta.** Idea: construir a mano la cola JHW con el grande i contramonótono a la suma de los chicos, y probar que la suma de dos chicos de cuantil inferior admite un "H convexo". El ascenso exacto cerca de los peores casos no se hizo: con pmf no crecientes nunca hubo brecha, así que no hay "peores casos" por donde empezar. Lo razonable es un ascenso sobre la holgura de la Prop. 2.
      - (3) **(B_t) autónomo: no logrado.** Lo que se sabe:
        - las piezas de cuerpo tienen anchos iguales en 81/84 y están por debajo del umbral de media de D_L en 84/84;
        - con el primer átomo libre, (M) + (W) falla (exp94_cuerpo).
        - Hipótesis candidata a probar por LP (sin probar): piezas q_i en {α_i..α_i+ℓ} de igual ancho ℓ, cada una truncación por cuantiles de una pmf no creciente, y además "ψ de las piezas = su φ en el nivel s+1" (la cola de las piezas es vacía). Formularla sin la cola es el problema abierto.
