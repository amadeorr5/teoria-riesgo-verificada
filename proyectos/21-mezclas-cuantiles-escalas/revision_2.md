# Revisión 2 — Proyecto 21: (i) y (iii) para n ≥ 3 (`PRUEBA_n3.md`, `lean/NMayor3.lean`)

Fecha: 2026-12-03. Revisión del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605).

Script propio: `experimentos/revision_2.py`, con salida en `experimentos/revision_2_salida.txt` ("RESULTADO: TODO OK"). No importa `exp05`–`exp10`.

## Resumen

**El teorema para n ≥ 3 es correcto.** Las versiones (i) y (iii), y también la conjetura principal, son falsas para todo n ≥ 3.

- Verifiqué en aritmética exacta, para n = 3,…,8, que la construcción reconstruye exactamente las marginales.
- Con Monte Carlo para n = 3 y n = 4, las marginales pasan el test KS y la masa del átomo coincide con la teórica.
- La relajación LP propia (cota superior) converge a 7/12 y a 1/2 en n = 3.
- El Lean compila, es fiel y sólo cubre la aritmética final.
- Las correcciones de la revisión 1 están aplicadas.
- **Observación nueva:** la hipótesis β ≤ 1/(n(1−s)+s) es suficiente pero no óptima. La capacidad vale exactamente hasta **β ≤ 1/(n(1−s))**. No es un error.

## Veredictos

### (a) F, λ y la refutación de (i) — **correcto**

- **F es una ley válida.** Su masa es αs + β(1−s) = 1 (con α = (1−β(1−s))/s). Además α ≥ β si y sólo si β ≤ 1, y eso vale porque 1/(n(1−s)+s) < 1. Así F está en M_D, leyendo "decreasing" como no creciente, que es la lectura ya adoptada en el README. Verificado exacto para n = 3..8 con tres valores de β.
- **λ es válido.** λ = (s,…,s,½) ∈ Δ_n, porque (n−1)s = ½. Las escalas son nλ = (ns,…,ns, n/2), y c = ns = n/(2(n−1)) ≤ 1.
- **Refuta (i).** Se toma λ' = nλ ∈ ℝ₊ⁿ y γ = (1,…,1) = (1/n)𝟙𝟙ᵀλ'. Entonces γ ≺ λ' y el lado derecho es D_n(F,…,F). La mezcla de cuantiles da F, porque Σ nλ_i/n = 1, así que también cae la principal con Λ = 𝟙𝟙ᵀ/n.
- **Caso n = 3.** α = 3, β = 1/3, s = 1/4, λ = (1/4,1/4,1/2), c = 3/4.

### (b) Derecha: P(T = c) ≤ nβ/2 — **correcto**

- En el plano Σx_i = c con x_i ≥ 0, cada x_i ≤ c, y algún x_i ≥ s porque si no la suma sería < ns.
- Entonces {T = c} ⊂ ∪_i {X_i ∈ [s,c]}. Como [s,c] ⊂ [s,1] está en el escalón β, la cota de unión da nβ(c−s) = nβ(n−1)s = nβ/2.
- Para n = 3 la relajación LP (cota superior, celdas de 1/N) da 0,5625, 0,53125 y 0,5156 con N = 16, 32 y 64. Eso es 1/2 + 1/N, consistente con que la cota es ajustada.

### (c) Izquierda: construcción — **correcto**

Para n = 3,…,8, con β igual a la cota y con otro valor menor, verifiqué en exacto (fractions):
- las cabezas suman c;
- la cola útil [h_k, c] cae dentro del soporte (c ≤ escala_k), y su densidad m_k/(c−h_k) es exactamente β/escala_k;
- la densidad que recibe cada cabeza, Σ_{j≠k} m_j/h_k, es ≤ α/escala_k;
- el sobrante de cada componente vale exactamente 1 − Σm_j, igual para todas, y es ≥ 0;
- la marginal reconstruida (cabeza + cola) tiene masa total 1, es decir, es exactamente F^{escala_k};
- P(T = c) = β[(n−1)(1−s)+s]. Para n = 3 con β = 1/3 da 7/12, y para n = 4 con β = 2/7 da 16/21.

En la construcción de cada caso j, X_k = u·h_k con u uniforme, así que la suma es X_j + u(c−h_j) = c y la cabeza k recibe una uniforme de masa m_j. Los sobrantes son absolutamente continuos e independientes, así que no aportan al átomo.

**Monte Carlo propio (4·10⁵ muestras):**

| n | β | p-valores KS | P(suma = c) | teórico |
|---|---|---|---|---|
| 3 | 1/3 | 0,46; 0,95; 0,47 | 0,5838 | 7/12 |
| 4 | 1/4 | 0,18; 0,45; 0,61; 0,96 | 0,6668 | 2/3 |

**Observación (no es un error).** La capacidad exacta de la cabeza k es Σ_{j≠k} m_j ≤ αs. La más exigida es la cabeza n, porque excluye la masa más chica, m_n = βs. Eso da **β ≤ 1/(n(1−s))**. La cota del texto pide Σ_j m_j ≤ αs, que es más fuerte. Para n = 3 la hipótesis se relaja de 2/5 a 4/9, y la diferencia mejora: con β = 4/9 (α = 7/3) da 7/9 contra ≤ 2/3. Verifiqué para n = 3..8 que la capacidad vale en 1/(n(1−s)) y falla al 101 % de ese valor. Se puede dejar así o enunciar la cota óptima.

### (d) Diferencia y n = 3 — **correcto**

- La identidad β[(n−1)(1−s)+s] − nβ/2 = β[(n−3)/2 + 1/(2(n−1))] está verificada con sympy, y es > 0 para n ≥ 3.
- En n = 3 da 7/12 contra ≤ 1/2.
- Con mi relajación LP, la izquierda da 0,5972, 0,5903 y 0,5868 con N = 16, 32 y 64. Converge a 7/12 desde arriba, así que la construcción parece óptima. La derecha converge a 1/2.

### (e) Consistencia con la Prop. 2 (uniformes, n ≥ 3) — **correcto**

El uniforme es α = β = 1. Tanto la cota del texto como la óptima son < 1 (con s ≤ ¼), así que el uniforme queda fuera de la familia. No hay contradicción con la Prop. 2. La familia necesita un escalón real (α > β).

### (f) `lean/NMayor3.lean` — **compila y es fiel, con alcance limitado**

- Compila sin errores ni `sorry`. `#print axioms` da sólo [propext, Classical.choice, Quot.sound].
- `izq_gt_der_n` es exactamente nβ/2 < β[(n−1)(1−s)+s] con s = 1/(2(n−1)), para n ≥ 3 y β > 0.
- `alpha_ge_beta` prueba α ≥ β si β ≤ 1.
- **No** están en Lean las cabezas que suman c, la capacidad, la masa 1 de F ni la cota de unión. Son cuentas de una línea, pero el README dice "la aritmética en Lean", y conviene precisar que se formalizó sólo la desigualdad final y α ≥ β.

### (g) Correcciones de la revisión 1 — **aplicadas**

| Corrección | Dónde quedó |
|---|---|
| Sección 9, Conjecture 1 | `PRUEBA.md` l. 8 y la pregunta de la "Sección 9" en l. 79; no queda ningún "§7" |
| c ≤ min(a, 2−a) | README l. 13, `PRUEBA.md` l. 32 (con nota) y el docstring de `Contraejemplo.lean` l. 5 |
| M_D "no creciente" | README l. 7 y `PRUEBA.md` l. 15 |
| Cita de He ("unresolved", misma técnica) | README l. 19 y `PRUEBA.md` l. 17 |

`PRUEBA.md` §5 se actualizó para remitir a `PRUEBA_n3.md`.

## Veredicto global

(i), (iii) y la conjetura principal son falsas para todo n ≥ 2. El caso n ≥ 3 queda correcto como [D], con el Lean limitado a la aritmética final.

Sugerencias:
1. Opcionalmente, enunciar la cota óptima β ≤ 1/(n(1−s)).
2. Precisar en el README qué cubre `NMayor3.lean`.
