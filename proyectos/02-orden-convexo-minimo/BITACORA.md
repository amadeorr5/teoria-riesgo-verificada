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
