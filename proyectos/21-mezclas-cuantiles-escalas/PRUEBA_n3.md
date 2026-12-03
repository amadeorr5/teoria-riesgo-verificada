# Versiones (i) y (iii) con n ≥ 3: también son falsas

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, hacer las cuentas y escribir el certificado en Lean.
Fecha: 2026-12-03. Complementa `PRUEBA.md`, que cubre n = 2 y no se modificó porque está en revisión. Marcas: [D], [N], [L].

## Teorema [D]

Sean n ≥ 3, s = 1/(2(n−1)) y 0 < β ≤ 1/(n(1−s)+s). Sea F la ley con densidad decreciente
  f = α en [0,s),  f = β en [s,1],  con α = (1 − β(1−s))/s ≥ β.
Sean λ = (s, …, s, 1/2) ∈ Δ_n (n−1 veces s), y escalas nλ_i: σ := ns para i < n y τ := n/2 para i = n. Sea c = ns. Entonces
- en D_n(F, …, F): P(X_1+…+X_n = c) ≤ nβ/2;
- existe T ∈ D_n(F^σ, …, F^σ, F^τ) con P(T = c) = β[(n−1)(1−s) + s];
- la diferencia es β[(n−3)/2 + 1/(2(n−1))] > 0.

Por lo tanto (iii) es falsa para todo n ≥ 3. La versión (i) también, con γ = (1,…,1) ≺ nλ, y la conjetura principal con Λ = 𝟙𝟙ᵀ/n. La mezcla de cuantiles de (F^{nλ_i}) es F, porque Σ nλ_i / n = 1.

Ejemplo, n = 3: α = 3, β = 1/3, s = 1/4, λ = (1/4, 1/4, 1/2), c = 3/4. Da 7/12 contra ≤ 1/2.

## Prueba

**Derecha.** Sea S = {ΣX_i = c}, con X_i ~ F. Sobre el plano Σx_i = c, x_i ≥ 0:
- cada x_i ≤ c;
- algún x_i ≥ s, porque si todos fueran < s la suma sería < ns = c.
Entonces S ⊂ ∪_i {X_i ∈ [s, c]}, y P(S) ≤ n·P(X ∈ [s,c]) = nβ(c − s) = nβ(n−1)s = nβ/2. Se usa c = ns = n/(2(n−1)) ≤ 1.

**Izquierda (construcción).** Llamamos cabeza de la componente i al tramo [0, h_i), con h_i = (escala_i)·s, donde la densidad es α/escala_i. Llamamos cola útil al tramo [h_i, c], donde la densidad es β/escala_i: vale c/σ = 1 y c/τ = 2s ≤ 1, así que ese tramo cae en el escalón β.
- **Las cabezas suman c:** Σ h_i = (n−1)·ns·s + (n/2)·s = ns[(n−1)s + 1/2] = ns = c.
- **Masas de las colas útiles:** m_i = β(c/escala_i − s), o sea β(1 − s) para i < n y βs para i = n.
- **Caso j** (probabilidad m_j). X_j tiene la ley de su cola útil, uniforme en [h_j, c]. Ponemos u = (c − X_j)/(c − h_j) ∈ [0,1], que es uniforme, y X_k = u·h_k para k ≠ j (cabezas comonótonas). Como Σ_{k≠j} h_k = c − h_j, la suma es exactamente c. La componente k ≠ j recibe densidad m_j / h_k sobre su cabeza.
- **Capacidad.** En la cabeza k se usa Σ_{j≠k} m_j / h_k, y eso es ≤ α/escala_k si y sólo si Σ_{j≠k} m_j ≤ αs. Basta con Σ_j m_j ≤ αs = 1 − β(1−s), que equivale a β[(n−1)(1−s) + s + (1−s)] ≤ 1, es decir, β ≤ 1/(n(1−s)+s).
- **Resto.** Cada componente tiene un sobrante de masa 1 − Σ m_j: lo que queda de su cabeza y su tramo (c, escala_k]. Los sobrantes se acoplan de manera independiente, así que suman c con probabilidad 0.
- Entonces P(T = c) = Σ_j m_j = β[(n−1)(1−s) + s].

**Diferencia.** Con (n−1)s = 1/2: β[(n−1) − 1/2 + s] − nβ/2 = β[(n−3)/2 + 1/(2(n−1))] > 0. □

Nota: con n = 2 la fórmula da diferencia 0, y por eso hace falta otro ejemplo (ver `PRUEBA.md`).

## Observación: cota óptima para β (revisión 2, da4ea74)

La condición de capacidad es Σ_{j≠k} m_j ≤ αs para cada k. La más exigente es la de k = n, porque m_n = βs es la menor de las masas. Esa condición es β(n−1)(1−s) ≤ 1 − β(1−s), o sea β ≤ 1/(n(1−s)). Esta cota es más débil que la usada en el teorema y es la justa.
Con n = 3 da β = 4/9 y α = 28/9: 7/9 a la izquierda contra ≤ 2/3 a la derecha.

La revisión independiente de esta parte (revision_2.md, da4ea74) la confirma, incluida la refutación de la conjetura principal para n ≥ 3 con Λ = 𝟙𝟙ᵀ/n.

## Verificación
- [N] `exp09_familia_n.py`: chequeo exacto en racionales para n = 3,…,8, con dos valores de β cada uno (cabezas que suman c, capacidades y diferencia igual a la fórmula).
- [N] `exp10_simulacion.py`: Monte Carlo de la construcción con n = 3 y 4·10⁵ muestras. Marginales con KS p = 0,95, 0,23 y 0,92. P(suma = 3/4) ≈ 0,5828 (7/12 = 0,5833).
- [N] `exp08`: el LP reticular converge a 7/12 (izquierda) y 1/2 (derecha), así que las dos cotas son ajustadas.
- [L] `lean/NMayor3.lean`: la desigualdad final β[(n−1)(1−s)+s] > nβ/2 para todo n ≥ 3 y β > 0, y la condición α ≥ β.
