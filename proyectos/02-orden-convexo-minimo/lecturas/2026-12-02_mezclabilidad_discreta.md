# 2026-12-02 — Chequeo de novedad: mezclabilidad conjunta discreta (DJM)

**Enunciado chequeado (DJM).** f_1..f_n pmf no crecientes en {0..L_i}, f_i(L_i)>0, B=ΣL_i, c entero. Existe un acoplamiento con S ∈ {c, c+1} c.s. si y sólo si (i) max L_i ≤ c+1, (ii) Σ E min(X_i,c) ≥ c, (iii) max L_i ≤ B−c, (iv) Σ E min(L_i−X_i, B−c−1) ≥ B−c−1.

**Método.** Búsquedas web (arXiv, páginas de autores, revistas). Se leyó el texto completo (pdftotext) de: Wang & Wang 2011 (JMVA), Wang & Wang 2016 (MOR), Jakobsons-Han-Wang 2016 (SAJ), Koike-Lin-Wang (MOR), Haus 2015, y la HTML de Wang 2015 (Prob. Surveys). El resto, sólo por resumen. No hay acceso a Google Scholar completo ni a MathSciNet: la conclusión de "no encontrado" es de confianza media.

## (1) ¿Está DJM enunciado o probado? — No encontrado (confianza media-alta)

Ninguna fuente encontrada enuncia una caracterización de pmf monótonas heterogéneas con suma en dos enteros consecutivos. Lo más cercano:

- **Wang & Wang (2011), "The complete mixability and convex minimization problems with monotone marginal densities", J. Multivariate Anal.** Sección 2.2–2.3: versión "de masas" de la CM. *Lemma 2.6/2.8*: una pmf **decreciente** en S_dN = {−N..dN} con media 0 es n-CM (n=d+1), con una "boundary condition" C_N(A) ≥ 0 parecida a nuestras (ii)/(iv). Es **homogéneo** (marginales iguales), soporte de forma fija y suma **exactamente constante**. Prueba por inducción en N, restando masas "simplemente mezclables" (enteros con suma n y centro 0). Es el antecedente discreto directo; DJM lo generaliza (heterogéneo y dos valores).
- **Wang & Wang (2016), "Joint mixability", Math. Oper. Res. (doi 10.1287/moor.2015.0755).** Densidades decrecientes, condición de media, caso continuo. La prueba discretiza con densidades escalonadas y usa la clase aproximada M_n(K,C) (|S−K| ≤ C; Lema 5.8 con C=6). O sea, usan "suma casi constante" sólo como herramienta con error grueso, no la caracterización exacta en {c,c+1}.
- **Bernoulli:** (B_{p_1},…,B_{p_n}) es JM sii Σp_i es entero (Chen, Liu, Liu, Wang, "Ordering and inequalities for mixtures on risk aggregation", arXiv:2007.12338). Para matrices 0/1, Haus (Thm 1) lo mismo. **Control de consistencia:** con L_i=1, (i)–(iv) se reducen a c ≤ Σp_i ≤ c+1, que es el caso Bernoulli conocido (suma en {⌊Σp⌋,⌈Σp⌉}). También Bernoulli de alta dimensión (Fontana–Semeraro y otros: arXiv:2205.12744, arXiv:2406.10648) dan sumas mínimas convexas concentradas en dos enteros consecutivos. DJM los contiene como caso L_i=1.
- **Uniformes discretas idénticas:** son los **arreglos de Kotzig** (filas = permutaciones de {1..k}, columnas de suma constante; existen sii j>1 y j(k−1) par, Marr–Wallis; visto en resúmenes). Haus (2015), "Bounding stochastic dependence, complete mixability of matrices, and multidimensional bottleneck assignment problems", Oper. Res. Lett. 43(1), arXiv:1407.6475: matrices de enteros consecutivos (Thm 3), y **decidir CM de uniformes discretas es fuertemente NP-completo** (Thm 2). DJM no contradice esto: la monotonía es lo que lo hace tratable (como en el caso continuo). No encontré "Kotzig casi constante" (columnas con suma en dos valores) para filas de longitudes distintas.
- Wang (2015), "Current open questions in complete mixability", Probability Surveys 12 (arXiv:1411.6190): no menciona pmf monótonas ni sumas en dos valores. Su Open Problem 3 pide usar la descomposición en multinomiales binarios para caracterizar nuevas clases de JM discretas. **DJM sería una respuesta parcial a eso.**
- Mohammed (2026), "Joint exclusivity", arXiv:2604.17490, y Cossette–Marceau–Mutti–Semeraro (2025), arXiv:2504.17679: negativa extrema para Bernoulli o soporte. Nada sobre pmf monótonas (sólo leí los resúmenes).
- Lauzier, Lin, Wang (2023), "Pairwise counter-monotonicity", IME 111, arXiv:2302.11701: no es relevante para el caso discreto monótono.
- Corrección de cita: "Joint mixability and notions of negative dependence" es de **Koike, Lin, Wang** (arXiv:2204.11438; versión del autor rotulada MOR, 2024), no de Bellini et al. No pude verificar un paper Bellini–Karaşan–Müller–Puccetti 2022 sobre mezclabilidad.

## (2) ¿Versión discreta de JHW 2016 (mínimo convexo para pmf decrecientes)? — No encontrado (confianza media)

Jakobsons, Han, Wang (2016), "General convex order on risk aggregation", Scand. Actuar. J. 2016(8):713–740. El texto completo es todo continuo: lo único discreto es una v.a. auxiliar K en una construcción, y no hay resultados sobre redes. El caso Bernoulli/binomial es conocido (ver arriba). No hallé existencia ni forma de la suma mínima convexa para pmf decrecientes heterogéneas en ℤ. Esto coincide con nuestros exp19–21: el mínimo existe pero sin forma cerrada.

## (3) Técnicas transferibles

1. **Inducción por "pelado" de masas simplemente mezclables** (WW 2011, Lema 2.6): restar combinaciones de vectores enteros con suma fija sin romper la monotonía ni la condición de borde. Es el molde más cercano para probar la suficiencia de DJM. Las condiciones (ii)/(iv) cumplen el papel de C_N ≥ 0.
2. **Descomposición en multinomiales binarios** (Wang 2015, Thm 3; Koike–Lin–Wang): un JM en ℤ₊ con centro N es suma de N vectores con un único 1. Se puede adaptar a S ∈ {c,c+1}: c vectores binarios más un "medio" vector.
3. **Matrices y permutaciones** (Haus): el problema con pmf racionales es una matriz con columnas permutables y rango de filas ≤ 1. Hall/flujos: el caso Bernoulli es un flujo trivial, y la complejidad muestra que hace falta estructura (monotonía).
4. **Aproximación M_n(K,C) + compacidad** (WW 2016, Lemas 5.2–5.3): sirve para ir de DJM al teorema continuo vía límites débiles, o al revés.
5. **Arreglos de Kotzig / rectángulos mágicos:** construcciones explícitas para el caso uniforme, útiles como casos base o tests.

## Veredicto

Con lo que se pudo revisar, DJM con marginales heterogéneas y suma en {c,c+1} **parece nuevo**. Los antecedentes directos son WW 2011, Lema 2.6/2.8 (homogéneo, suma constante) y el caso Bernoulli. Se recomienda citarlos como casos particulares y revisar a mano en Scholar las citas de WW 2011 con "mass function" o "integer" antes de afirmar novedad en un paper.
