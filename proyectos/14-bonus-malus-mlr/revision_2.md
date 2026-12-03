# Revisión 2 — REDUCCION_h1.md (prop:red de la nota)

Fecha: 2026-12-03. Revisión independiente del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605). Archivo revisado: `REDUCCION_h1.md` en el commit 7fc12cd, y la Proposición `prop:red` de `nota/main.tex` (líneas 112–128; la Proposición está en la l. 124). Script propio: `experimentos/revision_2.py`. Salida: `experimentos/revision_2_salida.txt` (**TODO OK, 23 chequeos**). No usa los `exp*`.

**Veredicto general:** la reducción es correcta. Cada paso es una identidad elemental, y todas coinciden en alta precisión (50 dígitos) o en aritmética exacta. La descripción combinatoria de b_{j,n} es correcta y la recursión de inserción también. No hay errores. Abajo van dos observaciones de redacción.

## Veredictos por afirmación

| # | Afirmación (línea de REDUCCION_h1.md) | Veredicto | Cómo |
|---|---|---|---|
| 1 | Recursión w_{j+1} = Σ_{d=0}^{j} c_d w_{j−d}, con c_d = Σ_{k≥d+1} λ^k/k! = e^λ P(N ≥ d+1); w_j no depende de K para j ≤ K (l. 6) | **Correcta** | Para j < K, min(i+N, K) > j ⇔ i+N > j. El caso j+1 = K también entra, así que w_0..w_K no dependen de K. P1: estacionaria de la matriz de transición completa (K = 7, λ = 0,3; 1,7; 4) contra w/Σw, error < 10⁻⁵¹. |
| 2 | w_j = Σ Π f(s_k) sobre composiciones de j, con f(s) = c_{s−1} (l. 7) | **Correcta** | Es la recursión de renovación. P2: enumeración de todas las composiciones con j ≤ 12, error relativo < 10⁻⁵⁰. |
| 3 | ∂_λ f(s) = f(s−1), con f(0) = e^λ; ∂_λ log f = ρ(s) (l. 8) | **Correcta** | Basta derivar la serie término a término: Σ_{k≥s} λ^{k−1}/(k−1)! = Σ_{k≥s−1} λ^k/k!. Para s = 1 da e^λ = f(0). P3: derivada numérica con 4 valores de λ y s ≤ 11. |
| 4 | Score s_j = ∂_λ log w_j = E_{Q_j}[Σ_k ρ(s_k)] (l. 9) | **Correcta** | Derivada logarítmica de una suma de productos. P4: contra la derivada numérica de log w_j, j ≤ 11. |
| 5 | ρ creciente en s ≥ 1 por log-concavidad de la cola de Poisson; ρ(1) = e^λ/(e^λ−1) (l. 12) | **Correcta** | ρ(s) = P(N≥s−1)/P(N≥s) es creciente ⇔ la cola es log-cóncava, y eso vale porque la pmf de Poisson es log-cóncava (resultado estándar: la cola de una pmf log-cóncava es log-cóncava). P5: chequeado para λ entre 0,001 y 60 y s ≤ 40. |
| 6 | Σ_k ρ(s_k) = Σ_t Δ_t M_t (l. 13) | **Correcta** | Es una suma telescópica con ρ(0) := 0. P4: verificada composición por composición. |
| 7 | m_t(j) = Σ_{s=t}^{j} f(s)(w∗w)_{j−s}/w_j (l. 14) | **Correcta** | Marcar una parte de tamaño s divide la composición en (prefijo, s, sufijo). P4: coincide con la enumeración. |
| 8 | Lema: m_t no decreciente en j para todo t y λ ⇒ s_j no decreciente ⇒ w_{j+1}/w_j creciente en λ ⇒ MLR para todo K (l. 14) | **Correcta** | s_j = Σ_t Δ_t m_t(j), con Δ_t ≥ 0. Además s_{j+1} − s_j = ∂_λ log(w_{j+1}/w_j). La MLR de π equivale a la monotonía de w_j(λ')/w_j(λ) en j, porque la constante de normalización se cancela. "Equivale" (l. 14) se refiere a la segunda flecha y es correcto. La primera flecha es sólo suficiente, como dice el texto. P5: chequeo directo en una grilla. |
| 9 | m_1(j) = (w∗w)_j/w_j − 1 (l. 15) | **Correcta** | Los pares (composición de a, composición de j−a) corresponden a (composición de j, uno de sus r+1 bordes), así que (w∗w)_j = Σ peso·(r+1). P4. |
| 10 | b_{j,n} = n! a_{j,n} es entero y cuenta particiones ordenadas de [n] con bloques B = L ∪ U, L ≠ ∅, max L < min U, j = Σ\|L\| (l. 20) | **Correcta** | Al expandir Π_k Σ_{k_i ≥ s_i} λ^{k_i}/k_i!, n! por el coeficiente de λ^n da el multinomial: particiones ordenadas en bloques de tamaños k_i. Elegir s_i ∈ [1, k_i] es lo mismo que elegir el segmento inicial L. P6: conteo por fuerza bruta igual a b para n ≤ 8; enteros y b_{j,n} = 0 si j > n, para n ≤ 16. |
| 11 | Diagonal b_{n,n} = números de Fubini (l. 20) | **Correcta** | Con j = n todos los U son vacíos. P6: n ≤ 16 contra la sucesión 1, 1, 3, 13, 75, 541, 4683, … |
| 12 | Recursión de inserción b_{j,n+1} = Σ_{j(σ)=j} r(σ) + Σ_{j(σ)=j−1}(u_0(σ) + r(σ) + 1) (l. 24) | **Correcta** | n+1 puede ir a un U existente (r formas, j igual), a un bloque nuevo {n+1} = L (r+1 posiciones, j+1), o a un L con U = ∅ (u_0 formas, j+1). No hay otros casos, porque n+1 ∈ L exige U = ∅. P6: n ≤ 7. |
| 13 | [N] b TP2, raíces no reales de b_n(z) para n ≥ 3 (l. 21–23) | **Consistente** | Rehecho sólo hasta n ≤ 16 (menores consecutivos y raíces con numpy): coincide. No rehice el rango n ≤ 26 ni la log-concavidad en j y n. |
| 14 | Nota: si a es TP2, entonces w_j(λ) es TP2 en (j, λ), y eso es la MLR (nota, l. 128) | **Correcta** | Composición básica (Cauchy–Binet). a TP2 ⇔ b TP2, porque dividir por n! sólo multiplica por un factor que depende de n. |

## Observaciones (no son errores)

- **O1 (l. 14 de REDUCCION y la Proposición de la nota).** El lema pide m_t no decreciente "para todo t ≥ 1". Para t > j vale m_t(j) = 0, así que alcanza con 1 ≤ t ≤ j+1, y para un K dado con j ≤ K−1. Conviene decirlo, porque la versión para K fijo es la que se puede verificar en una computadora.
- **O2 (l. 15).** Con la identidad m_1(j) = (w∗w)_j/w_j − 1, el caso t = 1 equivale a que (w∗w)_j/w_j sea no decreciente. Es la misma afirmación que aparece en "Qué falta" (l. 27). Conviene enlazar las dos, para que se vea que t = 1 ya es un problema de convolución de la sucesión de renovación consigo misma.
- La evidencia numérica (P5: m_t no decreciente para j ≤ 25 y λ ∈ [0,1; 5,8]; MLR en la misma grilla) coincide con `exp05`. Es un rango más chico, rehecho de forma independiente.

## Archivos
- `revision_2.md` (este archivo)
- `experimentos/revision_2.py`
- `experimentos/revision_2_salida.txt`
