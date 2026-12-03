# Anchos iguales — Teorema E′ (proyecto 31)

**Estado:** [D] probado en papel, **revisado** (`revision_3.md`, d56b471; verificación independiente asistida por IA). Control exacto [C] en `car07`. (2026-12-03)
Trabajo de Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar, probar ideas y hacer las cuentas de control; las verificaciones internas las hacen agentes de IA independientes, y el autor revisa todo antes de cualquier envío. La IA no es autora.

Cierra el caso que `SINGULAR.md` (Teorema E, revisado en `revision_3.md`) dejaba abierto: la clase 𝓕_U de **anchos iguales** con 3 ≤ k ≤ n−2 y f'' con parte singular. El cambio respecto del Teorema E es poner k−1 cúmulos (no uno) en p.

## Teorema E′
Sean n ≥ 3, 2 ≤ k ≤ n−1 y f convexa con f'' = g dx + ν_s, ν_s ≠ 0. Entonces hay F ∈ 𝓕_U, n-CM,
  F = ((k−1)/n) Unif[p ± h] + ((n−k+1)/n) Unif[p′ ± h],
para la que ninguna JM es óptima con M_k.

**Corolario (caracterización completa en 𝓕_U).** Para n ≥ 3, 2 ≤ k ≤ n−1 y f convexa: alguna JM es óptima para toda F ∈ 𝓕_U n-CM ⟺ f(x) = αx² + βx + γ con α ≥ 0. (⟹: Teorema E′ da ν_s = 0 y (D1) da g constante. ⟸: Teorema 4 de KLW.) Esto prueba, en la clase 𝓕_U, la conjetura de la §4 de la nota. Con k = 2, E′ coincide con E.

## Prueba
Notación: A = los k−1 lugares cerca de p, B = los n−k+1 lugares cerca de p′. Todas las coordenadas tienen desplazamiento U_l ~ Unif[−1, 1] (en unidades de h).

**Paso 0 (elección de los centros).** Sea a con ν(B(a, r))/r → ∞ (Rudin RCA, Teorema 7.15; vale ν_s-casi todo punto). Dado δ ≠ 0, ponemos p′ = (a − (k−1)δ)/k y p = p′ + δ, de modo que (k−1)p + p′ = a. Un grupo L con i puntos en A y k−i en B tiene centro s_i = ip + (k−i)p′ = a − (k−1−i)δ, i = 0, …, k−1. Elegimos δ ≠ 0 tal que a − jδ sea punto de Alexandrov de f para j = 1, …, k−1 (casi todo δ sirve: unión numerable de nulos). Tomamos h < |δ|/(2n).

**Paso 1 (F es n-CM).** Con ξ uniforme en S² y u_1, …, u_n ∈ ℝ² unitarios de suma 0 (n-ágono regular), X_l = x_{σ(l)} + h⟨u_{σ(l)}, ξ⟩, con x_1 = ⋯ = x_{k−1} = p, x_k = ⋯ = x_n = p′ y σ uniforme. Marginales F (Arquímedes), suma constante: es JM.

**Paso 2 (el acoplamiento que gana).** Sean u_1, …, u_{k−1} ∈ ℝ² unitarios con w = Σ u_i de norma 1 (posible: con k−1 = 1, w = u_1; con k−1 ≥ 2 la norma de la suma recorre [0, k−1]). Ponemos U_i = ⟨u_i, ξ⟩ para i ∈ A y U_j = Y := −⟨w, ξ⟩ para todo j ∈ B. Todas son Unif[−1, 1], así que con los lugares permutados al azar las marginales son F, y el acoplamiento es intercambiable (máximo sobre K = promedio). No es JM: la suma es constante + (n−k)hY.
- Los grupos L = A ∪ {j} (j ∈ B) tienen S_L = a + h(⟨w, ξ⟩ + Y) = a **exactamente**.
- Los demás grupos tienen centro s_i con i ≤ k−2, que es punto de Alexandrov.

**Paso 3 (toda JM toma k−1 puntos cerca de p).** Si una JM toma m puntos cerca de p, (m − (k−1))δ = −(suma de desplazamientos), acotada por nh < |δ|/2. Entonces m = k−1 c.s. Reordenamos (A y B, cada uno en orden uniforme al azar; el promedio sobre K es simétrico) y queda una ley en Π := {leyes de (U_1, …, U_n) con marginales Unif[−1, 1] y Σ U_l = 0}, no vacío, convexo y débilmente compacto. Los dos acoplamientos tienen la misma cantidad de grupos de cada composición, así que el término de orden cero A₀ coincide.

**Paso 4 (cota uniforme sobre Π).** Para j ∈ B sea W_j = Σ_{i∈A} U_i + U_j (el desplazamiento del grupo A ∪ {j}). Sea c* = min_{π∈Π} Σ_{j∈B} E_π|W_j|. Si fuera 0: U_j = −Σ_A U_i para todo j ∈ B, así que todos los U_j (j ∈ B) son iguales a un Y, Σ_A U_i = −Y, y 0 = Σ_l U_l = −Y + (n−k+1)Y = (n−k)Y. Como k ≤ n−1, Y = 0 c.s., absurdo. Entonces c* > 0. Como en el Paso 4 de `SINGULAR.md` (E W_j = 0, |W_j| ≤ k): para cada π hay j con P(W_j ≥ δ₀) ≥ η y P(W_j ≤ −δ₀) ≥ η, con δ₀ = c₂/4, η = c₂/(4k), c₂ = c*/(n−k+1), independientes de π y de h.

**Paso 5 (comparación).** Igual que el Paso 5 de `SINGULAR.md`, con Φ_a(z) = f(a+z) − f(a) − f′₋(a)z y Φ_a(t) + Φ_a(−t) ≥ (t/2)ν(B(a, t/2)):
- Acoplamiento del Paso 2: grupos A ∪ {j} dan f(a); los otros dan f(s_i) + (lineal, media 0) + ½G_i h² E W_L² + o(h²).
- Toda JM: max ≥ promedio ≥ A₀ + C(n,k)⁻¹ η (hδ₀/2) ν(B(a, hδ₀/2)) + (términos de orden h² en los s_i, acotados uniformemente) + o(h²).
- La diferencia (JM) − (Paso 2) es ≥ C(n,k)⁻¹ η (hδ₀/2) ν(B(a, hδ₀/2)) − C h² − o(h²) > 0 para h chico, porque ν(B(a, r))/r → ∞. □

## Control [C]
`car07_anchos_iguales.py` (salida `car07_salida.txt`): versión discreta (desplazamientos uniformes en {−1, 0, 1}, todos del mismo ancho; k−1 cúmulos en p, n−k+1 en p′, a = 0), f = x² + M x₊, LP exacto con certificado dual racional (exp05).
- M = 20: n = 5, k = 3, brecha 8/15; n = 6, k = 3, brecha 8/15; n = 6, k = 4, brecha 0 (h no es chico frente a la parte cuadrática).
- n = 6, k = 4: M = 100, brecha 152/45; M = 1000, brecha 1952/45.
- Los tres casos con 3 ≤ k ≤ n−2 tienen pesos múltiplos de 1/n y cúmulos de igual ancho, como en 𝓕_U (versión discreta).
