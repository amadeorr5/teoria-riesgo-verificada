# Parte singular de f'' — Teorema E (proyecto 31)

**Estado:** [D] probado en papel, **revisado** (`revision_3.md`, d56b471; verificación independiente asistida por IA). Controles exactos [C] en `car05` y `car06`. (2026-12-03)
Trabajo de Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar, probar ideas y hacer las cuentas de control; las verificaciones internas las hacen agentes de IA independientes, y el autor revisa todo antes de cualquier envío. La IA no es autora.

Este archivo cierra el hueco que dejó el Teorema D (`CARACTERIZACION.md`, que no se toca): 2 ≤ k ≤ n−2 con f'' con parte singular, por ejemplo x² + x₊.

## Clase de marginales
𝓕_U′ = mezclas (1/n) Σ_l Unif[x_l − h_l, x_l + h_l] (pesos 1/n, **anchos libres**). Contiene a 𝓕_U (anchos iguales) del Teorema D. "f válida para (n, k) en 𝓕_U′" quiere decir: para toda F ∈ 𝓕_U′ que sea n-CM, alguna JM es óptima con M_k = {leyes sobre los K con |K| = k}.

## Teorema E
Sean n ≥ 3, 2 ≤ k ≤ n−1 y f convexa con f'' = g dx + ν_s, ν_s ≠ 0 (por ejemplo, un quiebre). Entonces hay F ∈ 𝓕_U′, n-CM, de la forma
  F = (1/n) Unif[p ± (k−1)h] + ((n−1)/n) Unif[p′ ± h],
para la que **ninguna JM es óptima**: un acoplamiento intercambiable que no es JM le gana a toda JM por una cantidad ≫ h².

**Corolario (caracterización completa en 𝓕_U′).** Para n ≥ 3, 2 ≤ k ≤ n−1 y f convexa: f es válida en 𝓕_U′ ⟺ f(x) = αx² + βx + γ con α ≥ 0.
- ⟹: por el Teorema E, ν_s = 0; por (D1) del Teorema D (probado en 𝓕_U ⊂ 𝓕_U′), g es constante en casi todo punto. Entonces f'' = α·Lebesgue y f es cuadrática.
- ⟸: Teorema 4 de KLW.
- Con k = 2 el contraejemplo cae en 𝓕_U (anchos iguales, porque k − 1 = 1), así que con k = 2 la caracterización vale en 𝓕_U. Con 3 ≤ k ≤ n−2 y anchos iguales sigue abierto (no sé construir el acoplamiento del Paso 2 con anchos iguales). **Actualización (2026-12-03):** cerrado por el Teorema E′ en `ANCHOS_IGUALES.md` (k−1 cúmulos en p), revisado en `revision_3.md`.

## Prueba

**Paso 0 (elección de a y b).** Sea ν = f'' (medida de Radon ≥ 0). Como ν_s ⊥ Lebesgue y ν_s ≠ 0, por el teorema de diferenciación de medidas (Rudin, *Real and Complex Analysis*, Teorema 7.15) hay un punto a con ν(B(a, r))/(2r) → ∞ cuando r → 0 (vale ν_s-casi todo punto; si ν tiene un átomo en a es inmediato). Sea b ≠ a un punto de Alexandrov de f: f(b+z) = f(b) + f′(b)z + ½G z² + o(z²) (casi todo punto). Ponemos p′ = b/k y p = a − (k−1)p′, así p + (k−1)p′ = a, kp′ = b y p − p′ = a − b ≠ 0. Tomamos h < |a − b|/(2n(k−1)) (los dos cúmulos quedan disjuntos).

**Paso 1 (F es n-CM).** Con ξ uniforme en S² ⊂ ℝ³ y u_2, …, u_n ∈ ℝ² unitarios con |w| = k−1, w = Σ u_j (posible porque 0 < k−1 ≤ n−1 y n−1 ≥ 2), ponemos U_j = ⟨u_j, ξ⟩ ~ Unif[−1, 1] (Arquímedes) y U_1 = −⟨w, ξ⟩ ~ Unif[−(k−1), k−1]. Entonces X = (p + hU_1, p′ + hU_2, …, p′ + hU_n), con los lugares permutados al azar, tiene marginales F y suma p + (n−1)p′ constante: es una JM.

**Paso 2 (el acoplamiento que gana).** Sea V ~ Unif[−1, 1] y U_1 = −(k−1)V, U_j = V (j ≥ 2), con los lugares permutados al azar. Las marginales son F; es intercambiable, así que su máximo sobre K es el promedio sobre los k-subconjuntos L de lugares (después de ordenar: lugar 1 = el punto cerca de p). No es JM: la suma es p + (n−1)p′ + (n−k)hV.
- Si 1 ∈ L: S_L = a + h(U_1 + (k−1)V) = a exactamente.
- Si 1 ∉ L: S_L = b + hkV.

**Paso 3 (toda JM toma un solo punto cerca de p).** Si una JM toma m puntos cerca de p, (m − 1)(p − p′) = −(suma de desplazamientos), acotada por n(k−1)h < |a − b|/2. Entonces m = 1 casi seguramente. Ordenamos: el punto cerca de p en el lugar 1 y los otros n−1 en orden uniforme al azar (el promedio sobre K es simétrico, no cambia nada). Los desplazamientos (U_1, …, U_n) cumplen U_1 ~ Unif[−(k−1), k−1], U_j ~ Unif[−1, 1] (por el orden al azar), Σ U_l = 0. Llamamos Π a este conjunto de leyes: es no vacío (Paso 1), convexo y débilmente compacto.

**Paso 4 (cota uniforme sobre Π).** Para L ∋ 1 sea W_L = U_1 + Σ_{j ∈ L∖{1}} U_j. Sea c* = min_{π ∈ Π} Σ_{L∋1} E_π |W_L| (se alcanza: funcional continuo y acotado sobre un compacto). Afirmo c* > 0. Si fuera 0, U_1 + Σ_{j∈J} U_j = 0 c.s. para todo J ⊂ {2, …, n} con |J| = k−1. Como 1 ≤ k−1 ≤ n−2, se pueden cambiar elementos de a uno: U_i = U_j c.s. para i, j ≥ 2. Entonces U_1 = −(k−1)U_2 y 0 = Σ U_l = (n−k)U_2, con n − k ≥ 1: U_2 = 0 c.s., absurdo.
- Para cada π ∈ Π hay un L ∋ 1 con E|W_L| ≥ c₂ := c*/C(n−1, k−1). Como E W_L = 0 y |W_L| ≤ C₀ := 2(k−1), se tiene E(W_L)₊ = E(W_L)₋ ≥ c₂/2, y de E(W_L)₊ ≤ c₂/4 + C₀ P(W_L ≥ c₂/4) sale P(W_L ≥ δ) ≥ η y, igual, P(W_L ≤ −δ) ≥ η, con δ = c₂/4 y η = c₂/(4C₀). Las constantes no dependen de π ni de h.

**Paso 5 (comparación).** Sea Φ_a(z) = f(a + z) − f(a) − f′₋(a)z. Es convexa, ≥ 0, Φ_a(0) = 0, monótona en |z| a cada lado, y para t > 0:
  Φ_a(t) + Φ_a(−t) ≥ (t/2)·ν((a − t/2, a + t/2)).
(Φ_a(t) = ∫₀ᵗ (f′₊(a+s) − f′₋(a)) ds = ∫₀ᵗ ν([a, a+s]) ds y Φ_a(−t) = ∫₀ᵗ (f′₋(a) − f′₋(a−s)) ds = ∫₀ᵗ ν([a−s, a)) ds; se suman y se acota la integral sobre [t/2, t].)
Con A₀ = promedio sobre L de f(s_L) (igual para los dos acoplamientos, porque los dos tienen m = 1):
- **Acoplamiento del Paso 2:** promedio = A₀ + (C(n−1,k)/C(n,k))·[½G h²k² E V² + o(h²)], porque los L ∋ 1 dan f(a) exacto y el término lineal en b tiene media 0.
- **Toda JM π:** max_K ≥ promedio = A₀ + C(n,k)⁻¹ Σ_{L∋1} E Φ_a(hW_L) + C(n,k)⁻¹ Σ_{L∌1} [½G h² E W_L² + o(h²)]. Los términos lineales tienen media 0. El o(h²) es uniforme en π porque |W_L| ≤ C₀ + k.
- Por el Paso 4, Σ_{L∋1} E Φ_a(hW_L) ≥ η [Φ_a(hδ) + Φ_a(−hδ)] ≥ η (hδ/2) ν(B(a, hδ/2)).
- Entonces (JM) − (Paso 2) ≥ C(n,k)⁻¹ η (hδ/2) ν(B(a, hδ/2)) − C h² − o(h²), con C que no depende de h ni de π. Dividido por h², el primer término tiende a ∞ (Paso 0, r = hδ/2). Para h chico la diferencia es > 0 para **toda** JM. □

**Observaciones.**
- La prueba no usa nada sobre g en a: el quiebre (o la masa singular) domina al orden h², que es donde vive el término de la parte absolutamente continua.
- Con un átomo de masa d en a la brecha es de orden h: ≥ C(n,k)⁻¹ η d hδ/2 − O(h²). La revisión 3 (§1, parte C) lo confirmó a 50 dígitos contra la JM esférica, con la constante exacta C(n,k)⁻¹ Σ_{L∋1} r_L/4.
- Con k = n − 1 el Teorema E ya estaba cubierto por (D2); acá sale de nuevo.
- Para k ≥ 3 el acoplamiento del Paso 2 necesita que el cúmulo de p sea k − 1 veces más ancho. Por eso la clase es 𝓕_U′ y no 𝓕_U.

## Controles [C]
- `car05_singular.py` (salida `car05_salida.txt`): versión discreta (V uniforme en {−1, 0, 1}, cúmulo de p con desplazamientos −(k−1)V), LP exacto con certificado dual racional (exp05), para n = 4, k = 2; n = 5, k = 2, 3; n = 6, k = 3.
  - f = x² + x₊ con h = 1 (p′ = 4, 5): brecha 0. h no es chico frente al peso de la parte cuadrática.
  - f = x² + 10x₊ (equivale a h = 1/10 para x² + x₊: f(x/10) = (x² + 10x₊)/100): brechas certificadas 2/3, 11/15, 6/5 y 17/15. Así, para f = x² + x₊ y n = 4, k = 2, la F discreta con soporte {−0,6, −0,5, −0,4, 0,4, 0,5, 0,6} y pesos (1/12, 1/12, 1/12, 1/4, 1/4, 1/4) da una brecha exacta de (2/3)/100 = 1/150 a favor de un acoplamiento que no es JM.
- `car06_conteos.py` (salida `car06_salida.txt`): f = (x − t)₊ con F en {−1, 0, 1} y pesos múltiplos de 1/n. Los acoplamientos intercambiables son mezclas de configuraciones (a, b), así que el problema es una envolvente convexa en el plano (LP en coma flotante, HiGHS). Hay brecha para todo 4 ≤ n ≤ 8 y 2 ≤ k ≤ n−2. Ninguna familia simple ((α, β) ∈ {1, 2}², t ∈ ½ℤ, |t| ≤ 2) sirve para todo n ≤ 12: por eso la prueba general usa cúmulos y no puntos fijos.
