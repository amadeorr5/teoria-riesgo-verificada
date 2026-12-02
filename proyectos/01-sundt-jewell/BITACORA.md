# Bitácora de investigación — 01 Sundt–Jewell

Registro técnico del proyecto: fuentes, veredictos, intentos fallidos. La bitácora diaria general está en `/bitacora/`.

---

## 2026-11-30 — Fase 1: estado del arte (`investigacion-frontera`)

### Enunciado preciso (propuesto)

Sea $(p_n)_{n\ge 0}$ con $p_n \ge 0$, $\sum_n p_n = 1$ y $p_n = (a + b/n)\,p_{n-1}$ para todo $n \ge 1$, con $a, b \in \mathbb{R}$. Entonces vale exactamente uno de estos casos:

| Caso | Parámetros | Ley |
|---|---|---|
| D | $a + b = 0$ | degenerada en 0 |
| P | $a = 0,\ b > 0$ | Poisson($\lambda = b$) |
| NB | $0 < a < 1,\ a + b > 0$ | binomial negativa, $r = (a+b)/a$, $p_0 = (1-a)^r$ |
| B | $a < 0,\ b = -a(m+1)$, $m \ge 1$ | binomial($m$, $q = -a/(1-a)$) |

Además, ningún otro par $(a, b)$ admite una distribución.

**Correcciones al enunciado original:**
1. *"Exactamente una"* falla si $m$ puede ser 0: con $m = 0$ queda $b = -a$, o sea $a + b = 0$, y la binomial(0) es la degenerada. Hay que pedir $m \ge 1$ en B o dejar de afirmar exclusividad. En Lean conviene una disyunción de los cuatro casos y probar la exclusividad aparte, si hace falta.
2. **Paso 5 del plan con $a = 1$:** el cociente tiende a 1 y el criterio del cociente no decide. Con $a = 1$ y $b > -1$, $p_n \asymp n^{b}$ y la serie diverge. Hace falta otro argumento: comparación con $\prod (1 + b/k)$ de tipo Raabe o Gamma. Un camino más simple: para $a \ge 1$ y $a + b > 0$ todos los factores son positivos y $p_n \ge p_0 \prod_{k\le n}(1 + b/k)$. Hay que acotar ese producto por debajo con $c\,n^{b}$ cuando $b > -1$. Es la trampa principal de la formalización.
3. **Diagnóstico gráfico:** $n\,p_n/p_{n-1} = a n + b$. La **pendiente estima $a$ y la ordenada al origen estima $b$**, no al revés.

**Sinónimos para buscar:** clase (a,b,0), clase de Panjer, familia de Katz (Katz 1965), Poisson-type family, Panjer class of order 0, Sundt–Jewell class, recursión de Panjer.

### Barrido de formalizaciones (30/11/2026)

| Fuente | Qué revisé | Resultado | Nivel |
|---|---|---|---|
| **Mathlib** (commit `e5c22707`, 30/11/2026, Lean v4.37.0-rc1) | `Probability/Distributions/*`, `RingTheory/Binomial`, `Analysis/Analytic/Binomial`, `SpecificLimits` | Hay Poisson (`poissonMeasure`), binomial (`PMF.binomial`, `binomial` como medida), geométrica, `Ring.choose` (binomial generalizado, con instancia `BinomialRing` para módulos sobre ℚ≥0, así que sirve en ℝ), serie binomial real `one_div_one_sub_rpow_hasFPowerSeriesOnBall_zero`, `hasSum_choose_mul_geometric_of_norm_lt_one` y el criterio del cociente (`summable_of_ratio_test_tendsto_lt_one`, `not_summable_of_ratio_test_tendsto_gt_one`). **No hay binomial negativa, ni clase (a,b,0), ni Panjer.** | A (lo que existe) |
| **actlib** (`bjoernkjoshanssen/actlib`, commit `39a01c53`, 25/11/2026, Lean v4.33.0) | Árbol completo, grep, PRs (2) e issues | Cubre Cramér–Lundberg, Tweedie, Laplace, GEV, GPD, interés y Redington. **Nada de Panjer ni (a,b,0).** Acepta PRs; el #2 (Pareto) sigue abierto. | A |
| **formal-mathfin** (`formal-applied-math/formal-mathfin`, commit `f8477b53`, 28/11/2026, 872 archivos, Lean v4.35.0) | grep completo | Tiene la mezcla Poisson–Gamma, que da la PGF de la binomial negativa (`integral_integral_pow_poissonMeasure_gammaMeasure_eq_negBinomial`), la recursión stop-loss en retícula (`StopLossGap.lean`), Cramér–Lundberg, Lundberg, Bühlmann, chain ladder, y **cotas de VaR con dependencia desconocida** (`DependenceUncertainty.lean`, `CompleteMixability.lean`, `WorstCaseRisk.lean`). **No tiene la caracterización (a,b,0) ni la recursión de Panjer.** | A |
| **GitHub, búsqueda de código Lean** "Panjer", "Sundt" | `gh search code` | Solo menciones a Klugman–Panjer–Willmot en referencias de formal-mathfin y de su espejo LeanPool. | — |
| **Rocq: coq-actuary** (`Yosuke-Ito-345/Actuary`) | `theories/` | Interés, tablas de vida, primas y reservas. Nada de distribuciones de conteo. | A |
| **Isabelle: HOL-Probability** (`Probability_Mass_Function.thy`, espejo en GitHub) | definiciones | `poisson_pmf`, `binomial_pmf`, `geometric_pmf`, `neg_binomial_pmf` (solo $r \in \mathbb{N}$). Sin (a,b,0). | A |
| **Isabelle: AFP** `Actuarial_Mathematics` (Ito) | resumen | Interés, modelo de supervivencia y tabla de vida. Nada de conteo. La búsqueda de "Panjer" o "Sundt" en el índice de temas da 0. | A |
| **Zulip de Lean** | búsqueda web | Hilo de 2024, "negative binomial distribution" en "Is there code for X?": sin formalización terminada. No hay nada de Panjer. | — |

### Literatura matemática

- Sundt & Jewell (1981): caracterización de orden 0. Nivel B. Visto solo por citas secundarias. *[VERIFICAR datos bibliográficos exactos: ASTIN Bulletin 12(1)?]*
- Katz (1965), "Unified treatment of a broad class of discrete probability distributions", en *Classical and Contagious Discrete Distributions*, Pergamon, pp. 175–182. Es la misma familia en estadística, anterior a Sundt–Jewell. Nivel B. Citado vía Wikipedia y Pestana–Velosa (REVSTAT).
- Willmot (1988): clase (a,b,1). Hess, Liewald & Schmidt (2002, ASTIN Bulletin 32(2)): orden k general. Nivel B, por citas.
- Sundt (1992): clase generalizada $R_k$. Panjer & Wang: aspectos computacionales. Nivel B.
- Tzaninis & Bozikas (2024), arXiv:2406.17726: Panjer mixto y reparametrización de Panjer(a,b;k). Nivel C.
- Gathy & Lefèvre: familia de Katz lagrangiana. Nivel B. *[VERIFICAR año]*

### Veredicto de novedad

- **Matemática: RESUELTO.** Katz (1965) en estadística; Sundt & Jewell (1981) en actuarial; órdenes 1 y k por Willmot (1988) y Hess et al. (2002).
- **Formalización: no encontrada en Lean, Rocq ni Isabelle** al 30/11/2026, tras revisar Mathlib, actlib, formal-mathfin, la búsqueda de código de GitHub, coq-actuary, HOL-Probability y el AFP. Formalizarla es un aporte legítimo y nuevo. Mathlib tampoco tiene la binomial negativa con $r$ real, que sería un subproducto aportable.

### Puentes

| Estructura | Área | Herramienta | ¿Se usó en formalización? |
|---|---|---|---|
| Cociente de términos racional de grado 1 en $n$ | Series hipergeométricas (combinatoria analítica) | $P(s) = {}_1F_0$: la PGF cumple $(1 - a s)P'(s) = (a+b)P(s)$, así que $P(s) = (1 - a s)^{-(a+b)/a}$. Mathlib tiene `ordinaryHypergeometricSeries` y `binomialSeries_eq_ordinaryHypergeometricSeries`. | No. Es una prueba alternativa vía PGF y EDO. |
| Recursión lineal de primer orden | Ecuaciones en diferencias | Fórmula cerrada por producto, inducción | Sí (plan en papel, paso 1) |
| Sumabilidad con cociente → 1 | Análisis (Raabe, Gauss) | Comparación con $n^{b}$ vía Gamma o producto | No. Es el punto difícil del caso $a = 1$. |
| Familia de Katz | Estadística | Misma clase, otro nombre | — |

### Candidatos de aporte (de más factible a más ambicioso)

1. **Formalizar Sundt–Jewell (a,b,0)** en Lean 4 + Mathlib. Primer paso: el archivo con `sorry` (Fase 3).
2. **Definir la binomial negativa con $r > 0$ real** como `PMF ℕ`, con su suma por la serie binomial. Sirve como PR a Mathlib o actlib.
3. **Recursión de Panjer** para el agregado compuesto. Encadena con `StopLossGap` de formal-mathfin.
4. **Clase (a,b,1)** (Willmot 1988): incluye la ETNB con $r \in (-1, 0)$ y la logarítmica. No está formalizada.
5. **Orden k** (Hess et al. 2002).

### Qué no pude verificar

- Los PDF originales de Sundt & Jewell (1981) y de Willmot (1988): solo vi citas.
- El AFP completo: revisé el índice y la entrada actuarial, no las más de 900 entradas.
- Si hay trabajo en curso en el Zulip de 2026 que no esté indexado.

### Aviso para el plan de mediano plazo

formal-mathfin ya formalizó **cotas duales de VaR con dependencia desconocida** (Embrechts–Puccetti, Puccetti–Rüschendorf) y **mezclabilidad completa**. Antes de encarar ese tema hay que leer lo que tienen y buscar el hueco, no empezar de cero.

### Intentos fallidos

- (ninguno todavía)

---

## 2026-11-30 — Fase 2: ilustración con datos (`extraccion-de-datos` → `limpieza-de-datos` → `diseno-de-modelo`)

- **Dataset:** freMTPL2freq, CASdatasets 1.2-1, blob `d4c70038`, 677.991 pólizas. Ficha en `datos/data/raw/freMTPL2freq.FUENTE.md`.
- **Limpieza** (`datos/data/clean/DECISIONES.md`):
  - muestra principal: pólizas con exposición en [0,99; 1,01] años, 170.179 pólizas;
  - 1 póliza con 5 siniestros marcada como sospechosa;
  - tabla de frecuencias: $N = (161245, 8522, 400, 11, 0, 1)$.
- **Especificación:** `datos/ESPECIFICACION.md`. Los criterios se fijaron antes de ajustar.
- **Resultado, muestra principal:**
  - **Diagnóstico** $k\hat p_k/\hat p_{k-1}$ en $k = 1, 2, 3$: 0,0529, 0,0939 y 0,0825. Por mínimos cuadrados ponderados, $\hat a = 0{,}038$ (IC 95 % bootstrap 0,028 a 0,046) y $\hat b = 0{,}015$ (0,007 a 0,025).
  - **Binomial negativa por máxima verosimilitud:** $a = 0{,}038$, $b = 0{,}015$, $r = 1{,}38$, $\beta = 0{,}040$. IC bootstrap de $a$: 0,030 a 0,047.
  - **Poisson contra binomial negativa:** LR = 107,4, p ≈ 2e-25 con $\bar\chi^2$. Pearson: Poisson $\chi^2 = 125{,}7$ (p ≈ 5e-28); binomial negativa $\chi^2 = 2{,}06$ con 1 gl (p = 0,15).
  - **Binomial:** la máxima verosimilitud empuja $m$ al borde de la búsqueda (399) con $q \to 0$, o sea al límite Poisson. No hay evidencia de $a < 0$.
  - **Conclusión:** el dato sugiere **binomial negativa**, con $a$ claramente en $(0, 1)$, cerca de 0: sobredispersión moderada, varianza/media ≈ $1 + \beta$ ≈ 1,04. **Es una ley marginal de cartera**: la sobredispersión es compatible con heterogeneidad Poisson–Gamma entre pólizas.
- **Sensibilidad:**
  - Sin la póliza sospechosa, o con exposición exactamente 1: $a$ entre 0,036 y 0,038. Misma conclusión.
  - **Con todas las pólizas (exposición mezclada):** $a = 0{,}077$ y $b = -0{,}041$, es decir $r = 0{,}47$. La sobredispersión se duplica. Es justo el sesgo que R1 evita: el resultado cambia, y por eso la regla importa.
- **Parametrización:** quedó verificado que la **pendiente es $a$ y la ordenada es $b$**. El enunciado original del pedido decía lo contrario.
- **Figura:** `datos/figuras/diagnostico_ab0.pdf`. El punto $k = 3$ cae bajo la recta, pero su IC (0,03 a 0,13) la contiene.

## 2026-11-30 — Fase 3: esqueleto Lean (`lean-formalizacion`)

- **Entorno:**
  - elan 4.5.0;
  - Lean `v4.36.0`;
  - Mathlib `v4.36.0`, commit `fc4f59e5`;
  - caché de 9117 archivos.
  - `import Mathlib` completo tarda unos 2,5 min por compilación; conviene acotar los imports más adelante.
- `RiesgoVerificado/SundtJewell.lean`: **compila con 14 `sorry`, sin errores.**
- **Tropiezos:**
  - Un campo `rec` dentro de la `structure` choca con el recursor automático `IsAB0.rec`; se renombró a `recur`.
  - `λ'` no es un identificador válido; se usa `lam`.
- **Detenido en el punto de control:** falta la confirmación de enunciados por parte de Amadeo.

## 2026-11-30 — Fase 3: demostraciones (`lean-formalizacion`)

Amadeo confirmó los enunciados del punto de control.

**Demostrado** (`#print axioms`: solo `propext`, `Classical.choice`, `Quot.sound`):
- `closed_form` (lema 1): inducción + `prod_range_succ`.
- `p_zero_pos` (lema 0): si `p 0 = 0`, la sucesión es nula y `HasSum 0 1` contradice `hasSum_zero`.
- `not_add_neg` (lema 2): `p 1 = (a+b) p 0` con `p 0 > 0`.
- `degenerate_of_add_eq_zero` (lema 3): `p (n+1) = 0` por inducción, y `hasSum_single` da `p 0 = 1`.
- `poisson_of_a_eq_zero` (lema 4):
  - `∏ b/(k+1) = b^n/n!`;
  - serie de la exponencial vía `Real.exp_eq_exp_ℝ` + `NormedSpace.expSeries_div_hasSum_exp`;
  - `p 0 = e^{-b}`.
- `binomial_of_a_neg` (lema 6):
  - el primer factor no positivo existe (arquimediano) y es el `K` de `Nat.find`;
  - si fuera negativo, `p (K+1) < 0`, así que es cero;
  - eso da `b = -a(K+1)`;
  - cada factor es `(-a)(K-j)/(j+1)`, y por el lema auxiliar `prod_sub_div_eq_choose` el producto es `(-a)^n C(K,n)`;
  - la suma es finita, y con el binomio de Newton `p 0 = (1-a)^{-K}`.
- `sundt_jewell`: ensamblado por casos sobre el signo de `a + b` y de `a`. Compila, pero **depende de 5a y 5b** (`sorryAx`).
- `cases_exclusive`, `isAB0_degenerate`, `isAB0_poisson`.

**Queda en `sorry`:** `not_one_le_a` (5a), `negBinomial_of_a_pos` (5b), `isAB0_negBinomial`, `isAB0_binomial`.

**Plan para lo que falta:**
- **5b:**
  - factor `a(r+k)/(k+1)` con `r = (a+b)/a`, así que `p n = p 0 a^n (r)_n / n!` (Pochhammer ascendente);
  - falta la serie binomial real `∑ (r)_n/n! xⁿ = (1-x)^{-r}` para `|x| < 1`. Candidato en Mathlib: `one_div_one_sub_rpow_hasFPowerSeriesOnBall_zero` (`Mathlib/Analysis/Analytic/Binomial.lean`). Hay que traducir sus coeficientes a Pochhammer.
- **5a:**
  - `a > 1`: criterio del cociente (`not_summable_of_ratio_test_tendsto_gt_one`).
  - `a = 1`, `b > -1`: todos los factores son positivos y `p n ≥ p 0 ∏(1 + b/(k+1))`.
    - Si `b ≥ 0`, el producto es ≥ 1 y `p n` no tiende a 0.
    - Si `-1 < b < 0`, hay que acotar `∏(1 + b/(k+1)) ≥ c/(n+1)`, que diverge al sumar. Idea: `(1 + b/(k+1)) ≥ (k+1+b)/(k+1)` y comparar con la armónica, o usar `1 + x ≥ e^{x/(1+x)}`.
- **Recíprocos:** cuentas directas con `Nat.choose_succ_right_eq` y `ascPochhammer_succ_eval`.

**Herramientas nuevas usadas:** `Nat.find` (el mínimo natural que cumple algo), `convert … using 1` (igualar objetivo y término salvo un nivel de diferencias), `hasSum_sum_of_ne_finset_zero` (serie con soporte finito), `field_simp` (saca denominadores), `nlinarith`, `positivity`, `push_cast`.

## 2026-11-30 — Fase 3 cerrada: teorema completo

**`sundt_jewell` demostrado sin `sorry`.** `#print axioms` da `[propext, Classical.choice, Quot.sound]`; `lake build` limpio. Los enunciados no cambiaron respecto del punto de control: solo se reemplazaron los `sorry`, y en dos recíprocos `:= by` pasó a `where`.

- **5a** (`not_one_le_a`):
  - en lugar del criterio del cociente se usa una cota que cubre también $a = 1$: $a + b/(k+1) > k/(k+1)$, porque $a(k+1) + b - k = (a-1)k + (a+b) > 0$;
  - por telescopio, $p_{n+1} \ge p_0(a+b)/(n+1)$, y la armónica no es sumable (`Real.not_summable_one_div_natCast`);
  - es más simple que el plan en papel, que separaba $a > 1$ de $a = 1$.
- **5b** (`negBinomial_of_a_pos`):
  - el factor es $a(r+k)/(k+1)$, así que $p_n = p_0 a^n (r)_n/n!$;
  - la suma usa `Real.one_div_one_sub_rpow_hasFPowerSeriesOnBall_zero`, cuyos coeficientes son `Ring.choose (r+n-1) n`;
  - el puente con Pochhammer es `Ring.multichoose_eq` + `factorial_nsmul_multichoose_eq_ascPochhammer`.
- **Recíprocos** de la binomial negativa y de la binomial, con cuentas directas.
- **Tropiezos:**
  - `ascPochhammer_succ_eval` y `ascPochhammer_pos` están en la raíz, no en `Polynomial.`;
  - `set C := …` no sobrevive a `rw [hC]`, así que el paso se cerró con `nlinarith`.
- **Subproductos aportables:**
  - `hasSum_negBinomial_series`: serie binomial real en forma de Pochhammer;
  - `negBinomial` con $r$ real y su `IsAB0`, que sirven de base para la Etapa 2 (PR a Mathlib).

## 2026-11-30 — Fase 4: nota técnica (`redaccion-de-papers`)

- `nota/sundt_jewell_lean.tex` y `nota/referencias.bib`, en inglés.
- **No está compilada:** esta máquina no tiene LaTeX. La instalación de MiKTeX que usaron los papers de lluvia está en otro perfil.
- **Referencias verificadas con búsqueda:** Panjer (1981), Sundt & Jewell (1981), Willmot (1988) (hay discrepancia de páginas entre fuentes), Self & Liang (1987).
- **Con `[VERIFICAR]`:**
  - Katz (1965): solo lo vi en fuentes secundarias;
  - Hess et al. (2002): última página e iniciales;
  - Mathlib (CPP 2020): datos del congreso;
  - Tzaninis & Bozikas: nombres de pila;
  - la política de IA del destino.
- **Destinos candidatos**, todos a verificar en el sitio de cada uno:
  1. PR a actlib (acepta PRs, es actuarial y tiene autor contactable).
  2. *Annals of Formalized Mathematics*, para formalizaciones de resultados conocidos.
  3. Charla en la ARC 2027.
  4. Anuncio en el Zulip de Lean.

## 2026-11-30 — Nota compilada y destinos

- Se instaló MiKTeX 25.12 con winget, para el usuario, con instalación automática de paquetes.
- `nota/sundt_jewell_lean.pdf`: 6 páginas, sin errores, sin referencias ni citas sin resolver y sin líneas desbordadas.
- Se agregó la figura en inglés (`datos/scripts/04_figura_en.py`); no recalcula nada, solo lee los resultados guardados.
- Destinos investigados en `DESTINOS.md`. **Hallazgo:** *Annals of Formalized Mathematics* excluye las formalizaciones de resultados conocidos que no aportan nada nuevo, así que la nota como está no entra.

## 2026-11-30 — Envío al European Actuarial Journal

- **Enviada como *Letter*:** manuscrito **EUAJ-S-26-00253**, vía Editorial Manager. Va solo el PDF de 5 páginas; las fuentes LaTeX se entregan en la revisión.
- **Problema en el envío:** al subir el `.tex`, el sistema compiló su propia versión, sin BibTeX, con referencias rotas ("??"). Esa versión quedó asociada al PDF aunque después se borró el `.tex`. La solución fue subir el PDF con otro nombre y sin fuentes. **Lección para próximos envíos a Editorial Manager:** en la primera ronda subir solo el PDF.
- **Corrección posterior al envío** (se incorpora en la revisión): la observación sobre `tsum` en la Remark 2 era imprecisa. En Mathlib, `∑' p = 1` implica que la serie es sumable, porque una serie no sumable vale 0. Así que es equivalente a `HasSum p 1`, pero solo por esa convención. El repo ya tiene la versión corregida.
- **Apunte de estudio** en `apunte/apunte_sundt_jewell.pdf`: 12 páginas, 7 figuras y 5 libros verificados.

## 2026-12-02 — Manuscrito devuelto por la EAJ

- El número real del manuscrito es **EUAJ-D-26-00211**; el EUAJ-S-26-00253 anotado arriba no es el que usa la revista.
- El 01/12 la oficina editorial devolvió el envío porque faltaba el mail del autor de correspondencia.
- Se agregó la línea "Corresponding author" debajo del ORCID. Sigue en 5 páginas y ya incluye la corrección de `tsum`.
- 02/12: PDF reemplazado y aprobado en Editorial Manager; quedó en "Being Processed". El PDF que armó EM se revisó y está bien (5 páginas más la portada, con el mail y sin referencias rotas).
