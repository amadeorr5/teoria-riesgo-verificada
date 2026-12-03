# Revisión independiente — Proyecto 31 (KLW, pregunta 4)

**Fecha:** 2026-12-03. **Objeto:** commit 0aa2cf6 (`README.md`, `INTENTOS.md`, `experimentos/exp01–exp05`, `lean/KLWPregunta4.lean`).
**Quién:** revisión asistida por IA, hecha por un agente de IA independiente que no participó en la prueba. El trabajo es de Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605).
**Material propio:**
- `experimentos/revision.py` y su salida `experimentos/revision_salida.txt`.
- `experimentos/revision_lean_extra.lean`, una copia del archivo Lean con chequeos agregados, y su salida `experimentos/revision_lean_salida.txt`.

No se modificó ningún archivo existente.

## Veredicto

**Se acepta.** La respuesta negativa a la pregunta 4 es correcta, y la pregunta está bien leída. Las ocho filas de la tabla se reprodujeron con certificados exactos, primal y dual, sobre una formulación distinta de la del autor. La caracterización para n = 3 es correcta. El archivo Lean compila, usa sólo los axiomas estándar y es fiel al enunciado.

Hay un único error, de cita y menor: el README llama "Proposición 1" a `prop:r1-1`, pero en el arXiv v4 es la **Proposición 5**.

| # | Afirmación | Veredicto |
|---|---|---|
| 1 | Lectura de la pregunta y del problema (eq:mu_uncertainty1) | Correcta. Error menor: `prop:r1-1` es la Proposición 5, no la 1 |
| 2 | Ocho filas de la tabla (óptimo y mejor JM) | Las 8 coinciden, con certificados racionales primal y dual (16/16 LPs) |
| 3 | Control f = x² contra el Teorema 4 | Correcto: brecha 0 en 6 casos; valor teórico igual al del LP |
| 4 | Caracterización n = 3, U{0,1,2}, k = 2 | Correcta: prueba completa (suficiencia por rayos, necesidad por w*) |
| 5 | `lean/KLWPregunta4.lean` | Compila. Axiomas: propext, Classical.choice, Quot.sound. Es fiel |
| 6 | Novedad | No encontré ninguna resolución previa |

## 1. Enunciado (fuente: e-print arXiv:2204.11438v4, `JM_final.tex`, 03/01/2024)

**Pregunta 4 (§6, línea 2019 del TeX).** El texto del README coincide letra por letra con el TeX: "Assuming homogeneous marginals, does an exchangeable joint mix solve problem \eqref{eq:mu_uncertainty1} for a general convex cost function $f$? …".

**El problema (eq:mu_uncertainty1), líneas 952–958.** Es "to minimize sup_{μ∈M} C_μ^f(X_1,…,X_n) subject to X_i ~ F_i":
- Se minimiza sobre **todos** los acoplamientos con esas marginales.
- C_μ^f = Σ_K E f(S_K) μ(K), con S_∅ = 0.
- M es un conjunto arbitrario de probabilidades sobre 2^[n].

El paper destaca dos casos (eq:uncertainty_f y eq:uncertainty2_f), y los contraejemplos usan esos dos:
- M = todas las probabilidades, que da max_K E f(S_K);
- M soportado en {|K| = k}, que da max_{|K|=k} E f(S_K).

**Teorema 4 (`prop:average:var`, línea 1146).** Es el cuarto `theorem` del TeX: los anteriores están en las líneas 624, 788 y 837. Hipótesis: F n-completamente mixable con varianza finita y M simétrico. Conclusión: toda JM NCD con correlación P_n* minimiza el problema con f = x². La pregunta lo extiende a f convexa general.

**Hipótesis implícitas.** Las tres se cumplen en todos los ejemplos:
- **Marginales homogéneas.** Todos los ejemplos tienen F_i = F.
- **F n-CM.** Hace falta para que exista una JM. En todos los casos el LP restringido a Σx = n·media es factible, con soporte explícito. Para n = 3 y U{0,1,2} se agregó en Lean una JM explícita (`jm0`), así que la hipótesis de `jm_valor` no es vacía.
- **Finitud y dominio.** Varianza finita: todos los soportes son finitos. f es convexa en ℝ en todos los casos: (x−t)₊, |x|, r^x, sumas de convexas. M es simétrico en los dos casos usados.

La pregunta no pide nada más: ni f creciente, ni media 0, ni NCD.

**Proposición `prop:r1-1` (línea 987).**
- Lo que dice: con M simétrico, para toda JM X hay una JM intercambiable NCD, con correlación P_n*, que no es peor, para toda f medible. Por lo tanto, "alguna JM intercambiable es óptima" ⟺ "alguna JM es óptima", y comparar el óptimo con la mejor JM a secas es legítimo.
- **Error de numeración.** En el arXiv v4 es la **Proposición 5**: antes están `prop:r1-G-1` (l. 577), `prop:non:exchangeable:to:exchangeable:nod` (l. 685), `prop:necessary` (l. 721) y `prop:mixture` (l. 861), ninguna dentro de un bloque `comment`. El README y la consigna la llaman "Proposición 1". Hay que corregirlo, o citarla por el label. La numeración de la versión de MOR puede ser otra.

**Teorema 5 (`th:opt`, línea 1209).** Es el de unicidad, con media 0. El README lo describe bien y lo distingue del Teorema 4.

## 2. Tabla: LPs exactos propios (`revision.py`, parte T)

**Formulación, distinta de exp05.**

| | exp05 (autor) | revisión |
|---|---|---|
| Grilla | órbitas | {soporte}^n completa |
| Simetría | impuesta | no impuesta: una marginal por coordenada |
| Restricciones de M | una por cardinal k | una por cada subconjunto K de M |

Con M = todo se incluyen los 2^n subconjuntos, también K = ∅.
- **Primal:** min t s.a. E_w f(S_K) ≤ t.
- **Dual:** potenciales φ_i, uno por coordenada, y pesos λ_K ≥ 0 con Σλ = 1, sujetos a Σ_i φ_i(x_i) ≤ Σ_K λ_K f(S_K(x)) en toda la grilla. Para "mejor JM" se restringe a Σx = n·media.

HiGHS sólo propone el soporte o el conjunto activo. La solución exacta sale de una eliminación gaussiana propia en `Fraction`, y se verifica en racionales: w ≥ 0, marginales exactas, holgura dual ≥ 0 en todos los puntos, V_P = V_D.

| n | F | M | f | óptimo | mejor JM | brecha |
|---|---|---|---|---|---|---|
| 3 | U{0,1,2} | \|K\|=2 | (x−2)₊ | 2/9 | 1/3 | 1/9 |
| 3 | U{0,1,2} | \|K\|=2 | (x−2)₊ + x²/4 | 13/9 | 3/2 | 1/18 |
| 4 | U{0,…,3} | \|K\|=2 | (x−2)₊ | 13/12 | 10/9 | 1/36 |
| 4 | U{0,…,3} | \|K\|=3 | 3^x | 531/2 | 270 | 9/2 |
| 3 | U{−2,…,2} | \|K\|=2 | 2^x | 179/120 | 31/20 | 7/120 |
| 3 | U{−2,…,2} | \|K\|=2 | 3^x | 307/135 | 121/45 | 56/135 |
| 3 | U{−1,0,2} | todo 2^[n] | \|x\| | 10/9 | 4/3 | 2/9 |
| 4 | U{±1/2, ±3/2} | todo 2^[n] | (x−3/2)₊ | 1/14 | 1/12 | 1/84 |

- Las 16 resoluciones (8 casos, cada uno con el óptimo y la mejor JM) quedaron certificadas, y los 8 pares coinciden con la tabla del README.
- **Nota.** Con M = {|K| = k}, en el problema sin restricciones el dual óptimo sale con λ uniforme sobre los K. Con M = todo 2^[n] y n = 4, sale con λ = 1/7 en cada par y 1/7 en [n], igual que el λ = (0, 6/7, 0, 1/7) de exp05. Para las JM, λ no es simétrico, lo cual es esperable: la JM óptima no tiene por qué ser intercambiable.

## 3. Control f = x² (partes Q y Q2)

| Caso | Valor (óptimo = mejor JM) |
|---|---|
| U{0,1,2}, k = 2 | 14/3 |
| U{0,…,3}, k = 2 | 32/3 |
| U{0,…,3}, k = 3 | 43/2 |
| U{−2,…,2}, k = 2 | 2 |
| U{−1,0,2}, M = todo | 2 |
| U{±1/2, ±3/2}, M = todo | 5/3 |

- En los seis casos la brecha es 0 y está certificada.
- Además, los valores coinciden con la fórmula de una JM con correlación común −1/(n−1): E S_K² = k²μ² + kσ²(1 − (k−1)/(n−1)). Es lo que predice el Teorema 4.
- Funciona como control negativo: con el mismo código y la misma tolerancia, la brecha desaparece exactamente donde el paper dice que debe desaparecer.

## 4. Caracterización n = 3, F = U{0,1,2}, k = 2 (parte C)

En {0,…,4}, f = afín + d₁(x−1)₊ + d₂(x−2)₊ + d₃(x−3)₊, con d_j = Δ²f(j) ≥ 0. La parte afín es constante entre acoplamientos. La afirmación del README es: una JM es óptima ⟺ d₂ ≤ d₁ + d₃.

**Prueba (la verifiqué y es completa).**
- **Valor de las JM.** En toda JM, X_i + X_j = 3 − X_l ~ U{1,2,3}, así que todas valen J(d) = d₁ + d₂/3.
- **Estructura de la brecha.** opt(d) es un mínimo de funciones lineales, luego cóncavo y homogéneo. Por lo tanto la brecha g = J − opt es convexa, homogénea y ≥ 0.
- **Suficiencia.** Los rayos extremos del cono {d ≥ 0, d₂ ≤ d₁ + d₃} son (1,0,0), (1,1,0), (0,1,1) y (0,0,1). En los cuatro la brecha es 0, certificada en exacto. Por sublinealidad, g = 0 en todo el cono.
- **Necesidad.** Bajo w*, E(X₀+X₁−j)₊ = 10/9, 2/9 y 1/9 para j = 1, 2, 3, recalculado en exacto. Entonces J(d) − valor(w*) = (d₂ − d₁ − d₃)/9 > 0 cuando d₂ > d₁ + d₃.
- **Prueba al azar.** Con 60 vectores d racionales, 60/60 cumplen [brecha 0 ⟺ d₂ ≤ d₁ + d₃], con certificados exactos.

El README dice que, de los 18 vértices, "la única desigualdad no redundante viene del acoplamiento de arriba". Es consistente con lo anterior, aunque la prueba de arriba no necesita enumerar vértices.

## 5. Lean (`lean/KLWPregunta4.lean`)

**Compilación.** `lake env lean` sobre una copia en el scratchpad compila sin errores ni advertencias. `#print axioms` da [propext, Classical.choice, Quot.sound] para `jm_valor`, `cota_inferior`, `wstar_marginales`, `wstar_nonneg`, `wstar_pares` y `ninguna_jm_optima`.

**Fidelidad, con chequeos agregados en `revision_lean_extra.lean` (todos compilan).**
- `f a b = max 0 (a + b − 2)` para todo a, b ∈ {0,1,2}: la tabla de `f` es la de (x−2)₊.
- `wstar` **no** es una JM: tiene masa en (0,0,2). Así que la conclusión compara contra un acoplamiento que no es JM, como debe ser.
- Existe una JM con marginales uniformes (`jm0`, uniforme sobre las permutaciones de (0,1,2)), así que `ninguna_jm_optima` no es vacuamente cierto.
- La definición de JM (masa sólo en a+b+c = 3) es la correcta: con media 1, la constante de una JM es necesariamente 3.

**Alcance.** El enunciado final compara el máximo sobre pares de `wstar` (2/9) contra el par (0,1) de una JM arbitraria (1/3). Eso basta, porque el máximo sobre pares de la JM es ≥ 1/3. `cota_inferior` muestra además que 2/9 es óptimo, aunque la conclusión no lo necesita.

El archivo cubre sólo el caso n = 3, como dice el README. Los casos con f estrictamente convexa o suave y con M = todo 2^[n] quedan fuera de Lean y se apoyan en los certificados racionales, que es lo declarado.

## 6. Novedad

- **Zenodo** (API, 2026-12-03). Búsquedas: `"exchangeable joint mix"` (0 resultados), `mu_uncertainty` (0), `"joint mixes"` (1), `"joint mixability" "negative dependence"`, `mixability Koike`, `"joint mix" Koike`, `"joint mix" convex cost`, `"joint mix" uncertainty optimal transport`.
  - Aparecen varios depósitos de noviembre de 2026 sobre complete mixability: zenodo.24237598, 24432310, 24432236, 24147256 y 24612597 (Kulhia, *Explicit Complete and Joint Mixes…*). Leí la descripción o el PDF: tratan de existencia o construcción de mixes. Ninguno menciona a Koike–Lin–Wang, el costo convexo ni la incertidumbre sobre K.
- **Citas de KLW** (OpenAlex W4391315199 y Semantic Scholar). Hay 4 trabajos que lo citan: Hossain et al. 2024 (UJAM), arXiv:2511.21929 (cotas de convolución), arXiv:2609.23313 (full negative regression dependence) y arXiv:2611.20365 (variables independientes de a pares). Por los abstracts, ninguno trata la pregunta 4.
- **arXiv** (abstracts con "joint mix"). Sólo aparecen KLW y *Pairwise counter-monotonicity* (2023), que no trata el problema con incertidumbre sobre K.
- **Conclusión.** No encontré ninguna resolución previa. La respuesta parece nueva, con la salvedad habitual: la búsqueda no cubre texto completo fuera de arXiv y Zenodo.

## Correcciones pedidas
1. (Menor) En el README, donde dice "Proposición 1 (label `prop:r1-1`)", poner "Proposición 5 del arXiv v4 (`prop:r1-1`)". Revisar la numeración en la versión de MOR antes de citarla en una nota.
2. (Cosmético) Al pasar a "revisado", citar esta revisión en el README. Opcional: mencionar que la reproducción se hizo sin imponer simetría ni agrupar por cardinal, lo que descarta que la reducción por simetrización esconda un error.
