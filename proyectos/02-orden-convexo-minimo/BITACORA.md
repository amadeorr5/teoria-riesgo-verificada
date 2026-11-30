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
