# Revisión independiente, ronda 3 — Proyecto 31: Teorema E (`SINGULAR.md`) y Teorema E′ (`ANCHOS_IGUALES.md`)

**Fecha:** 2026-12-03.
**Objeto:**
- commit 4535825, `caracterizacion/SINGULAR.md`, con `car05` y `car06`;
- commit f2ce811, `caracterizacion/ANCHOS_IGUALES.md`, con `car07`;
- y si se aplicaron las correcciones de la ronda 2 (commit a25753d).

**Quién:** revisión asistida por IA, hecha por un agente de IA independiente que no participó en la prueba. El trabajo es de Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605).

**Material propio:** `caracterizacion/revision_3.py` y su salida `caracterizacion/revision_3_salida.txt`.
- Usa el LP exacto de la ronda 1 (`experimentos/revision.py`, función `resolver`). Es una formulación distinta de `exp05`: grilla completa, marginal por coordenada sin imponer simetría, una restricción por cada K con |K| = k, y certificados primal y dual racionales.
- No se modificó ningún archivo existente.

## Veredicto

**Se aceptan los Teoremas E y E′, y sus corolarios.** Rehice las dos pruebas paso por paso y no encontré errores. Los 13 LPs de control quedaron certificados en exacto y coinciden con `car05` y `car07`, incluida la brecha 1/150 del ejemplo explícito.

Consecuencia: el Teorema E′ prueba la conjetura de la §4 de la nota en la clase 𝓕_U, de anchos iguales: **para 2 ≤ k ≤ n−1, f es válida ⟺ f es cuadrática**. El Teorema E queda como una variante con anchos distintos, correcta pero subsumida por E′, porque 𝓕_U ⊂ 𝓕_U′.

Las correcciones de la ronda 2 están todas aplicadas.

### Teorema E (`SINGULAR.md`)

| Punto | Veredicto |
|---|---|
| F es n-CM (Paso 1) | **Correcto.** La JM es esférica con \|w\| = k−1: U_1 = −⟨w, ξ⟩ ~ Unif[−(k−1), k−1] y U_j = ⟨u_j, ξ⟩, que suman 0 |
| Elección de a y b (Paso 0) | **Correcto.** Rudin 7.15: si μ ⊥ m, Dμ = ∞ μ-ctp. Entonces ν(B(a,r))/2r ≥ ν_s(B(a,r))/2r → ∞ para ν_s-casi todo a. b es un punto de Alexandrov ≠ a, y queda p − p′ = a − b |
| Acoplamiento ganador (Paso 2) | **Correcto.** Marginales F. La suma es constante + (n−k)hV, con n−k ≥ 1, así que no es JM. Si 1 ∈ L, S_L = a exacto |
| Toda JM toma un solo punto cerca de p (Paso 3) | **Correcto**, con la cota n(k−1)h < \|a−b\|/2 y el orden al azar en los lugares 2..n |
| c\* > 0 y cota para toda JM (Pasos 4–5) | **Correcto.** El intercambio de a un elemento usa 1 ≤ k−1 ≤ n−2. La cola P(W ≥ δ) ≥ η sale de E W = 0 y \|W\| ≤ 2(k−1). La desigualdad para Φ_a está bien. Los restos son O(h²) uniformes en π |
| Corolario en 𝓕_U′; k = 2 en 𝓕_U | **Correcto.** Lo que el `.md` dejaba abierto (anchos iguales, 3 ≤ k ≤ n−2) lo cierra E′ |
| Ejemplo explícito x² + x₊ (n = 4, k = 2) | **Correcto.** Óptimo 76/75, mejor JM 51/50, **brecha 1/150**, todo certificado |
| Brechas de `car05` | **Las 8 coinciden**: 0, 0, 0, 0 (M = 1); 2/3, 11/15, 6/5, 17/15 (M = 10) |

### Teorema E′ (`ANCHOS_IGUALES.md`)

| Punto | Veredicto |
|---|---|
| F ∈ 𝓕_U y n-CM | **Correcto.** k−1 cúmulos en p y n−k+1 en p′, todos de peso 1/n y ancho h. La JM sale del n-ágono regular |
| Acoplamiento ganador | **Correcto.** \|w\| = 1 es factible. Y = −⟨w, ξ⟩ ~ Unif[−1,1] justamente porque \|w\| = 1. La suma es constante + (n−k)hY, así que no es JM. S_{A∪{j}} = a exacto |
| c\* > 0 | **Correcto, incluido k = n−1.** c\* = 0 obliga a que U_j = −Σ_A U_i =: Y para todo j ∈ B, y entonces 0 = ΣU = (n−k)Y. Como n−k ≥ 1, Y = 0, lo que contradice Y ~ Unif |
| Centros de Alexandrov para casi todo δ | **Correcto.** {δ : a − jδ ∈ N} es nulo si N es nulo (imagen afín), y la unión sobre j = 1..k−1 es finita |
| Corolario en 𝓕_U para todo 2 ≤ k ≤ n−1 | **Correcto.** E′ da ν_s = 0, (D1) da g constante, y KLW Thm 4 da la recíproca. Prueba la conjetura de `nota/main.tex` §4 tal como está enunciada (en 𝓕_U) |
| Brechas de `car07` | **Las 4 coinciden**: 8/15, 8/15, 0 y 152/45 |

## 1. Teorema E, paso por paso

**Paso 0.** Rudin, *RCA*, Teorema 7.15: si μ ⊥ m, entonces Dμ = ∞ μ-ctp, con bolas centradas (derivada simétrica). Como ν ≥ ν_s, vale ν(B(a,r))/(2r) → ∞ en ν_s-casi todo a. Si a es un átomo es inmediato.
- b se toma en el conjunto de medida plena de los puntos de Alexandrov, con b ≠ a.
- Con p′ = b/k y p = a − (k−1)p′ se obtiene p − p′ = a − b ≠ 0. ✓
- El orden es correcto: primero se fija a y después b, que no depende de h.

**Paso 1 (n-CM).** u_2, …, u_n son unitarios en ℝ² con |Σu_j| = k−1 ∈ [1, n−2] ⊂ [0, n−1]; existen porque n−1 ≥ 2.
- U_1 = −⟨w, ξ⟩ ~ Unif[−(k−1), k−1] por Arquímedes, con |w| = k−1, y U_j ~ Unif[−1, 1].
- ΣU = 0, y con los lugares permutados al azar la marginal es F. ✓

**Paso 2.** U_1 = −(k−1)V y U_j = V tienen las marginales correctas.
- La suma es constante + (n−k)hV, no constante porque n − k ≥ 1.
- Si 1 ∈ L: S_L = p + (k−1)p′ + h(−(k−1)V + (k−1)V) = a.
- Si 1 ∉ L: S_L = b + hkV.
- La versión discreta (parte X/Y del script) confirma las marginales, que no es JM y que S_L = a exacto, en los 5 soportes.

**Paso 3.** Cada desplazamiento es ≤ (k−1)h, así que |Σ| ≤ n(k−1)h < |a − b|/2, y m = 1 casi seguramente. Con orden uniforme al azar en los lugares 2..n:
- U_j ~ Unif[−1, 1], por el argumento "agrupado" de la ronda 2;
- U_1 ~ Unif[−(k−1), k−1].

Π (marginales y ΣU = 0) es convexo y débilmente compacto. Además contiene todas las JM reordenadas, así que acotar sobre Π alcanza.

**Paso 4.**
- **El mínimo se alcanza:** E|W_L| es continua en la topología débil (integrando acotado y continuo).
- **c\* > 0.** Supongamos c\* = 0. Para i ≠ j en {2..n} se toma J con i ∈ J, j ∉ J y |J| = k−1. Eso es posible porque |{2..n}∖{j}| = n−2 ≥ k−1 y k−1 ≥ 1. Con J′ = J − i + j y restando, U_i = U_j. Entonces 0 = U_1 + (n−1)U_2 = (n−k)U_2, así que U_2 = 0, lo que contradice U_2 ~ Unif. ✓
- **Cola.** E(W)₊ = E|W|/2 ≥ c₂/2 y E(W)₊ ≤ δ + C₀P(W ≥ δ), con δ = c₂/4. Eso da P(W ≥ δ) ≥ c₂/(4C₀) = η, e igual para la cola negativa. C₀ = 2(k−1) es correcto. ✓

**Paso 5.**
- **Representación de Φ_a.** f′₊(a+s) − f′₋(a) = ν([a, a+s]) y f′₋(a) − f′₋(a−s) = ν([a−s, a)). Sumando e integrando sobre [t/2, t] se obtiene Φ_a(t) + Φ_a(−t) ≥ (t/2)ν([a − t/2, a + t/2]). ✓
- **Cota de E Φ_a(hW).** Φ_a ≥ 0 y es monótona en |z| a cada lado, así que E Φ_a(hW) ≥ η(Φ_a(hδ) + Φ_a(−hδ)). ✓
- **Términos lineales.** Tienen media 0 en los dos acoplamientos, porque E U_l = 0.
- **Grupos L ∌ 1.** El desarrollo de Alexandrov en b tiene resto uniforme, porque |W_L| ≤ k. Además G ≥ 0, así que el término de JM es ≥ −o(h²).
- **A₀.** Coincide en los dos acoplamientos, porque ambos tienen m = 1.
- **Conclusión.** La diferencia es ≥ C(n,k)⁻¹ η (hδ/2) ν(B(a, hδ/2)) − O(h²). El primer término es ≫ h². ✓

**Ilustración continua (parte C, 50 dígitos, formas cerradas).** Con f = x² + x₊ (átomo de masa 1 en 0), a = 0 y b = 1, comparé el acoplamiento del Paso 2 con la JM esférica del Paso 1.
- La brecha es de orden **h**, como dice la observación del `.md`.
- brecha/h converge al valor exacto C(n,k)⁻¹ Σ_{L∋1} r_L/4, con r_L = |Σ_{j∉L} u_j|:

| n, k | predicción | brecha/h, h = 0,02 | brecha/h, h = 0,0001 |
|---|---|---|---|
| 4, 2 | 0,1178511 | 0,113407 | 0,117829 |
| 5, 3 | 0,1914214 | 0,183421 | 0,191381 |
| 5, 2 | 0,0866025 | 0,080603 | 0,086573 |

Es contra la JM esférica, no contra toda JM; la cota contra toda JM es la de la prueba.

**Corolario y alcance.**
- En 𝓕_U′: E da ν_s = 0, (D1) da g constante, y KLW da la recíproca. ✓
- Con k = 2 la F de E tiene anchos iguales. ✓
- La frase "con 3 ≤ k ≤ n−2 y anchos iguales sigue abierto" quedó superada por E′ (§2).

**Ejemplo explícito y `car05` (parte X).**
- f = x² + x₊, F en ±{2/5, 1/2, 3/5} con pesos 1/12 (negativos) y 1/4 (positivos), n = 4, k = 2: óptimo **76/75**, mejor JM **51/50**, brecha **1/150**, con certificados primal y dual exactos. Coincide con 304/300 y 102/100 de `car05` escalado.
- Los ocho casos de `car05` dan los mismos valores en mi formulación:
  - M = 1: 56, 1007/15, 489/5, 2401/30, sin brecha;
  - M = 10: 304/3 vs 102, 608/5 vs 367/3, 762/5 vs 768/5, 135 vs 2042/15, es decir brechas 2/3, 11/15, 6/5, 17/15.
- **`car06`**: no lo recalculé. Es en coma flotante, sin certificado, y no se usa en la prueba.

## 2. Teorema E′, paso por paso

**F ∈ 𝓕_U y n-CM.** Hay k−1 centros iguales a p y n−k+1 iguales a p′, todos con ancho h y peso 1/n. Eso es exactamente 𝓕_U, con repeticiones permitidas. La JM es la del n-ágono regular. ✓

**Paso 0.** a se elige como en E. Para cada j, {δ : a − jδ ∉ Alexandrov} es la preimagen afín de un nulo, así que es nula. La unión sobre j = 1..k−1 es nula, y casi todo δ sirve. ✓
- Con p′ = (a − (k−1)δ)/k y p = p′ + δ se tiene (k−1)p + p′ = a y s_i = a − (k−1−i)δ. ✓
- h < |δ|/(2n) da m = k−1 en toda JM (Paso 3). ✓

**Paso 2.**
- **Factibilidad.** u_1, …, u_{k−1} unitarios con |w| = 1: con k−1 = 1, w = u_1; con k−1 ≥ 2, la norma de la suma recorre [0, k−1].
- **Marginales.** Y = −⟨w, ξ⟩ ~ Unif[−1, 1] por Arquímedes, y es acá donde se usa |w| = 1. Las U_i = ⟨u_i, ξ⟩ también son Unif[−1, 1]. Con los lugares permutados, la marginal es F. ✓
- **No es JM.** Σ_A U_i = ⟨w, ξ⟩ = −Y, así que la suma de desplazamientos es −Y + (n−k+1)Y = (n−k)Y, no constante. ✓
- **Grupos A ∪ {j}.** Valen a + h(⟨w, ξ⟩ + Y) = a exacto. ✓
- **Los demás grupos.** Tienen i ≤ k−2 puntos de A y centro s_i, que es de Alexandrov. Los grupos con k−1 puntos de A son exactamente los A ∪ {j}. ✓

**Pasos 3–4.**
- **Reordenamiento.** Con A y B en orden uniforme al azar, cada U_l ~ Unif[−1, 1] (agrupando, como antes), y A₀ coincide.
- **c\* > 0.** c\* = 0 obliga a W_j = 0 para todo j ∈ B. Entonces U_j = −Σ_A U_i =: Y es el mismo para todo j ∈ B, y 0 = ΣU = −Y + (n−k+1)Y = (n−k)Y.
  - Con k ≤ n−1 (incluido **k = n−1**, donde n−k = 1 y B tiene 2 lugares) queda Y = 0, lo que contradice que U_j ~ Unif. ✓
  - El paso no necesita k−1 ≤ n−2 para intercambiar elementos (a diferencia de E), porque todos los U_j de B se comparan con la misma suma Σ_A.
- **Cola.** |W_j| ≤ k da η = c₂/(4k), con c₂ = c\*/(n−k+1). ✓

**Paso 5.** Es idéntico al de E:
- Los grupos A ∪ {j} dan f(a) en el acoplamiento ganador, y ≥ f(a) + η(hδ₀/2)ν(B(a, hδ₀/2)) (para algún j) en toda JM.
- Los demás grupos están en puntos de Alexandrov s_i, con restos O(h²) uniformes.
- La conclusión es correcta. ✓

**Corolario.** En 𝓕_U, para todo 2 ≤ k ≤ n−1, f es válida ⟺ f es cuadrática con α ≥ 0. Esto **prueba la Conjetura** de `nota/main.tex` §4, que está enunciada justamente con "valid" en 𝓕_U. E′ con k = 2 coincide con E. ✓

**`car07` (parte P).** Las cuatro brechas pedidas coinciden, con certificados exactos en mi formulación:

| (n, k, M) | óptimo | mejor JM | brecha |
|---|---|---|---|
| (5, 3, 20) | 669/5 | 403/3 | **8/15** |
| (6, 3, 20) | 862/5 | 2594/15 | **8/15** |
| (6, 4, 20) | 2264/9 | 2264/9 | **0** |
| (6, 4, 100) | 13376/15 | 8056/9 | **152/45** |

El caso M = 1000 de `car07` (1952/45) no lo recalculé.

## 3. Correcciones de la ronda 2 (commit a25753d)

Están todas aplicadas:
- **`main.tex`:** recuadro y abstract con "reviewed (revision_2.md)"; §4 con "[proved on paper; reviewed]".
- **Remark (a) de §4:** distingue k = n−1 (contra toda JM) de k ≤ n−2 (contra la JM esférica), y menciona la doble precisión de `car04`.
- **(D2):** la traslación dice explícitamente que usa k = n−1 (c′ − X′ = c − X − t).
- **`CARACTERIZACION.md`, Paso 3:** tiene el orden uniforme al azar y nota que sólo se usan E U_1 = 0, Σ E U_j = 0, G₁₁ = 1 y tr G = n.
- **`README.md`:** dice "22 vértices (18 leyes distintas de S_k, 20 desigualdades distintas)".

## Correcciones y pendientes (al aplicar esta ronda)

1. **`README.md`, línea del Teorema D.** Todavía dice "Con 2 ≤ k ≤ n−2 y parte singular, abierto (conjetura…)". Hay que pasar a: cerrado por el Teorema E′ en 𝓕_U, y por E en 𝓕_U′.
2. **`nota/main.tex` §4.**
   - El Remark (b) dice que el caso singular "is left open", y la Conjetura sigue como conjetura. Con E′ aceptado, la Conjetura pasa a ser un teorema en 𝓕_U.
   - Conviene presentar **E′ como el resultado principal**, y E sólo como observación (o eliminarlo), porque E′ lo subsume.
3. **`SINGULAR.md`** (menor). En el Corolario, la frase "con 3 ≤ k ≤ n−2 y anchos iguales sigue abierto" quedó superada por `ANCHOS_IGUALES.md`. Agregar una nota que remita allí.
4. **Opcional.** En la Observación sobre átomos, decir que el orden h está confirmado numéricamente contra la JM esférica (§1, parte C), con la constante exacta C(n,k)⁻¹Σ r_L/4.
