# Proyecto 28 — Segunda tanda: umbral exacto, Q2 y certificado en Lean

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para facilitar la exploración numérica, la verificación y la formalización.

La notación es la de `PRUEBA.md`. X ~ N(0, I₂) e Y_λ ~ (1/3) Σ_i N(0, λ² u_i u_iᵀ), con u_i a 0°, 60° y 120°. H es el hexágono conv{±u_i}, de vértices w_k = (cos kπ/3, sin kπ/3), y ‖·‖_H es su calibre.

## 1. Umbral exacto: X ≤_cx Y_λ ⇔ λ ≥ √3 ⇔ (1.7) [D, revisado en `revision_2.md`]

**Teorema 3.** En la familia, el orden convexo centrado vale si y sólo si λ ≥ √3.
- En esta familia el orden convexo equivale a la condición de proyecciones (1.7).
- La condición de acoplamiento gaussiano (1.5) exige λ ≥ 2 (Proposición 1).
- Por lo tanto **todo λ ∈ [√3, 2)** da un ejemplo con orden convexo y sin (1.5), incluido el caso de borde λ = √3.
- En coordenadas racionales y con λ = √3, el ejemplo queda Σ = diag(1, 1/3), con covarianzas 3·[[1,0],[0,0]], (3/4)·[[1,1],[1,1]] y (3/4)·[[1,−1],[−1,1]], y pesos 1/3.

*Prueba.*

**Necesidad.** El orden convexo implica (1.7), y por la Proposición 1(a) eso es λ ≥ √3.

**Suficiencia.** Basta el caso λ = √3: si λ > √3, la media condicional se multiplica por √3/λ < 1, y una variable simétrica achicada es menor en orden convexo.

1. **Polares y regla de elección.** Escribimos X = R e(Θ). Dada la dirección e(Θ), sea q = e(Θ)/‖e(Θ)‖_H su proyección radial sobre el borde del hexágono. Si q está en el lado [w_k, w_{k+1}], se escribe como q = π_k w_k + π_{k+1} w_{k+1}, con pesos baricéntricos π. Elegimos el vértice w_K con probabilidad π_K, y ponemos (I, S) = (K mod 3, s_K), donde s_K = +1 si K < 3 y −1 si no.
2. **Media condicional.** La media condicional del factor de la recta I es m = S·‖e(Θ)‖_H/λ. Entonces
   λ Σ_{(i,s)} P(I=i, S=s | Θ) · s u_i · ‖e‖_H/λ = ‖e‖_H · q = e(Θ).
3. **Ley de m dada la recta.** Con φ = Θ − kπ/3 ∈ [0, π/3]:
   - π_k = sin(π/3 − φ)/(sin(π/3 − φ) + sin φ), y ‖e‖_H = (2/√3) cos(φ − π/6).
   - La reflexión φ ↦ π/3 − φ intercambia los dos vértices y conserva ‖e‖_H. Además π_k(φ) + π_k(π/3 − φ) = 1.
   - Por lo tanto, dado I = i, |m| tiene la ley de (2/(√3λ)) cos ψ con ψ ~ U[0, π/6].
   - S es ±1 equiprobable (simetría antipodal) e independiente de |m| y de R. Por equivarianza bajo rotaciones de π/3, P(I = i) = 1/3.
4. **Lema 4.** ±(2/3) cos ψ, con ψ ~ U[0, π/6], es menor en orden convexo que cos U, con U ~ U[0, 2π).
   *Prueba.* Ambas leyes son simétricas, así que basta ver L(k) := E((2/3)cos ψ − k)_+ ≤ K(k) := E(|cos U| − k)_+ = (2/π)(√(1−k²) − k arccos k) para k ≥ 0.
   - **k ≤ 1/√3.** L(k) = 2/π − k, porque (2/3)cos ψ ≥ 1/√3 ≥ k. Por Jensen, K(k) ≥ E|cos U| − k = 2/π − k.
   - **k ≥ 2/3.** L(k) = 0.
   - **1/√3 ≤ k ≤ 2/3.** Vale (π/2)(K − L)(k) = D(k) := [√(1−k²) − k arccos k] − [2√(1 − 9k²/4) − 3k arccos(3k/2)]. Su derivada es D′(k) = 3 arccos(3k/2) − arccos k, que es estrictamente decreciente: su derivada es −9/(2√(1−9k²/4)) + 1/√(1−k²) < −9/2 + 3/√5 < 0. Entonces D crece y después decrece, y su mínimo está en un extremo. D(1/√3) ≈ 0,1718 > 0 y D(2/3) ≈ 0,1846 > 0. ∎
5. **Factor gaussiano.** Por el Lema 4, a λ = √3 la ley de m dada la recta es ≤_cx cos U. Por Strassen en dimensión uno hay un núcleo m ↦ ζ con E[ζ | m] = m y ζ ~ cos U, que se usa independiente de R. Ponemos g = R ζ, que dado I es N(0,1), e Y = λ u_I g.
6. **Conclusión.** E[Y | X] = λ R E[u_I ζ | Θ] = R e(Θ) = X, y la ley de Y es la mezcla. ∎

*Observación (por qué sólo funciones no homogéneas pueden separar).* X = R·e(Θ) e Y = R·λV, con V = (e(Φ)·u_I) u_I y el mismo radio de Rayleigh. Para f sublineal (función soporte de un convexo K), la condición E f(X) ≤ E f(Y) se reduce a per(K)/(2π) ≤ (λ/3π) Σ_i ancho_K(u_i). En dimensión 2 todo convexo simétrico es un zonoide, así que eso se reduce a los segmentos, es decir a λ ≥ √3. Los testigos homogéneos dan exactamente (1.7). El testigo de Zenodo, en cambio, es no homogéneo (corrimiento t).

Numérica: `experimentos/exp05` [N]. min_k (K − L) = 0, alcanzado sólo en k = 0. D(1/√3) = 0,17184 y D(2/3) = 0,18464. Monte Carlo de la regla: P(I=i) ≈ 1/3, E|m| = 2/π, rango de |m| en [1/√3, 2/3]. El LP de `exp02` daba un umbral de 1,73208 ≈ √3, coherente.

## 2. Q2: ¿vale (1.6) en el ejemplo?

**Estado: abierta.** Sólo hay evidencia parcial.

- **Exploración numérica [N, débil]** (`exp06`). LP de acoplamiento de martingala general para X̂ = E[X | celda polar], con X̂ ≤_cx X, contra Y con corrimientos x_i = t·d_i al azar, Σ d_i = 0. Si el LP fuera infactible, refutaría (1.6). Que sea factible no prueba nada, porque X̂ es más gruesa que X y la grilla de k es una relajación.
  - Con λ = 1,9 (celdas 10×36, 29 valores de k): sin corrimiento y con 9 corrimientos (t entre 0,05 y 2), todos factibles. La corrida se cortó por tiempo.
  - Con λ = √3, el caso justo (celdas 8×30, 21 valores de k): sin corrimiento factible; t = 0,05 factible; t = 0,15 terminó con "dificultades numéricas" de HiGHS (status 4), que no es una infactibilidad. Se interrumpió para no cargar la máquina.
- **Lo que no alcanza [D].** Con un índice independiente de X, que es la única manera de que los corrimientos se cancelen solos (como en el argumento (1.5) ⇒ (1.6) de JP), hace falta λ ≥ 2.
  - Si P(I=i|X) = 1/3 y h_i(X) = E[g | X, I=i], la martingala exige (λ/3) Σ u_i h_i(X) = X.
  - Escribimos h = (2/λ)Uᵀ X + τ(X) n, con n = (1,−1,1)/√3 en el núcleo de U.
  - Entonces Σ_i Var h_i = 12/λ² + E τ², y con Var h_i ≤ 1 queda λ ≥ 2.
  - Un acoplamiento para (1.6) con λ < 2 tiene que usar la dependencia entre I y X y además absorber Σ π_i(X) x_i.
- **Corrimientos grandes.** Heurísticamente son fáciles: los pesos π_i(X) = 1/3 + O(1/t) pueden absorber X a través de Σ ρ_i d_i. Lo difícil son los corrimientos moderados cerca de λ = √3.

## 3. Certificado de Farkas en Lean [D]

Archivo `lean/CertificadoFarkas.lean`, teorema `JPCertificado.sin_acoplamiento_gaussiano`.

- **Enunciado.** Sea W = [p_i λ v_i], con λ = 19/10 y coordenadas racionales, y Σ = diag(1, 1/3). Para toda R : Matrix (Fin 3) (Fin 3) ℝ con `R.PosSemidef` y R i i = 1, vale ¬ (W * R * Wᵀ − Σ).PosSemidef.
- **Prueba.** Usa sólo vᵀ R v ≥ 0 con v = (1, −1, 1), que es el certificado de Farkas: diag(y) − WᵀΛW = (361/1800) v vᵀ. Lo combina con las entradas (1,1) y (2,2) de W R Wᵀ − Σ y cierra con `nlinarith`. Es la desigualdad A₁₁ + 3A₂₂ ≤ (361/900)(9/2) − 2 = −39/200 < 0.
- **Verificación.** Compila sin `sorry`. `#print axioms` da `propext`, `Classical.choice` y `Quot.sound`.
- **Reducción no formalizada.** Que (1.5) con componentes de rango uno se reduzca a "existe R de correlación con W R Wᵀ ⪰ Σ" (los bloques de Γ son λ² R_ij v_i v_jᵀ) está en papel, en la Proposición 1(b) de PRUEBA.md.
