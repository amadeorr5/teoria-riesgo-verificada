# 17 — Desigualdad clave de Levin–Leu

**Estado:** En exploración (03/12/2026).
- Enunciado exacto transcripto del PDF de arXiv:2009.02578 (no hay fuente TeX: el envío a arXiv fue sólo PDF).
- La lectura literal de la convención de (2.1) da F < 0. La lectura correcta es que las poblaciones de K reciben los exponentes nulos.
- Reformulación exacta (PRUEBA §1): F·b!(m−b)! = Σ_{T⊇B} P_T/e_b(T) − Σ_T P_T/e_b(C), con P_T un permanente.
- **Probado [D]:** el caso k = c − b, para todo b (Teorema A), y el caso b = 1, para todo c, k y odds arbitrarios (Teorema B, por transporte explícito).
- **Probado [D] (intento 3):** Teorema C. Vale para k = c − b − 1 y a = (r, …, r, a_{b+1}, 0, …, 0), para todo b y odds arbitrarias. La prueba usa un lema de inclusión para muestreo condicional de Bernoulli (PRUEBA §7).
- **Numérico [N]:**
  - Búsqueda adversaria sin contraejemplos para c ≤ 6, y 600 casos al azar sin contraejemplos con c = 7 y 8.
  - Para c ≤ 6 vale una conjetura de dominancia estocástica (D) que implicaría el caso general (PL dual).
- **Abierto:** b ≥ 2 con 1 ≤ k < c − b. Intento 2: b = 2 sin prueba. Las rutas vía el Teorema B fallan; el caso |V| = 1 del modelo V queda reducido a un lema de inclusión para muestreo condicional de Bernoulli, verificado numéricamente (PRUEBA §6).

**Inicio:** 2026-12-03 (radar R28)

## Enunciado
Datos:
- Enteros 1 ≤ b < c y 1 ≤ k ≤ c − b; un r > 0; odds w_1 ≥ … ≥ w_c ≥ 1, no todos iguales.
- Un vector a con a_1 ≥ … ≥ a_b = r ≥ a_{b+1} ≥ … ≥ a_{c−k} > a_{c−k+1} = … = a_c = 0, y a* = (r, …, r, 0, …, 0) con b componentes r.
- B = {1, …, b}, C = {1, …, c}, ℘_C el grupo simétrico, y ℘_{C∖K} el subgrupo que fija K.
- σ_K manda K a Z = {c−k+1, …, c} por transposiciones.

Levin–Leu (ec. (2.1), p. 3):
 F(a) = Σ_{K⊂C∖B, |K|=k} [Σ_{π∈σ_K℘_{C∖K}} w_π^a / Σ_{π∈σ_K℘_{C∖K}} w_π^{a*}] − C(c−b, k)·[Σ_{π∈℘_C} w_π^a / Σ_{π∈℘_C} w_π^{a*}],
con w_π^a "= w_{π(1)}^{a_1} ⋯ w_{π(c)}^{a_c}" (texto literal).

**Desigualdad clave:** F(a) > 0 para todo a ≠ a* como arriba. Es el Teorema 4.1 de Levin–Leu (2013), cuya prueba depende de un lema de positividad de cusums (Lema 2.1 de arXiv:2009.02578) que sólo está verificado hasta c = 6.

**Convención (verificada numéricamente, `exp01`):**
- Con la lectura literal, la coclase a la izquierda manda a_K a w_Z, y F(a) < 0 en 122 de 300 casos al azar (c ≤ 5).
- Con la lectura w_π^a = Π_j w_j^{a_{π(j)}} (equivalente a usar la coclase a derecha), las poblaciones de K, que nunca son de B, reciben los k exponentes nulos. Así F(a) > 0 en todos los casos con a ≠ a*.
- Es la lectura con sentido en la aplicación: K son las poblaciones eliminadas. **Usamos esa lectura.** Habría que confirmarla con Levin–Leu (2013).

## Novedad / estado del arte
- Radar: `proyectos/relevamientos/radar/r28.md`.
- Levin–Leu (arXiv:2009.02578, p. 2 y 6) dicen que el Lema 2.1 "is still an open problem for all values of c" y que está verificado hasta c = 6.
- La prueba de 2022 ("…with equal odds", Seq. Anal.) cubre sólo odds iguales, según su resumen; no se pudo leer.
- **Riesgo para el Teorema B (b = 1):**
  - Leu y Levin (1999, Statistica Sinica 9, 879–891) probaron la fórmula de cota inferior de Levin–Robbins (1981) para el mejor de c binomiales, que es el caso b = 1 de la aplicación.
  - Es probable que el caso b = 1 de la desigualdad clave esté implícito ahí. No se pudo leer el texto completo.
  - Lo nuestro es una prueba corta y directa de F > 0 para b = 1. No hay que presentarlo como resultado nuevo sin cotejar ese paper.
- No se encontró ninguna prueba del caso general.

## Plan de la demostración
1. Reformulación por permanentes [hecho, PRUEBA §1].
2. Casos k = c − b y b = 1 [hechos, §2–§3].
3. Conjetura de dominancia (D) [N, §4]: con ella sale todo b. Buscar un transporte explícito que generalice el de b = 1.
4. Alternativa: buscar contraejemplos con c ≥ 7 en regímenes extremos.

## Estado de la formalización
- Nada en Lean todavía. El Teorema B es elemental (sumas finitas y monotonía de permanentes) y se podría formalizar.

## Decisiones
- 2026-12-03: se abre como proyecto 17 (prover, por indicación del coordinador).
- 2026-12-03: se adopta la convención "K recibe exponente 0" (ver Enunciado).

## Fuentes
- B. Levin, C.-S. Leu, *Positivity of cumulative sums for multi-index function components explains the lower bound formula in the Levin–Robbins–Leu family…*, Sequential Analysis (2021), arXiv:2009.02578 (PDF descargado el 03/12/2026).
- B. Levin, C.-S. Leu, *A key inequality for lower bound formulas for lattice event probabilities*, Seq. Anal. 40(4) (2021) 554–574. No se pudo leer.
- C.-S. Leu, B. Levin, *On the probability of correct selection in the Levin–Robbins sequential elimination procedure*, Statistica Sinica 9 (1999) 879–891 (sólo el resumen).
