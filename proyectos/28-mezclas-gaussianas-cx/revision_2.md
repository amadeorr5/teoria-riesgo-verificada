# Revisión 2 — Proyecto 28: PRUEBA_2.md, correcciones de la revisión 1, Lean y nota

Fecha: 2026-12-03. Revisión independiente del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605).

**Qué revisé:**
- `PRUEBA_2.md`, commits dc521a8 y 217450f.
- Los cambios de `PRUEBA.md` posteriores a c82b198.
- `lean/CertificadoFarkas.lean`.
- `nota/main.tex`, commit 167e26b.

Script propio: `experimentos/revision_2.py`. Salida: `experimentos/revision_2_salida.txt` (**TODO OK, 30 chequeos**). No usa `exp05`–`exp07` ni mi `revision.py`. Usé como máximo 2 procesos.

## Veredicto general

**El Teorema 3 es correcto** (umbral exacto: X ≤cx Y_λ ⇔ λ ≥ √3 ⇔ (1.7)). También lo son:
- el Lema 4;
- el Corolario 2′ (exacto);
- la proposición del índice independiente;
- el certificado en Lean: compila, usa sólo los axiomas estándar y es fiel al certificado del texto.

Las correcciones de la revisión 1 están bien aplicadas. La nota coincide con lo demostrado y con lo revisado. **No encontré errores matemáticos.** Las observaciones de abajo son menores.

## (1) Teorema 3

| # | Afirmación (PRUEBA_2.md, línea) | Veredicto | Detalle |
|---|---|---|---|
| 1a | Regla: proyección radial q = e/‖e‖_H sobre el borde del hexágono y vértice elegido con peso baricéntrico (l. 21) | **Correcta** | ‖e‖_H = (2/√3)cos(φ−π/6) coincide con el calibre max_j⟨e, n_j⟩/(√3/2). Los pesos π_k = sin(π/3−φ)/(sin(π/3−φ)+sin φ) están en [0,1] y ‖e‖_H·q = e, con error < 10⁻¹² en 2·10⁵ ángulos. |
| 1b | E[Y\|X] = X (l. 22–23, 35) | **Correcta** | λ·E[u_I m \| Θ] = ‖e‖_H Σ_K π_K w_K = e(Θ), porque s_K u_{i_K} = w_K. Con E[ζ\|m, Θ, R] = m (núcleo con aleatoriedad nueva) sale E[Y\|X] = λR·E[u_I m\|Θ] = R e(Θ). Verificado para λ = √3; 1,75; 1,9. |
| 1c | Dado I, \|m\| ~ (2/(√3λ))cos ψ con ψ ~ U[0, π/6]; S simétrico e independiente de \|m\| y de R; P(I=i) = 1/3 (l. 24–28) | **Correcta** | Rehíce la cuenta por integración en θ. Un vértice recibe peso π_k(φ) desde su sector y 1−π_k(φ) desde el sector anterior. Como π_k(φ)+π_k(π/3−φ) = 1 y ψ = \|φ−π/6\| es invariante por φ ↦ π/3−φ, la densidad de ψ dado el vértice es uniforme. Resultado: P(vértice) = 1/6 exacto y la función de distribución de ψ \| vértice coincide con la uniforme con error 2·10⁻¹⁶. La simetría antipodal da S simétrico dado (I, \|m\|). |
| 1d | Lema 4: ±(2/3)cos ψ ≤cx cos U, con U ~ U[0, 2π) (l. 29–33) | **Correcto** | **Qué U:** uniforme en [0, 2π), así que cos U tiene ley arcoseno en [−1, 1]. Para leyes simétricas de media 0 alcanza comparar E(·−k)₊ para k ≥ 0. L y H (en la nota, K) llevan el mismo factor 1/2 omitido, así que la comparación es consistente. Fórmulas cerradas de L y H: coinciden con la integración directa (error 8·10⁻¹²). Rango de (2/3)cos ψ: [1/√3, 2/3]. Media: 2/π = E\|cos U\|, por eso k ≤ 1/√3 sale por Jensen. D′ = 3arccos(3k/2) − arccos k (lo derivé a mano y lo verifiqué numéricamente). D″ ≤ 3/√5 − 9/2 < 0 en [1/√3, 2/3], así que D es cóncava y el mínimo está en un extremo. D(1/√3) = 0,171844 y D(2/3) = 0,184644. Barrido a 40 dígitos en 4001 strikes: H − L ≥ 0, con igualdad sólo en k = 0 (es el caso justo, E\|m\| = E\|cos U\|) y en k = 1 (ambos 0). Cerca de 0, H − L ≈ k²/π (mínimo 2·10⁻⁸ en k = 1/4000). |
| 1e | Escala para λ > √3 (l. 19) | **Correcta** | m_λ = (√3/λ)m_{√3}. Para Z simétrica y c ∈ [0, 1], cZ ≤cx Z, por Jensen: φ(cZ) ≤ cφ(Z) + (1−c)φ(0) y φ(0) ≤ Eφ(Z). Verificado con stop-loss para c = √3/1,9. |
| 1f | Strassen y pegado (l. 34–35) | **Correcto, en la dirección correcta** | Strassen 1-D se aplica a m ≤cx ζ, donde m es la variable menor (la media condicional). Da un núcleo martingala K(m, dζ) con ∫K(m,·) L(m)(dm) = ley de cos U. **Pegado:** la ley de m dado I = i es la misma para las tres rectas, así que basta un único núcleo. Se sortea ζ con aleatoriedad independiente de (R, Θ, I, S) dado m. Entonces, dado I = i, ζ ~ cos U es independiente de R, y g = Rζ ~ R cos U ~ N(0, 1). La ley de (I, g) es "I uniforme y g ~ N(0,1) independiente", que es exactamente la de la mezcla Y_λ = λu_I g. La martingala es la de 1b. La medibilidad del núcleo es la estándar (desintegración). |
| 1g | "Sólo si" (l. 17) | **Correcta** | ≤cx implica (1.7) con φ = \|ξ·x\| (JP, Teorema 1.1), y la Prop. 1(a) da λ ≥ √3. No hace falta nada más. |
| 1h | Caso λ = √3 exacto (l. 12–13) | **Correcto** | El Lema 4 no necesita holgura: la igualdad en k = 0 está permitida. La versión racional (Σ = diag(1, 1/3), covarianzas 3·[[1,0],[0,0]], (3/4)·[[1,1],[1,1]], (3/4)·[[1,−1],[−1,1]]) sale de M = diag(1, 1/√3). Numéricamente, en λ = √3 las funciones \|x·e(π/6)\| y el calibre del hexágono dan brecha 0 (dentro del error de cuadratura, 5·10⁻⁶). Es lo esperado: son las direcciones justas de (1.7). |
| 1i | Observación sobre funciones sublineales (l. 37) | **Correcta como esbozo** | La identidad per(K)/(2π) ≤ (λ/(3π))Σ ancho_K(u_i) sale de E R = √(π/2) y E\|g\| = √(2/π). La reducción a segmentos vía zonoides es válida en el plano. Que la nota la marque como "sketch" es adecuado. |

## (2) Corolario 2′ (PRUEBA.md, nota cor:pd)

**Correcto, verificado en forma exacta con mi código.**
- 𝒴 − PᵀP: los seis menores principales líderes son > 0 en ℚ(√3) (0,0646; 0,316; 1,102; 0,0201; 0,0337; 0,000217).
- Σ tr(Y_iΣ_i) = 761/400 + (22421/1444)δ.
- La desigualdad < 2 + 2δ vale exactamente para δ < 4693/651100. Lo rehice a mano: y = 761/1200 y y/λ² = 761/4332.
- La cadena de dualidad tr(ΛΣ) ≤ tr(PᵀΛPΓ) ≤ tr(𝒴Γ) usa Λ ⪰ 0, PΓPᵀ − Σ ⪰ 0, 𝒴 − PᵀΛP ⪰ 0 y Γ ⪰ 0. Es correcta.
- El lado del orden convexo (sumar N(0, δI) independiente a los dos lados) es correcto.

## (3) Índice independiente (PRUEBA_2 l. 48–52; nota prop:indep)

**Correcta, también con corrimientos.**
- Con I independiente de X y uniforme: E[Y\|X] = Σx_i/3 + (λ/3)U h(X), y Σx_i/3 = 0.
- Uh = (3/λ)X da h = (2/λ)UᵀX + τn, con n = (1,−1,1)/√3 y Un = 0. El núcleo tiene dimensión 1 porque U tiene rango 2.
- El término cruzado se anula porque nᵀUᵀ = 0, y E\|UᵀX\|² = tr G = 3. Entonces Σ E h_i² = 12/λ² + Eτ².
- Por Jensen condicional dado (X, I=i), y como X \| I=i ~ N(0, I), vale E h_i² ≤ E[g² \| I=i] = 1. Por lo tanto λ ≥ 2.
- La cota es justa: en λ = 2, h = UᵀX es admisible.
- Verificado en forma simbólica.

## (4) Lean: `lean/CertificadoFarkas.lean`

**Compila y es fiel al certificado.**
- Lo compilé con `lake env lean` sobre una copia en el scratchpad, con `#print axioms` agregado al final: 58 s, sin errores.
- `#print axioms` da `[propext, Classical.choice, Quot.sound]`.
- `#check` del enunciado: ∀ R : Matrix (Fin 3) (Fin 3) ℝ, R.PosSemidef → (∀ i, R i i = 1) → ¬(W * R * Wᵀ − Sig).PosSemidef.

**Fidelidad.**
- W = [p_iλv_i], con p_i = 1/3, λ = 19/10 y v = (1,0), (1/2,1/2), (−1/2,1/2). Son las Mu_i en coordenadas racionales: Mu₃ = (−1/2, 1/2).
- Sig = diag(1, 1/3) = MMᵀ.
- Las hipótesis sobre R (PSD y diagonal 1) son exactamente las matrices de correlación.
- La prueba usa vᵀRv ≥ 0 con v = (1,−1,1) y las entradas (1,1) y (2,2). Eso es el certificado Λ′ = diag(1,3) con la brecha 39/200.

**Lo que queda en papel para pasar de (1.5) a este enunciado:**
- (i) Invariancia por la transformación lineal M: Σ ⪯ PΓPᵀ ⇔ MΣMᵀ ⪯ P(I₃⊗M)Γ(I₃⊗M)ᵀPᵀ, y los bloques pasan a λ²(Mu_i)(Mu_i)ᵀ.
- (ii) **Forma de los Γ factibles.** Si Γ ⪰ 0 tiene bloques diagonales λ²v_iv_iᵀ, para x ⊥ v_i vale xᵀΓ_ii x = 0. Entonces Γ anula el vector con x en el bloque i, así que Γ_ij = λ²R_ij v_iv_jᵀ. R es PSD (Gram restringido a los vectores (a_iv_i/\|v_i\|²)) con R_ii = 1, por normalización y porque v_i ≠ 0.
- (iii) PΓPᵀ = WRWᵀ.
- (iv) La formalización vale sólo para λ = 19/10, no para todo λ < 2 ni para el Corolario 2′. La nota (§Methods) y PRUEBA_2 §3 lo dicen correctamente.

## (5) Numérica independiente en λ = 1,75 y λ = √3

**Simulación del acoplamiento nuevo.**
- Construí un núcleo de Strassen explícito: un LP de transporte martingala (HiGHS) entre m̂, la ley de m discretizada en 120 átomos por medias de celdas (m̂ ≤cx m), y cos U discretizado en 720 átomos.
- **El LP es factible en λ = √3 y en 1,75.**
- Muestreo: X → regla → celda de ψ → átomo b con el núcleo → U uniforme en la celda b. Así ζ = cos U tiene ley **exacta** y E[ζ \| m̂] = m̂. El único sesgo es \|m̂ − m\| ≤ 0,0014, por discretización.
- Con 4·10⁵ muestras:
  - P(I=i) ≈ 1/3;
  - KS de g\|I contra N(0,1) y de ψ\|I contra U[0, π/6]: todos con p > 10⁻³;
  - E[Y−X \| celda] en 60 celdas polares: máx \|z\| = 3,7 en λ = √3 y 2,2 en 1,75, compatible con 120 tests.

**Funciones convexas de prueba** (cuadratura determinista, error ~10⁻⁵): todas dan Eφ(Y) − Eφ(X) ≥ 0, en λ = √3 y en 1,75. Incluyen la proyección justa, la norma, (\|x\|−c)₊, el calibre del hexágono y su parte positiva, y el testigo de Zenodo. **Búsqueda adversarial** sobre máximos de 6 afines (pendiente máxima 1):
- λ = √3 y λ = 1,75: mínimo −0,000000, o sea 0 dentro del error. El ínfimo es 0, por las afines.
- Control λ = 1,70 < √3: −0,0165, una violación detectada.

## (6) Nota (`nota/main.tex`) contra lo demostrado

- **Etiquetas.**
  - Prop. `prop:fam`, Teorema `thm:main` y Corolario `cor:pd` dicen "proved; reviewed": correcto (revisión 1 más esta).
  - `thm:sharp`, `lem:arcsine` y `prop:indep` dicen "not yet reviewed". Con esta revisión **pueden pasar a "reviewed"**. Hay que actualizar también el recuadro DRAFT (l. 38) y la frase de la l. 159 ("subject to the pending review").
  - `rem:homog` es un "sketch": adecuado.
- **Atribución a Guéant (l. 31, 49): correcta.** Su Teorema 4 da cx ⇔ (1.7) para n = 2 y en cualquier dimensión. Después de la prueba dice que (1.5) "is also necessary", y en la conclusión: "The case of mixtures with n ≥ 3 … remains open".
- **La l. 49 sobre JP**, "remark that they could not exhibit an example where the necessary condition holds and the sufficient one fails": fiel al original.
- **Zenodo.** La bib dice "version 1.1.0-candidate", que coincide con la API de Zenodo (consultada el 2026-12-03). El README del proyecto dice "v1.1.0": conviene unificar.
- **Declaración de IA (l. 164–165): correcta y completa.**
  - Nombra la herramienta y sus usos (ideas, literatura, cómputos, Lean, redacción).
  - Aclara que las revisiones internas fueron hechas por agentes de IA y que no hubo árbitro humano.
  - Dice que el autor todavía no leyó el borrador y que la IA no es autora.
  - Es consistente con la regla de autoría del proyecto.
- **Matemática de la nota.** Las pruebas de `thm:sharp`, `lem:arcsine`, `prop:indep` y `cor:pd` coinciden con PRUEBA/PRUEBA_2 y con lo verificado arriba. No encontré afirmaciones que excedan lo demostrado. El abstract y §Open son coherentes: Q2 sigue abierta y la evidencia del LP está marcada como débil.

## Correcciones de la revisión 1 en PRUEBA.md

| Pedido | Estado |
|---|---|
| Reformular la cita de JP (l. 15) | **Aplicado**: separa (1.7)-contra-(1.5), ya resuelto por Zenodo, de Q1, y atribuye Q1 a Guéant y Zenodo con citas literales. |
| Marcar la l. 79 como heurística | **Aplicado**, y respaldado por el argumento de varianza de PRUEBA_2, que verifiqué en (3). |
| Robustez con δI | **Aplicado** como Corolario 2′, con la cota exacta 4693/651100, verificada en (2). |
| Cota π/√3 justa para la construcción 1 | **Aplicado** (α+β máximo = π/(√3λ); 1,0077 en λ = 1,8). |

## Observaciones menores
- PRUEBA_2 l. 30 llama H a la función de stop-loss y la nota la llama K. Es inofensivo, pero conviene unificar.
- PRUEBA.md, §4 "Qué queda abierto", 1.ª viñeta: después de esta revisión, "[D, sin revisión]" puede pasar a "[D, revisado]".

## Archivos
- `revision_2.md` (este archivo)
- `experimentos/revision_2.py`
- `experimentos/revision_2_salida.txt`
