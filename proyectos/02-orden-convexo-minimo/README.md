# 02 — Orden convexo mínimo con marginales de conteo

**Estado (02/12/2026):** fases 1–3 hechas. Contraejemplos unimodales sin mínimo convexo (el más chico en {0..5}) y un ejemplo binomial con mínimo, todos certificados en Lean sin `sorry`. Borrador de nota en `nota/`. **Falta:** que Amadeo confirme los enunciados (punto de control) y teoría para las conjeturas C1 (log-cóncavas), C2 (homogéneas unimodales) y C3 (decrecientes heterogéneas).
**Inicio:** 2026-11-30

## Enunciado
Dadas marginales de conteo $F_1,\dots,F_n$ de la familia de Panjer (binomial, Poisson, binomial negativa), ¿cuándo existe una dependencia cuya suma $S_0$ sea mínima en orden convexo entre todas las sumas posibles? Es el problema abierto OP11 de Wang (2015), MF-OP-018 en formal-mathfin, restringido a conteos.

## Novedad / estado del arte
Ver `BITACORA.md`. Problema general abierto. El caso de conteos de Panjer no aparece tratado.

## Plan
1. LP exacto (racional) y barrido de parámetros.
2. Contraejemplo certificado en Lean, o teorema para una familia (binomial).
3. Nota: *Letter* en EAJ, o artículo en IME / Dependence Modeling.

**Actualización (02/12/2026, noche):**
- **Teorema A demostrado** (`teorema_L2.md`): con pmf decrecientes en {0,1,2}, la suma mínima convexa existe para todo n (C3 con L ≤ 2).
- Las conjeturas H y DJM2 quedaron **refutadas** (INTENTOS 13 y 16). La conjetura vigente para el cuerpo es DJM3 (intervalos de niveles).
- **Teorema K3 demostrado** (`lema_sigma_cm.md`, Lemas 1–8): con pmf decrecientes en {0,1,2,3}, T > 1 y μ < 3, la suma mínima convexa existe para todo n, con soporte en {1,2,3}. Así C3 queda probada para L ≤ 3 cuando μ < 3.
  - La prueba es asistida por computadora: un motor de ciclos (`experimentos/exp65_prueba_ciclos.py`) emite certificados de Farkas exactos que valen para todo n.
  - El caso μ ≥ 3 está en curso (exp67).
- **c = 3 (μ ∈ [3,4)) demostrado** (`teorema_c3.md`, asistido por computadora, pendiente de revisión): la suma mínima convexa existe, con soporte en {3,4}. Las correcciones de la revisión de K3 están aplicadas en `lema_sigma_cm.md`.

**Actualización (03/12/2026):**
- c = 3 **revisado** (`revision_c3.md`).
- **Teorema R** (`reduccion_niveles.md`, revisado en `revision_niveles.md`): para μ ≥ 3 alcanza con los niveles c = 3..7.
- **Niveles c = 4, 5, 6 y 7: verificación por computadora completa** (`teorema_niveles.md`): 47, 75, 116 y 172 clases, con todas las hojas Farkas exacto. Registros con nodos internos y sha256 en `experimentos/exp83_registros_sha256.txt`.
- Consecuencia: **C3 para L = 3** (pmf no crecientes en {0..3}, todo n y todo μ) queda **verificada por computadora** (`teorema_L3.md`). **Los niveles 4–7 todavía no tienen revisión independiente**; hasta entonces no se informa como demostrada.

**Actualización (03/12/2026, cierre):**
- **Teorema L3 (C3 con soporte {0..3}) DEMOSTRADO** (`teorema_L3.md`). La prueba es asistida por computadora. K3, los niveles 3–7 y el Teorema R tienen revisión independiente, hecha con asistencia de IA (`revision_K3`, `revision_c3`, `revision_niveles`, `revision_niveles_4_5`, `revision_niveles_6_7`).
- **Enunciado.** Sean p_1, …, p_n leyes no crecientes en {0,1,2,3}, con n cualquiera. Entonces existe un acoplamiento cuya suma S* cumple S* ≤_cx S para todo acoplamiento. Más precisamente:
  - si T ≤ 1, el mínimo es el acoplamiento excluyente;
  - si T > 1 y μ < 3, S* tiene soporte en {1,2,3};
  - si μ ≥ 3, S* toma los valores ⌊μ⌋ y ⌊μ⌋+1.
- Siguen abiertos: C3 con L ≥ 4, C1 y C2.

**Actualización (03/12/2026, D_L):**
- **Teorema D_L** (`DL.md`): para pmf no crecientes en {0..L} con μ ≥ L, existe un acoplamiento con S ∈ {⌊μ⌋, ⌊μ⌋+1}, que es la suma mínima en orden convexo.
  - Reducción en papel: convexidad del conjunto de familias acoplables, vértices (tuplas de uniformes U_k, a lo sumo una componente en una arista) y quitar pares U_v, U_v por inducción en n.
  - Queda una lista finita de familias irreducibles, cada una con un acoplamiento exacto en Q (`experimentos/exp88_DL_vertices.py`).
- **L = 2, 3, 4, 5: demostrado y revisado** (`revision_DL.md`, chequeo independiente asistido por IA). **L = 6, 7:** verificación finita exacta, 0 fallas, sin revisión independiente.
- **Segunda prueba de la parte μ ≥ 3 del Teorema L3:** D_3, con 60 acoplamientos exactos, sin π̄, sin tipos y sin árboles de Farkas.
- **L = 4, 5:** con μ ≥ L la suma mínima existe y es de dos puntos. Para C3 falta sólo K4 / K5 (T > 1, μ < L); K4 queda como conjetura con su evidencia en `DL.md`.
- **(A1) de D_L para todo L: demostrado** por el lema del triángulo (T) (enunciado de Perchet–Rigollet–Le Gouic, OR 72(5) 2024, Prop. 15; prueba propia en `triangulo_prueba.md`, aceptada en `revision_triangulo_prueba.md`, de35131, chequeo independiente asistido por IA).
- Abierto: **D_L para todo L ⟸ (A2-3)** (la base (A2-4\*) se reduce a (A2-3) por el Lema de absorción, `a2_bases.md` §7, revisado en `revision_absorcion.md`; (A2-3) está verificada con acoplamientos exactos, sin prueba a mano).
