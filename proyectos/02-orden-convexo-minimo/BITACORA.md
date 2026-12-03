# Bitácora de investigación — 02 Orden convexo mínimo con marginales de conteo

## 2026-11-30 — Fase 1: estado del arte (`investigacion-frontera`)

### Enunciado
Dadas marginales $F_1,\dots,F_n$ en $\mathbb N_0$, sea $D_n = \{X_1+\dots+X_n : X_i \sim F_i\}$ con dependencia arbitraria. ¿Existe $S_0 \in D_n$ con $S_0 \le_{cx} S$ para todo $S \in D_n$?
**Nuestro caso:** las $F_i$ son de la familia de Panjer (binomial, Poisson, binomial negativa).

**Reformulación entera, que es la herramienta.** Para sumas enteras con la misma media, $S_0 \le_{cx} S \iff E(S_0-k)_+ \le E(S-k)_+$ para todo $k \in \mathbb N_0$. Entonces existe un mínimo $\iff$ algún acoplamiento alcanza a la vez $m_k = \min E(S-k)_+$ para todo $k$. Con soporte finito, esto es una factibilidad de programación lineal y se puede certificar con Farkas, también en Lean.

**Sinónimos para buscar:** $\Sigma_{cx}$-smallest element, Σ-countermonotonicity, minimal convex sum, joint mixability / complete mixability, Fréchet class, extremal negative dependence, risk aggregation with dependence uncertainty, lower convex bound.

### Qué se sabe (fecha de lectura: 30/11/2026)

| Resultado | Fuente | Nivel |
|---|---|---|
| Formulación del problema y su estado abierto: "no queda claro bajo qué condiciones existe un mínimo" (OP11) | Wang, *Current open questions in complete mixability*, Probability Surveys 12 (2015), arXiv:1411.6190 | B |
| No siempre existe: contraejemplo con tres marginales uniformes discretas | Bernard, Jiang & Wang (2014), Ex. 3.1, citado por formal-mathfin y por Puccetti–Wang | B (citado) |
| Contraejemplo más chico, uniformes en {0,0,4}, {0,2,5}, {0,4,6}, **verificado en Lean** | formal-mathfin `MathFin.exists_not_convexOrder_sum` (25/11/2026) | A |
| Si la marginal es n-completamente mezclable, la mezcla completa es el mínimo | formal-mathfin `convexOrder_sum_of_completelyMixable` (25/11/2026) | A |
| Existe cuando todas las $F_i$ tienen densidades decrecientes | Bernard et al. (2014), citado por formal-mathfin | B (citado) |
| Ser el mínimo implica ser Σ-contramonótono (Thm 3.8d). Toda clase de Fréchet tiene algún vector Σ-contramonótono (Thm 3.7). La binomial $B(d, p/q)$ es q-completamente mezclable (Prop 3.6b, leída de un resumen) | Puccetti & Wang, *Extremal dependence concepts*, Statistical Science 30(4) 2015 | B |
| **Bernoulli:** siempre existe el mínimo, y Σ-contramonótono equivale a ser el mínimo | Cossette, Marceau, Mutti & Semeraro, arXiv:2504.17679 (mayo 2025). Ojo: hay una frase del §4.2 que contradice su Remark 2; verificar en el PDF | C |
| Bernoulli simétricas; 3 dimensiones | Mutti & Semeraro arXiv:2309.17346; Fontana & Semeraro arXiv:2512.06786 | C |
| Siniestros "excluyentes": el conteo mínimo en orden convexo es de dos puntos adyacentes | Mohammed, *Joint Exclusivity*, arXiv:2604.17490 v4 (oct. 2026) | C/D (un solo autor, sin publicar) |

### Veredicto de novedad
- **Problema general: ABIERTO.** Lo declara abierto Wang (2015) y lo repite formal-mathfin (MF-OP-018, revisado el 25/11/2026). No encontré a nadie que lo cerrara.
- **Caso de marginales de conteo de Panjer (Poisson, binomial negativa, binomial heterogénea): NO TRATADO** en lo que encontré. Ninguno de los cuatro trabajos recientes que leímos lo aborda ni lo plantea como pregunta (informe de lectura del 30/11). Lo más cercano: Bernoulli (siempre existe), binomial con estructura de mezclabilidad completa (Puccetti–Wang) y un resultado lateral de Cossette et al. (Remark 3) sobre leyes en {0,…,d}.
- **Riesgo de competencia:** el problema está en el catálogo público de formal-mathfin desde el 19/11/2026 (issue #554, con 1 comentario).

### Puentes

| Estructura | Área | Herramienta | ¿Usada acá? |
|---|---|---|---|
| Optimizar sobre acoplamientos con marginales fijas | Transporte óptimo multimarginal | Dualidad de Kantorovich, LP | Parcial (Puccetti–Wang §4) |
| "Lo más cerca posible de una constante" en enteros | Mayorización, sumas de Bernoulli | Leyes de dos puntos adyacentes | Sí en Bernoulli; no en Poisson |
| Factibilidad lineal con muchas restricciones | Investigación operativa | Farkas y certificados racionales verificables en Lean | **No probada** |
| Familias cerradas por convolución (Poisson, BN con $p$ común, binomial con $p$ común) | Distribuciones de Panjer | Descomposición en sumandos Bernoulli/geométricos | **No probada** |
| Strongly Rayleigh, polinomios estables | Combinatoria / probabilidad | Cossette et al. lo conectan con Bernoulli | No para conteos |

### Experimento exploratorio 01 (`experimentos/exp01_lp_minimo.py`, punto flotante con HiGHS)
- **Binomiales:** 6 casos (3 homogéneos y 3 heterogéneos), **en todos existe el mínimo**. Ejemplo: Bin(2;0.3)+Bin(3;0.5)+Bin(4;0.2) → la suma mínima pone masa en {2,3,4}: 0.1016 / 0.8968 / 0.0016.
- **Poisson y BN truncadas en K=9:**
  - existe mínimo para Poisson(1,1,1), Poisson(2,2,2), 3×BN(1;0.5) y 3×BN(2;0.6);
  - **"no existe"** para Poisson(0.5,0.5,0.5) y Poisson(0.3,1.2,2.0), pero con un exceso de ~$10^{-6}$, del orden de la masa truncada. **Probable artefacto de truncación o de redondeo. NO es un contraejemplo.**

### Próximos pasos (Fase 2)
1. Rehacer el LP en **aritmética racional exacta** para binomiales y con K creciente para Poisson, para ver si el exceso tiende a 0.
2. Barrido sistemático de parámetros (n = 3, binomiales heterogéneas) buscando el primer caso sin mínimo. Si aparece, se certifica con Farkas y Lean.
3. Conjetura candidata: "con marginales binomiales siempre existe el mínimo" (generalizaría el caso Bernoulli). Hay que verificar que no esté en Cossette et al. ni en Puccetti–Wang.
4. Leer el PDF de 2504.17679 (§3–4, Remark 3) y la §5 de Puccetti–Wang, que no se llegó a leer.

### Qué no pude verificar
- Bernard, Jiang & Wang (2014): no lo abrí; lo conozco por citas.
- La §5 (open problems) de Puccetti–Wang.
- La contradicción interna de 2504.17679.
- Una búsqueda en citas de Wang (2015) con Semantic Scholar u OpenAlex.

## 2026-12-02 — Fase 2: cálculo exacto y barridos

### Herramientas nuevas (`experimentos/`)
- `lp_comun.py`: calcula m_k = min E(S−k)₊ y el **gap** t* = min_π max_k [E_π(S−k)₊ − m_k]. Existe el mínimo ⇔ t* = 0. Del dual salen los pesos w_k.
- `certificado.py`: **certificado exacto en racionales** de que no existe el mínimo. Pesos w ≥ 0, potenciales de Kantorovich u_i con Σ u_i(x_i) ≤ Σ_k w_k (s−k)₊ en toda la grilla, y acoplamientos exactos π_k. Si L := Σ_i E u_i(X_i) > U := Σ_k w_k E_{π_k}(S−k)₊, ningún S₀ es mínimo. Es un chequeo finito, ideal para Lean.
  - **Control:** reproduce el contraejemplo de formal-mathfin ({0,0,4}, {0,2,5}, {0,4,6}) con margen exacto **1/6**, pesos 1/2 en k = 6 y en k = 8.

### Hallazgo 1: los "no existe" de Poisson del exp01 eran ruido numérico
- Con K creciente, el "gap" de Poisson(½,½,½) se queda en ~1e-6 aunque la masa truncada es ~1e-10. Además, todo el peso dual cae en **un solo k**, y eso es imposible: con un solo k, m_k es por definición alcanzable. Son tolerancias de HiGHS (~1e-7 por restricción, con 1000 variables).
- **Regla desde ahora:** ningún "no existe" cuenta sin certificado exacto.

### Hallazgo 2: con binomiales siempre existe el mínimo (16.050 ternas)
- `exp02_barrido_binomial.py`: ternas Bin(mᵢ, pᵢ) con mᵢ ≤ 5 y pᵢ ∈ {0,1; …; 0,9}. En las 16.050 el gap fue **exactamente 0**. Con mᵢ ≤ 3 son 3.489 ternas, también todas con gap 0.

### Hallazgo 3: la contramonotonía secuencial no alcanza (`exp04`)
- X₁ contra X₂ y la suma contra X₃, probando los tres órdenes. Alcanza el mínimo en 6 de 200 casos log-cóncavos y falla incluso en Bin(2;0,3)+Bin(3;0,5)+Bin(4;0,2), con un exceso de 0,09. El mínimo, cuando existe, usa acoplamientos más finos.

### Hallazgo 4: estructura de la suma mínima, ley explícita G (`cota_G.py`)
- En los casos log-cóncavos el mínimo tiene **colas mutuamente excluyentes**: para k grande, P(S* ≥ k) = Σᵢ P(Xᵢ ≥ k), o sea que cuando una Xᵢ es grande las demás valen 0. Abajo vale lo simétrico: cuando una Xᵢ es chica, las demás están en su máximo. El cuerpo queda en dos enteros consecutivos {c, c+1}.
- **Lema (cota inferior G).** Sea G_c la ley con cuerpo en {c, c+1}, cola superior excluyente (las demás en su mínimo aᵢ) y cola inferior excluyente (las demás en su máximo bᵢ). Si G_c es una ley válida (masas del cuerpo ≥ 0), entonces **G_c ≤cx S para toda suma S** con esas marginales.
  - *Demostración.* Para k ≥ c+1, E_G(S−k)₊ sólo usa la cola superior y vale Σᵢ E(Xᵢ − aᵢ − (k − A))₊. Esto es ≤ E(S−k)₊ por la superaditividad de (·−t)₊ en ℝ≥0, aplicada a Xᵢ − aᵢ con t = k − A ≥ 0.
  - Para k ≤ c, E(S−k)₊ = μ − k + E(k−S)₊, y el mismo argumento con bᵢ − Xᵢ acota E(k−S)₊.
  - **Corolario:** si G_c se puede alcanzar, es el mínimo y su ley es explícita.
- El LP coincide con G_c en 373 de 400 ternas binomiales al azar y en 149 de 150 log-cóncavas. Los "picos" no coinciden: ahí el mínimo, cuando existe, tiene otra forma.

### Hallazgo 5: tener soporte completo no alcanza para que exista el mínimo
- Al contraejemplo de formal-mathfin le agrego una masa ε en cada punto de {0..6}. Sigue sin haber mínimo, con certificado exacto, hasta ε = 1/20 (35 % de la masa uniforme): margen 1/120. La razón es que el gap es continuo en las marginales.

### Hallazgo 6: **la unimodalidad no alcanza** (resultado nuevo)
- `exp03`: 1.000 marginales positivas, 1.000 unimodales y 1.000 log-cóncavas tomadas al azar, sin ningún contraejemplo. Entre las arbitrarias con L = 6 hubo 4 de 300, todas certificadas.
- `exp05`, búsqueda dura: los "picos" (una moda con mucha masa y colas planas) dan **9 contraejemplos unimodales certificados** en 600 casos. Las mesetas, las geométricas y las **log-cóncavas dan 0** en 600 casos cada una. Con n = 4 y L = 3 tampoco hubo contraejemplos.
- `exp06`: con picos en una grilla y L = 2, 3, 4 no hay contraejemplos; el más chico encontrado tiene L = 6.
- **Contraejemplo estrictamente unimodal**, con pesos (50,51,52,53,54,55,1000)/1315, (55,2500,55,54,53,52,51)/2820 y (52,53,54,55,2500,55,54)/2823. Margen exacto 1.526.237/1.395.804.120.
- **Conjetura que queda en pie (C1):** con marginales enteras **log-cóncavas** (incluye binomial, Poisson y binomial negativa) siempre existe la suma mínima en orden convexo.

### Lean: contraejemplos certificados (`RiesgoVerificado/OrdenConvexoMinimo*.lean`)
- `OrdenConvexoMinimo.lean` define acoplamiento, `esp` y `EsMinimoConvexo`. Este último compara con **toda** φ convexa, no sólo con las stop-loss. También están la dualidad débil (`cota_dual`), el certificado real y su versión entera (`no_existe_minimo_de_enteros`), y la unimodalidad débil y estricta.
- `OrdenConvexoMinimoEjemplos.lean` tiene dos ejemplos:
  - `PicoMeseta`: pesos (1,1,1,1,1,1,20)/26, (1,50,1,1,1,1,1)/56 y (1,1,1,1,50,1,1)/56; pesos ½ en k = 8 y k = 10; margen **3/728**;
  - `Estricta`.
  Cada uno prueba que son pmf, que son unimodales (en `Estricta`, estrictamente), que hay acoplamientos (o sea, que el enunciado no es vacío) y `no_existe_minimo`.
- Técnica: `decide` sobre `ℚ` se traba (no reduce `Rat.add`), así que todo se escala a `ℤ` y se verifica con `decide +kernel`, sin `native_decide`. `lake build` completo da OK y `#print axioms` muestra sólo propext, Classical.choice y Quot.sound.
- **PUNTO DE CONTROL PENDIENTE (Amadeo):** confirmar que los enunciados Lean dicen lo que dice el LaTeX. Están en la bitácora diaria del 02/12. Amadeo pidió seguir sin parar, así que se demostró igual, pero no se publica nada hasta que lo confirme.

## 2026-12-02 (cont.) — Fase 3: novedad, caso homogéneo y certificados de existencia en Lean

### Chequeo de novedad (fuentes leídas el 02/12/2026)
- **Bernard, Jiang & Wang (2014), IME** (PDF leído). El Ejemplo 3.1 tiene marginales uniformes en {0,3,8}, {0,6,16} y {0,7,13}: en la grilla entera tienen huecos, así que **no son unimodales**. Los teoremas 3.1–3.3 tratan el caso **homogéneo** (F₁ = … = Fₙ) con densidades decrecientes. En §7 los autores esperan que la cota sea alcanzable "para todas las densidades unimodales" bajo condiciones de suavidad, y dicen que el caso heterogéneo está abierto incluso con densidades decrecientes.
- **Mohammed (2026), arXiv:2604.17490, "Joint Exclusivity"** (resumen e introducción). Trabaja con agregados de frecuencia y severidad, no con marginales enteras arbitrarias. La introducción dice que con severidades heterogéneas los extremos pueden no existir. Sin verificar todavía: el Apéndice B tendría un contraejemplo con tres líneas heterogéneas. **Pendiente: leer el Apéndice B** y ver si sus marginales son unimodales.
- **Veredicto provisorio:** no encontré publicado un contraejemplo **unimodal** (y menos estrictamente unimodal) de existencia del mínimo convexo. El nuestro es heterogéneo y discreto, así que no contradice la expectativa de BJW, que es homogénea y continua, pero sí marca el límite en el caso heterogéneo.

### Hallazgo 7: caso homogéneo (`exp07_homogeneo.py`)
- n copias de una misma pmf unimodal (picos, mesetas, geométricas, log-cóncavas y picos asimétricos), con n = 3 y L = 3..8, y con n = 4 y L = 3..5: **0 candidatos en 2.700 casos**. Es compatible con la expectativa de BJW en el caso discreto. Los contraejemplos unimodales necesitan **heterogeneidad** (modas en lugares distintos).
- Nueva conjetura **C2**: con marginales iguales y unimodales en ℤ, el mínimo convexo existe.

### Lean: el otro lado, certificados de existencia
- `taylor_discreto` y `taylor_stoploss`: para φ en los enteros, φ(s) = φ(0) + s·Δφ(0) + Σⱼ Δ²φ(j)(s−j−1)₊.
- `dif2_nonneg`: si φ es convexa, Δ²φ ≥ 0.
- **`cx_de_stoploss`**: si dos acoplamientos de las mismas marginales cumplen E(S−k)₊ ≤ E(S'−k)₊ para todo k ∈ ℕ, entonces E φ(S) ≤ E φ(S') para toda φ convexa. La igualdad de medias sale de `suma_potenciales`.
- **`es_minimo_de_certificados`** / **`es_minimo_de_enteros`**: alcanza con un acoplamiento y, para cada k, potenciales duales factibles cuyo valor iguale E_{π*}(S−k)₊ para concluir `EsMinimoConvexo`. Todas las hipótesis son cuentas finitas en ℤ.
- Ejemplo `Binomiales`: Bin(2,3/10), Bin(3,1/2) y Bin(4,1/5). **`existe_minimo`** queda probado. La ley de la suma mínima es P(S=2) = 127/1250, P(S=3) = 1121/1250 y P(S=4) = 1/625.
- `lake build` completo da OK. `#print axioms` (de `existe_minimo`, `cx_de_stoploss` y `es_minimo_de_certificados`) muestra sólo propext, Classical.choice y Quot.sound.
- Scripts: `certificado_existencia.py` (acoplamiento exacto y potenciales exactos por holgura complementaria) y `exportar_existencia.py`.

### Enunciado para el punto de control (agregado)
- **LaTeX.** Para X₁ ~ Bin(2,0.3), X₂ ~ Bin(3,0.5) y X₃ ~ Bin(4,0.2) existe un acoplamiento π* tal que S* ≤cx S para toda suma S con esas marginales.
- **Lean.** `EsMinimoConvexo f1 f2 f3 (fun a b c => P a b c / 5000)`.

### Pendientes
- [x] Mohammed (2026), Apéndice B (PDF leído el 02/12/2026). El Ejemplo B.1(1) **no** compite con el nuestro:
  - el mínimo se busca dentro de la clase *jointly exclusive* Xᵢ = BᵢYᵢ con severidades independientes, no en toda la clase de Fréchet;
  - las marginales son ½δ₀+½δ₁ (dos veces) y ½δ₀+¼δ₁+¼δ₃, que tiene un hueco en 2 y por eso **no es unimodal** en ℤ.
  - El veredicto de novedad se mantiene.
- [ ] Teoría para C1 (log-cóncavas) y C2 (homogéneas unimodales): condiciones para que G_c sea alcanzable.
- [ ] Nota en LaTeX (inglés) con los dos lados certificados.

### Fase 4 (02/12/2026): contraejemplo más chico y nota
- `exp06` terminó:
  - con picos en grilla (peso 1 y una moda alta) y L ≤ 4: 0 contraejemplos;
  - con **L = 5: 126 certificados**. El más simple: (3,1,1,1,1,1)/8, (1,1,20,1,1,1)/25 y (1,1,1,1,8,1)/13. Pesos ½ en k = 7 y k = 8; margen **27/2600**. Ahí m₇ = 1250/2600 y m₈ = 17/2600, pero el mínimo conjunto es 1321/2600 > 1267/2600.
  - pmf **decrecientes heterogéneas** con L = 3..6: 0 en 1.600. Lleva a la **conjetura C3**, la versión discreta del caso que BJW §7 declaran abierto.
- Lean: ejemplo `Chico` (`no_existe_minimo` y `f_unimodal`). Build completo OK y axiomas estándar.
- Nota: `nota/orden_convexo_unimodal.tex`, 5 páginas, en inglés, con autoría, ORCID y declaración de uso de IA. Marcas \VER pendientes: el título de Cossette et al. 2025 y la URL del repositorio.
- LinkedIn: borrador `linkedin/2026-12-02_orden-convexo-unimodal.md`. CANALES: agregada la recorrida del 02/12.

### Enunciado agregado para el punto de control
- **LaTeX.** Para las pmf en {0..5} con pesos (3,1,1,1,1,1)/8, (1,1,20,1,1,1)/25 y (1,1,1,1,8,1)/13 (unimodales) no existe una suma mínima en orden convexo.
- **Lean.** `Chico.no_existe_minimo : ¬ ∃ π, EsMinimoConvexo f1 f2 f3 π`.

## 2026-12-02 (noche): Fase 5, conjetura C3 (pmf decrecientes heterogéneas)

### Literatura
- **Jakobsons, Han & Wang (2016, SAJ)**, PDF leído (versión del 15/01/2015). Prueban que el mínimo existe con marginales **heterogéneas con densidades decrecientes**: "in the case of decreasing densities the problem is fully solved" (p. 17). La estructura es colas mutuamente excluyentes más un cuerpo *jointly mixable* (constante). → **C3 es la versión DISCRETA** de ese teorema. En lo discreto no hay suma constante por los átomos, y la prueba continua no se traslada.
- Búsqueda (02/12): no encontré *joint mixability* discreta para pmf decrecientes. Wang & Wang (MOR) trabaja en el caso continuo (densidades escalonadas). Cossette et al. 2025 = arXiv:2504.17679, "Extremal negative dependence and the strongly Rayleigh property" (título corregido en la bib).

### Evidencia de C3 (`exp08`)
- **550/550 casos con certificado EXACTO de existencia**: n = 3 con L ≤ 5 (400) y n = 4 con L ≤ 3 (150).
- Forma explícita "colas excluyentes + cuerpo en {t*−1, t*}" con t* = min{k ≥ 1 : Σ E min(Xᵢ,k) ≤ k}: vale en 371/400 (n = 3) y en 150/150 (n = 4, L ≤ 3). Con L = 2 vale en 300/300.
- **Diferencia con el caso continuo:** en ~7 % de los casos con n = 3 el mínimo existe pero NO tiene esa forma. Tampoco lo describen la cota del Lema ni la cota por particiones (`exp09`, 10/150 fallas). Lo discreto es genuinamente distinto.

### Subproblema: marginales decrecientes en {0,1,2} (`exp10`–`exp14`)
- **Teorema candidato T.** Sean Xᵢ con pmf no crecientes en {0,1,2} (rᵢ ≥ pᵢ ≥ qᵢ).
  - (i) Si Σ P(Xᵢ ≥ 1) ≤ 1, el acoplamiento excluyente es el mínimo (trivial).
  - (ii) Si no, existe un acoplamiento con S ∈ {⌊μ⌋, ⌈μ⌉}, que por lo tanto es el mínimo.
- `exp10`: (ii) vale en 1.200/1.200 (n = 2..5). Con sólo p ≥ q falla (74/300 con n = 2); sin restricciones falla aún más. **La hipótesis r ≥ p también hace falta.**
- Construcciones que NO alcanzan:
  - (`exp11`) Fᵢ contiguos con los G al final.
  - (`exp12`) Apilado puro de los 2n arcos en cualquier orden: falla en 191/200 casos con n = 2.
  - (`exp13`) Fᵢ consecutivos con los G repartidos por flujo: falla en 82/150 casos con n = 3. Hace falta repartir los solapamientos de los F, no concentrarlos en una sola costura.
- **`exp14`: descripción poliedral.** Las facetas de conv{(1{xᵢ≥1}, 1{xᵢ=2})ᵢ : x ∈ {0,1,2}ⁿ, Σx ∈ {c, c+1}} son, con n = 3 y n = 4 y todo c, las triviales más las **desigualdades de conteo**: para I, J disjuntos,
  m(I,J,c) ≤ Σ_{i∈I} P(Xᵢ≥1) + Σ_{j∈J} P(Xⱼ=2) ≤ M(I,J,c),
  donde M y m son el máximo y el mínimo de #{i∈I : xᵢ≥1} + #{j∈J : xⱼ=2} sobre los patrones permitidos.
  - **Conjetura H:** esa descripción vale para todo n.
  - Plan: (1) probar H; (2) probar que "decrecientes + T > 1 ⇒ desigualdades de conteo con c = ⌊μ⌋" (elemental). Así queda T(ii) y el caso L = 2 de C3.

### Teorema demostrado en papel (02/12/2026): caso {0,1,2} con μ ≤ 2
**Teorema (c = 1).** Sean X₁,…,Xₙ en {0,1,2} con leyes **arbitrarias** (rᵢ, pᵢ, qᵢ). Sean αᵢ = pᵢ + qᵢ, T = Σαᵢ y μ = Σ(pᵢ + 2qᵢ), con 1 ≤ μ ≤ 2. Hay un acoplamiento con S ∈ {1, 2} **si y sólo si** T ≥ 1 y αₖ + Σ_{j≠k} qⱼ ≤ 1 para todo k.
- *Necesidad.* S ≥ 1 obliga a que alguien valga ≥ 1, de donde T ≥ 1. Si Xⱼ = 2, los demás valen 0; entonces los eventos {Xₖ ≥ 1} y {Xⱼ = 2} (j ≠ k) son disjuntos dos a dos.
- *Suficiencia* (construcción explícita). D ⊂ [0,1) con |D| = T − 1, donde S = 2. Se eligen dᵢ ∈ [0, min(pᵢ, T−1)] con Σdᵢ = 2(T−1). Esto es posible si y sólo si Σ min(pᵢ, T−1) ≥ 2(T−1), que equivale a μ ≤ 2 más la condición sobre αₖ. Los dᵢ se ponen consecutivos en un segmento de largo 2|D| y se pliegan sobre D: cada punto de D queda cubierto por dos riesgos distintos con Xᵢ = 1. En Dᶜ, de medida 2 − T, se ponen consecutivas las partes propias αᵢ − dᵢ ≥ qᵢ, y en cada una se marca un subconjunto Gᵢ de medida qᵢ donde Xᵢ = 2. Resultado: S = 2 en D y S ∈ {1, 2} en Dᶜ.
- **Corolario (C3 con L = 2, μ ≤ 2).** Con pmf decrecientes (r ≥ p ≥ q) y T > 1, la condición vale. De r ≥ p sale 2pₖ + qₖ ≤ 1; de p ≥ q sale qⱼ ≤ μⱼ/3. Entonces αₖ + Σ_{j≠k} qⱼ < (2αₖ − qₖ + 2)/3 ≤ 1. Así **el mínimo convexo existe y es la ley de dos puntos en {1, 2}**. Si T ≤ 1, el acoplamiento excluyente alcanza la cota del Lema y es el mínimo (vale para cualquier marginal en ℕ).
- Por simetría X ↦ 2 − X sale el caso μ ≥ 2n − 2.

### μ > 2 (en curso)
- `exp16`: restringir a B = #{Xᵢ ≥ 1} ∈ {⌊T⌋, ⌈T⌉} no pierde factibilidad: 0/1.800 fallas, n = 2..7. Es la estructura a probar.
- `exp15`: la inducción por fusiones dentro de la clase decreciente no cierra.
- `exp17`: la inducción en c por fusiones complementarias Z = Xᵢ + Xⱼ − 1, cerrando con la caracterización exacta de c = 1, tampoco cierra (44/150 casos sin cadena con n = 3). Hay que pasar de dos riesgos a la vez a una construcción por capas.

### 2026-12-02 — μ > 2, intento con arcos + flujo (exp18)

- Idea probada: poner cada F_i = {X_i ≥ 1} como arco en el círculo, apilados (así N_F ∈ {b, b+1}), y elegir G_i = {X_i = 2} ⊂ F_i con un LP de flujo por átomos para que S ∈ {c, c+1}. Se prueban los n! órdenes de apilado.
- Resultado (leyes decrecientes al azar, μ > 2): n = 3, sólo 52/300 casos admiten algún orden; n = 4, 176/200. **Los F en arcos no alcanzan**: el acoplamiento mínimo necesita F que no sean arcos consecutivos (en el LP de exp16 aparecen patrones con B = b y B = b+1 mezclados de forma no cíclica).
- Conclusión: descartada la construcción de arcos (confirma lo visto en exp11/exp13). Queda la vía de las desigualdades de conteo (conjetura H) o una construcción de F por "plegado doble" como en el caso c = 1.
- Archivo: `experimentos/exp18_arcos_flujo.py`.

### 2026-12-02 — Marginales de la clase de Panjer (exp19, exp20)

Pregunta: con conteos heterogéneos Poisson(λ), Bin(m,q) y BN(r,p) (incluida r < 1, que no es log-cóncava), ¿existe la suma mínima en orden convexo? Nadie lo trató según el relevamiento.
- Truncado adaptativo (cola < 1e-5, renormalizada; la ley truncada sigue log-cóncava, o decreciente si BN r<1). Con colas de 1e-12 el LP se enferma y da gaps espurios de ~1e-7: por eso el truncado.
- **exp19, n = 3:** 200 casos al azar, **gap t* = 0 en todos** (el mínimo existe).
- **exp20, n = 3:** el mínimo coincide con alguna ley explícita G del Lema (colas excluyentes + cuerpo en dos enteros, una o dos colas) en 78 de 120 casos; **en 42 no**. Igual que en C3: el mínimo existe pero no siempre tiene la forma "colas + dos puntos".
- Consecuencia: un teorema para Panjer no puede ser "el mínimo es G"; hace falta describir la estructura del mínimo en los casos restantes (próximo paso: mirar el acoplamiento óptimo en esos 42 casos).
- **exp19, n = 4:** 120 casos al azar, gap = 0 en todos. El mínimo existe también con cuatro riesgos.
- **exp21:** en los casos donde el mínimo no es G, los umbrales k con m_k > ψ(k) (cota del Lema) forman un bloque de enteros consecutivos alrededor de ⌊μ⌋, de largo variable (1 a 5 en 150 casos). **No hay una forma fija "colas + tres puntos"**: el cuerpo del mínimo puede ocupar varios valores. (Ojo: con Poisson/BN la cola inferior del Lema depende del truncado; conviene usar sólo la cota superior y (μ−k)₊.)
- Conclusión provisoria: para la clase de Panjer la evidencia de existencia es fuerte (n = 3 y 4, 320 casos, incluida BN r < 1), pero el mínimo no tiene una fórmula cerrada simple. Lo demostrable a corto plazo es la existencia, no la forma; eso es un caso de C1/C3, todavía abierto en general.

### 2026-12-02 — Conjetura DJM: mezclabilidad discreta de pmf decrecientes (exp22, exp23)

Idea: JHW 2016 prueban el caso continuo de C3 con colas excluyentes + un cuerpo *jointly mixable*, y la pieza del cuerpo es el teorema de Wang & Wang (2011): densidades monótonas son conjuntamente mezclables sii vale la condición de medias. **Hace falta el análogo discreto**, que es exactamente lo que nuestro teorema de {0,1,2} resuelve para L = 2.

**Conjetura DJM.** Sean f_1, …, f_n pmf decrecientes, f_i en {0, …, L_i} con f_i(L_i) > 0, B = Σ L_i y c un entero con 0 ≤ c < B. Entonces existe un acoplamiento con S = ΣX_i ∈ {c, c+1} **si y sólo si**
  (i) max L_i ≤ c + 1,
  (ii) Σ_i E min(X_i, c) ≥ c,
  (iii) max L_i ≤ B − c,
  (iv) Σ_i E min(L_i − X_i, B − c − 1) ≥ B − c − 1.
(ii) y (iv) implican c ≤ μ ≤ c + 1. Las cuatro son exactamente "la ley de dos puntos en {c, c+1} no viola la cota del Lema" (cola superior e inferior), así que **"sólo si" ya está demostrado** (es el Lema). Lo abierto es el "si".
- Consistente con el teorema de {0,1,2}: con L_i = 2 y c = 1, (ii) es T ≥ 1, (iv) es μ ≤ 2 y la condición α_k + Σ_{j≠k} q_j ≤ 1 es automática para decrecientes.
- **Evidencia:** exp22 (cota del Lema numérica) 600 casos n = 3, 4 sin discrepancias; exp23 (forma explícita) 882 pares (leyes, c) con decrecientes y uniformes discretas, sin discrepancias (salvo el caso trivial B = 0).
- **Hace falta que sean decrecientes:** con pmf arbitrarias la equivalencia falla (62/300); con log-cóncavas falla en 3/300 (casos que mezclan una ley creciente). Igual que en Wang–Wang, donde hace falta monotonía.
- **Plan de demostración:** (1) toda pmf decreciente es mezcla de uniformes discretas U{0..m}, con pesos (m+1)(f(m) − f(m+1)); (2) probar DJM para uniformes (los "ladrillos"); (3) acoplar los índices de mezcla para que cada combinación cumpla (i)–(iv) con el mismo c (un problema de transporte). (4) Con DJM y el argumento de colas de JHW, atacar C3 completa.
- **exp24 (paso 3 del plan, negativo):** acoplar los índices de mezcla de uniformes para que cada combinación sea mezclable con el mismo c **no siempre se puede** (falla en 48 de 135 casos donde DJM vale). La descomposición en uniformes es demasiado rígida: el acoplamiento bueno no respeta esa descomposición. Hay que buscar otra ruta para el "si" (candidatas: inducción en max L_i generalizando el plegado del caso {0,1,2}; o la descripción poliedral de exp14 extendida a soportes {0..L}).

## 2026-12-02 (noche) — Prover: Teorema A, H y DJM2 refutadas (intentos 10–19)

### Teorema A (DEMOSTRADO en papel; prueba en `teorema_L2.md`)
**Enunciado.** Sean $X_1,\dots,X_n$ con valores en $\{0,1,2\}$ y pmf no crecientes ($r_i\ge p_i\ge q_i$), y sea $T=\sum_i P(X_i\ge1)$.
- Si $T\le 1$, la suma mínima en orden convexo es la del acoplamiento excluyente.
- Si $T>1$, existe un acoplamiento con $S\in\{\lfloor\mu\rfloor,\lceil\mu\rceil\}$, que es la suma mínima.

En consecuencia, **C3 vale con $L_i\le2$, para todo $n$**. Antes estaba probado sólo $\mu\le2$.

**Idea de la prueba.**
- Los "2" se ponen como cualquier conjunto de Bernoulli $\beta$ con $|\beta|\in\{G,G+1\}$, $G=\lfloor Q\rfloor$.
- Los "1" se reparten por flujo fuera de $\beta$, con $|\pi|\in\{c-2|\beta|,\,c+1-2|\beta|\}$.
- Por Hoffman, el flujo existe si y sólo si valen dos familias de cortes (U) y (L), indexadas por $J\subseteq[n]$.
- Cada corte se cierra con un **certificado puntual**: una combinación convexa de "átomos" que vienen de $r\ge p$, $r\ge 1/3$, $p\ge q$, $c\le\mu<c+1$ y $T>1$.

**Verificación.**
- 9 familias paramétricas, verificadas simbólicamente para todo $G$ (`verifica_lema_P_simbolico.py`).
- Casos sueltos y control general, en exacto para $G\le40$ (`verifica_lema_P.py`).
- LP directo: 755 + 373 casos (`exp33`, `exp36`).

### Refutaciones
- **Conjetura H** (las desigualdades de conteo describen el politopo de patrones): **falsa** con $L=(5,4,3)$, $c=5$. Hay facetas con coeficiente 2, y un contraejemplo exacto en `exp35`. Vale con $L\le4$ en todo lo probado (exp31). Coincide con R6 del radar.
- **DJM2** (prefijo/sufijo alcanza para decrecientes): **falsa** con $n=2$. $X_1\propto(17,11,11,8)$ y $X_2\propto(2,2,1,1)$, $c=2$: falla la banda $P(X_1\ge1)+P(X_2\ge2)\ge1$, que mezcla un nivel intermedio (exp38).

### Conjeturas vigentes
- **DJM3** (reemplaza a DJM2): con pmf decrecientes, $S\in\{c,c+1\}$ es alcanzable si y sólo si valen todas las desigualdades de **intervalos de niveles**. Probada para $n=2$ (vía la banda); 200/200 con $n=3$ y $L\le5$ (exp39).
- **Estructura con $L\le3$** (exp41): cuando la ley de dos puntos no es alcanzable y $T>1$, la mínima vive en tres enteros consecutivos, $\{c,c+1,c+2\}$ (39 casos) o $\{c-1,c,c+1\}$ (8 casos). En los segundos, el dual óptimo usa potenciales de "conteo", como $(x_1-1)_+ + \max(x_2-2,-1) + \min(x_3,1) \le (\Sigma x-2)_+$.

### L = 3 (intentos 22–34): estado
- **Estructura conjeturada (C3 con L ≤ 3), para T > 1:**
  - si μ ≥ 3, dos puntos {c, c+1} (exp49: 198/198);
  - si μ < 3, la mínima existe con S ∈ {1,2,3} y minimiza P(S=3) (conjetura K3, exp51: 213/213). Ahí entran los casos de dos puntos, la ley explícita G_3 y un tercer régimen no explícito (exp50).
- **Demostrado:** si π es Σ-contramonótono y T > 1, entonces S ≥ 1 c.s., para cualquier marginal. Además, el acoplamiento π* que minimiza E S² entre los que alcanzan m_2 es Σ-CM. Con esto K3 se reduce a probar S ≤ 3 para π*.
- **Descartado:**
  - la capa del medio arbitraria (exp44);
  - la reducción al Teorema A por estados, que falla por el déficit en 0 (exp46);
  - "Σ-CM ⇒ mínimo" (exp53) y "Σ-CM ⇒ dos puntos" (exp54).
- **Revisión independiente del Teorema A:** "correcto, con huecos de redacción". Los 6 huecos se cerraron (intento 33).

## K3 por Σ-contramonotonía (intentos 35–41): estado
- **Demostrado** (`lema_sigma_cm.md`):
  - π* (el lexicográfico: E f_2, luego E S²) existe y es Σ-CM.
  - Si T > 1, entonces S ≥ 1.
  - El catálogo de los 9 pares (Lema 5) es exhaustivo.
  - **Lema 6:** si π* tiene un punto con S = 1, entonces S ≤ 3.
  - **Lema 7:** los sub-casos C2 y C7 de S_min = 2.
- **Reducción:** K3 ⇐ Afirmación Z. Con pmf decrecientes en {0..3} y μ ≤ 3, si hay un acoplamiento con S ≥ 2, hay uno con S ∈ {2,3}.
- **Numérico:**
  - MILP sobre marginales libres: GAP(3,2) para n ≤ 4.
  - Z: 1221/1221 casos, también con soporte {0..L} y c ≥ L − 1.
  - GAP: 250/250 instancias con n ≤ 6.
  - Con μ ≥ 3, π*_c es de dos puntos: 196/196.
- **Lo que falta:** las clases C1, C3, C5 y C6 (y justificar a mano el soporte posible de C4 y C8). Necesitan ciclos de 3 o más puntos; los pares y el conteo no alcanzan (exp63).

## K3 cerrada (intentos 44–48)
- **Teorema K3 DEMOSTRADO** (`lema_sigma_cm.md`, Lema 8 y Teorema K3). La prueba es asistida por computadora y vale para todo n.
  - Motor `exp65_prueba_ciclos.py`: abstracción por tipos (especiales más genéricas), reglas R1–R4 (pares, ciclos de 3 y 4 puntos, intercambios neutros) y certificados de Farkas en racionales exactos. En las genéricas sólo usa la monotonía con v = 1, 2, que es lo que lo hace independiente de n.
  - Las 8 clases cierran: 50 nodos, 29 hojas.
- **Controles** (exp66):
  - solidez de R1–R3 en π* reales: 2720 pares probados, 0 fallas;
  - control negativo con monotonía débil: queda abierto, como debe.
- **μ ≥ 3** (exp67): el esquema GAP(3,c) más la cota inferior, a c fijo.
  - c = 3: (B) cierra; (G) cierra 16/19, y quedan abiertas las tres clases con x = 3e_m.
  - c = 4: (G) cierra 30/32.
  - No hay uniformidad en c.

## Revisión de K3 aplicada y μ ∈ [3,4) cerrado (intentos 49–50; 2026-12-02/03)
- Correcciones de la revisión (`revision_K3.md`) aplicadas en `lema_sigma_cm.md`: π̄ en el interior relativo de la cara óptima (cierra la laguna de R3), ε < min, caso s = 0, registro de exp65 regenerado. K3 queda en pie.
- **Teorema C3 con c = 3** (`teorema_c3.md`): pmf no crecientes en {0..3} con μ ∈ [3,4) ⇒ existe un acoplamiento con S ∈ {3,4}, que es el mínimo convexo. Prueba asistida por computadora: 16 + 7 clases con el motor de exp65; las 3 clases con x = 3e_m, con la regla nueva R5 (tipos incompatibles por ciclos de hasta 5 puntos, `exp71_incompatibles.py`), 2646 hojas de Farkas exactas en total entre las tres.
- Pendiente: revisión independiente de R5; c ≥ 4 sigue abierto (no uniforme en c). El apunte se actualiza ahora que la revisión de K3 volvió.

## Revisión de c = 3 aplicada; reducción a c = 4..7; niveles 4–6 (intentos 51–53; 2026-12-03)
- c = 3 revisado (`revision_c3.md`): el teorema se mantiene; correcciones de redacción y de registros aplicadas.
- Teorema R (`reduccion_niveles.md`, en papel): pegando leyes de dos puntos, N_3..N_7 ⇒ N_c para todo c ≥ 3. Con K3, C3 para L = 3 queda reducida a los niveles 4, 5, 6 y 7.
- R5 perezosa (`exp76`, `exp77`) cierra niveles enteros: c = 3 26/26; c = 4 casi completo; c = 5 74/75. La clase difícil se repite: x = 3e_1+e_2, y = 3e_3+3e_4 (|T| = 112).

## Revisión de la reducción aplicada; c = 4 y c = 5 completos (intento 55; 2026-12-03)
- Correcciones de `revision_niveles.md` aplicadas en `reduccion_niveles.md`: Lema 2 con {⌊μ⌋, ⌊μ⌋+1}, el cálculo de las marginales, y la observación de que μ ≥ 3 implica T > 1. El estado dice ahora explícitamente que C3 (L = 3) queda REDUCIDA a N_4..N_7, no probada.
- `hay_mejora` acelerada de forma equivalente (`exp80_rapido.py`): memo más estados ordenados por simetría. Unas 100 veces más rápido; registros idénticos a los de la versión original en un control de c = 3.
- **c = 4: 47/47** (G20: 23 161 hojas Farkas exacto). **c = 5: 75/75** (B17: 20 179 hojas Farkas exacto). Registros comprimidos con sha256.
- c = 6 y c = 7 en curso (ver intento 55 y la actualización de abajo).
- **Actualización (intento 56).** Con la elección del incompatible por peso primal (`exp83_peso.py`) cierran las clases que faltaban y los niveles c = 3..7 enteros, con un solo método: 26, 47, 75, 116 y 172 clases, todas las hojas Farkas exacto. Re-verificado con la `hay_mejora` original (`exp84`). C3 para L = 3 queda **verificada por computadora** (`teorema_L3.md`, `teorema_niveles.md`); los niveles 4–7 **todavía sin revisión independiente**. Desde ahora no corro más búsquedas: la CPU queda para los revisores.
- **Revisión de c = 4, 5** (`revision_niveles_4_5.md`, ee1d768): **aceptados como demostrados, asistidos por computadora**. Las observaciones de redacción están aplicadas en `teorema_niveles.md` y `teorema_L3.md` (426ea7c). c = 6, 7 siguen en revisión.
- **Revisión de c = 6, 7** (`revision_niveles_6_7.md`, 89af55f): aceptados. **Teorema L3 (C3 con soporte {0..3}) demostrado**, asistido por computadora: K3, los niveles 3–7 y el Teorema R tienen revisión independiente (chequeos con asistencia de IA). Siguen abiertos L ≥ 4, C1 y C2.

## D_L y K_L (intentos 60–62; 2026-12-03)
- **D_L** (`DL.md`): μ ≥ L ⇒ suma de dos puntos. Reducción a vértices y pares más una verificación finita exacta. **Revisado para L = 2..5** (`revision_DL.md`, chequeo independiente asistido por IA). L = 6, 7 verificados, sin revisión independiente. Es una segunda prueba de la parte μ ≥ 3 del Teorema L3. Para C3 con L = 4, 5 faltan K4 y K5.
- A mano (`hacia_DL_y_KL.md`): fusión de Pólya, partición en grupos de igual suma y reducción de (A1) al lema del triángulo, todo probado. Siguen abiertos el triángulo y (A2).
- K_L: formulación convexa por celdas y conjetura Φ (fórmula de particiones para φ_k), sin fallas para pmf no crecientes y con fallas para pmf cualesquiera.
- Teorema L3, README y apunte actualizados con D_3 como segunda prueba; el apunte compila.
- **Intento 63.** Φ refutada, con contraejemplos exactos; Φ′ y Φ″ también, por ascenso adversario. Los barridos al azar engañaban. K_L es la versión en el retículo de Jakobsons–Han–Wang 2016; ruta JHW discreta. El triángulo ya es conocido (Perchet–Rigollet–Le Gouic 2024, Prop. 15) y lo toma otro probador.
- **Intento 64 (integración de (T)).** Con la prueba propia de (T) aceptada (`revision_triangulo_prueba.md`, de35131), (A1) de D_L vale para todo L. Estado: D_L para todo L ⟸ (A2-3) y (A2-4*). Actualizados `DL.md`, `teorema_L3.md`, `README.md`.
- **Intentos 65–66 (ruta JHW discreta, `JHW_discreto.md`).** Cota de cuantiles en el retículo, ψ_k ≤ φ_k [D], y su caso de igualdad, que es la cola de JHW [D]. ψ_k = φ_k para pmf no crecientes en 650 familias y en los contraejemplos a Φ [C, N]; falla con pmf cualesquiera. Las mínimas tienen la forma cola + cuerpo en cuantiles (245/245); en valores no (8 fallas). El cuerpo está por debajo del umbral de D_L, así que no es (A2). Convexidad por celdas con ψ afín [D], sin implementar. K3: sin segunda prueba corta todavía (falta una reducción en n).
- **Intento 67.** Ψ con n = 2 demostrada (Teorema 3 de `JHW_discreto.md`: F^{-1} es el piso de una convexa, así que g no tiene jorobas de altura ≥ 2 y el contramonótono tiene cola JHW). Chequeo exacto exhaustivo sin brechas (exp95). Traspaso de (1) celdas, (2) n = 3 y (3) (B_t) autónomo en INTENTOS 67.
