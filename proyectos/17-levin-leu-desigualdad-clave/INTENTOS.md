# Proyecto 17: intentos

## Intento 1 (2026-12-03): enunciado, reformulación, casos b = 1 y k = c − b
- **Fuente.** arXiv:2009.02578 no tiene fuente TeX (el e-print es el PDF), así que la ec. (2.1) se transcribió del PDF renderizado (p. 3).
- **Convención.** La lectura literal (a_i va a w_{π(i)}, coclase a izquierda) da F < 0 en 122/300 casos; la lectura en la que K recibe los ceros da F > 0. Esto confirma lo que había visto el radar (`ll28.py`).
- **Reformulación por permanentes (Lema 1):** F·b!(m−b)! = Σ_{T⊇B} P_T/e_b(T) − Σ_T P_T/e_b(C).
- **Casos probados.**
  - Teorema A (m = b), por un argumento de máximo.
  - Teorema B (b = 1): se descubrió buscando un transporte explícito, y luego se reescribió como comparación término a término φ(V ∪ 1) ≥ Π(V).
- **Tropiezo numérico.** exp03–exp05 testearon la dominancia con el PL primal (HiGHS), que declaró "infactible" entre 1 y 9 de cada 40 casos. Con el dual (exp06) la violación es 0 a precisión de máquina: eran problemas de tolerancia con masas de 10⁻¹². **Las columnas "infactible" de exp03_salida, exp04_salida y exp05_salida (2) no valen; usar exp06.**
- **Lo que no funcionó:** monotonía punto a punto g(S) ≤ g(B), y el núcleo "completar con B∖(S∪V) y resortear" (ver PRUEBA §4).
- **Siguiente:** buscar un transporte explícito para b = 2 (por ejemplo, leer la estructura del flujo óptimo del PL en casos chicos) o una inducción en b que use el Teorema B.

## Intento 2 (2026-12-03): b = 2, convención y literatura
- **Literatura.**
  - La API de arXiv tiene un solo preprint de Levin–Leu sobre esto, 2009.02578. Los demás de B. Levin (2311.17884, 2311.02763, 2407.08062, 2409.13087, 2512.06587, 2607.07837) son de otros temas.
  - Resumen del paper "equal odds" (Seq. Anal. 2022, OpenAlex): "rigorous proof of the key inequality for each adaptive procedure in the special case of equal odds parameters… complete proof [for arbitrary odds] for a simple yet non-trivial prototype example. Two errata in the abovementioned publication are also corrected."
  - Ojo: con todas las odds iguales nuestra F es ≡ 0. Entonces su "key inequality" de 2021 (para eventos de red, *lattice events*) es más general que la F de (2.1), o "equal odds" significa otra cosa. No se puede saber qué casos (b, k) quedan abiertos sin el texto.
  - Las "two errata" podrían tocar la convención. **Convención: confirmada después** por la revisión (ver README): el hecho (i) de §4 (p. 11) y (4.1) del propio paper usan nuestra lectura, y sus Lemas 2.1 y 4.2 sólo valen con ella; el desliz es el orden de composición. Menor falla literal: c = 3, b = k = 1, a = (2,1,0), w = (3,3,2), F = −2/11.
- **b = 2, rutas que fallan** (PRUEBA §6):
  - Teorema B y después un paso: falla I ≤ L (`exp09`).
  - Cadena con E_1(T) = u_1(U − u_1) + e_2(T∖1): falla en escalas extremas (`exp08`). En escalas moderadas no fallaba; el caso extremo lo desmintió.
  - Dominancia del intermedio: violaciones del 6 %.
- **Lo que sí salió:**
  - Reformulación del modelo V con muestreo condicional de Bernoulli: ν_R(V) = P_C(S∩V = ∅), ν_L(V) = Σ_{T⊇B∪V} P_T(S∩V = ∅).
  - Para |V| = 1, la dominancia se reduce a (a), que está probado por dependencia negativa, y a (b), un lema de inclusión que es numérico y necesita que B sean los mayores u (`exp10`).
- **Siguiente:** probar el lema (b), quizá por inducción en c − b. Después, extender a |V| ≥ 2 con la versión de conjuntos de la dependencia negativa.

## Intento 3 (2026-12-03): lema de inclusión probado; Teorema C
- **Lema 16 (el lema (b)) probado** con un emparejamiento:
  - para cada (n−1)-conjunto W′ se elige el j ∈ N∖W′ de mayor y, y se usa y(B) + y_j ≤ y(C∖W′);
  - después se reagrupa por W = W′∪z y se empareja de forma inyectiva con N.
  - La inducción en c − b no hizo falta.
- **Lema 17** (agregar elementos baja la inclusión), autocontenido vía Newton.
- **Teorema C:** k = c − b − 1, a_1 = … = a_b = r, todo b y odds arbitrarias. F ≥ 0, y F > 0 si u_b > u_{b+1}.
- **|V| ≥ 2:**
  - V ⊂ N sale por asociación negativa.
  - Patrón de signos por |V∩B|.
  - Conjetura D′: alcanzan los movimientos cruzados N → B (PL dual, c ≤ 7).
  - Sin prueba todavía.

## Intento 4 (2026-12-03): ronda enfocada en D′
- **Hallazgo:** para b = 2, p = 2, si los nodos con |V∩B| = 1 tienen todos el mismo signo, los conjuntos superiores relevantes del orden cruzado son {V ⊂ B∪K}. Eso llevó a la Proposición E, probada para todo b y p por asociación negativa más Vandermonde (`exp12`).
- **No cierra:** los nodos mixtos y la parte en B necesitan una versión para conjuntos del Lema 16. La reducción por V_N fijo falla porque la masa tiene que moverse entre distintos V_N. La parte β no se atacó.
- **Decisión** (según la instrucción del coordinador): se deja escrito el estado exacto (PRUEBA §9) y se pasa al siguiente ítem sin atacar del PLAN.

## Correcciones de la revisión (2026-12-03, `revision.md`, commit 11668ee)
- Convención: confirmada por §4 del propio paper (hecho (i), p. 11; multiplicidades de (4.1)). README e intento 2 actualizados, con la menor falla literal (c = 3, b = k = 1, a = (2,1,0), w = (3,3,2), F = −2/11).
- arXiv:2009.02578 se publicó en Seq. Anal. en 2020 (no 2021).
- Teorema B: Leu–Levin 1999 (leído por la revisión) prueba la cota probabilística para b = 1 con Wald e inducción, sin enunciar F. Queda la cautela por Levin–Leu 2013 y 2022, no leídos.
- Citas a BBL precisadas: Teorema 4.9 (fuertemente Rayleigh ⇒ CNA+) y Def. 2.7 (NA).
- Estrictez del Teorema C con u_b = u_{b+1}: marcada [N] (16 de 16 casos), no demostrada.
