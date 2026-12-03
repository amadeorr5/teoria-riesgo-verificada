# Revisión independiente — Proyecto 20 (inf-convolución de ΛVaR con Λ no monótona)

Fecha: 2026-12-03. Revisión adversarial e independiente, sin usar código del proyecto. Script: `experimentos/revision.py`, todo en racionales exactos.

Fuentes leídas:
- Liu–Schied, arXiv:2511.00717v1: fuente TeX y PDF compilado. Leí §2, §3 (Teorema 1), §5 (Teorema 3, Proposición 8, corolario) y §7.
- Liu–Tsanakas–Wei, Finance Stoch. 30 (2026): versión publicada en City Research Online, §2–§3.1.
- Bellini–Liebrich, arXiv:2608.07122: búsqueda de "inf-convolution", "capacity" y "Schied".

## (1) El paper: definiciones y pregunta

| Punto | Lo que dice el paper | ¿Coincide con TEOREMA.md? |
|---|---|---|
| ΛVaR^w | (2.1): ΛVaR^w(X) = inf{x ∈ ℝ : w(X>x) ≤ Λ(x)}, para Λ: ℝ → [0,1] cualquiera, con inf ∅ = ∞. No pide continuidad. También define ΛVaR^{+,w}(X) = sup{x : w(X>x) ≥ Λ(x)}. | Sí (l.11). |
| Capacidad | Creciente, w(∅) = 0, w(Ω) = 1. Es "continua" si w(Aₙ) → 0 cuando Aₙ ↓ ∅. | Sí (l.10). |
| 𝓗 | Todas las Λ: ℝ → (0,1), sin monotonía ni continuidad; λ⁻ = inf Λ. 𝓗_I y 𝓗_D son las crecientes y las decrecientes; 𝓗_I* permite el valor 1. | Sí (l.12). |
| Inf-convolución | inf{Σρᵢ(Xᵢ) : (X₁,…,Xₙ) ∈ 𝒳ⁿ, ΣXᵢ = X}, con 𝒳 ⊇ 𝒳₀ (las acotadas) sin especificar. Cualquier asignación vale: no hay restricción de comonotonía. | Sí (l.13). Las asignaciones del Lema 3 son acotadas, y el Lema 1 vale para asignaciones arbitrarias, así que la elección de 𝒳 no afecta. |
| Resultado monótono | **Proposición 8** del PDF (no "Prop. 5.2"): para Λᵢ ∈ 𝓗 con λᵢ⁻ > 0 y wᵢ continuas, □ΛᵢVaR^{wᵢ}(X) = inf{x : {X>x} ∈ 𝒜_x^{Λ,w}}. Si todas las Λᵢ ∈ 𝓗_I (o todas ∈ 𝓗_D), el resultado es una ΛVaR^w. | La numeración está mal: el paper numera globalmente. En el PDF son la **Proposición 8** y el **Teorema 3** (no "Teorema 5.1"). Hay que corregir TEOREMA l.14, 81, 91; README l.9; INTENTOS l.10. |
| Pregunta | §7 (Conclusión): "whether this property holds for non-monotone Λ remains an open question and warrants further investigation". En §5, tras la Prop. 8, es todavía más explícito: "it is not clear whether the inf-convolution of ΛVaR^w for general Λ functions is still of the form ΛVaR^w or not". | La cita es correcta. Sugiero agregar la segunda, que es exactamente lo que el Teorema 1 contesta. |

**Convenciones alternativas (las probé todas):**
- **Extremos de las jorobas.** Con intervalos [·], (·), [·) y (·] en Λ₁ y Λ₂, los cuatro valores no cambian: (11, 101, 100,5, 10,5). Las ventanas [10,5; 11) y [100,5; 101) caen lejos de los extremos.
- **Forma de la representación.** El argumento de anidamiento también excluye otras tres formas. En todas el razonamiento es el mismo: se compara la aceptación de A y de B en un x común de la ventana abierta.
  - **Desigualdad estricta** (w(X>x) < Λ(x)): da w(B) < w(A) y w(A) < w(B), igual que antes.
  - **Eventos {X ≥ x}:** las ventanas pasan a (10,5; 11] y siguen sirviendo.
  - **Forma con sup** (ΛVaR^{+,w}). Con ρ(X_B^{10,5}) = 10,5, ningún x > 10,5 es aceptable; eso da Λ > 0 en [11, ∞) y w(B) < Λ en (10,5; 11). Con ρ(X_A^{10,5}) = 11 hay x ↑ 11 con w(A) ≥ Λ(x) > w(B). En 100,5 sale lo opuesto. Entonces **ρ tampoco es una ΛVaR^{+,w}**. Es un refuerzo gratis que vale la pena anotar.

## Veredictos por afirmación

| # | Afirmación | Veredicto |
|---|---|---|
| 2a | Costos c_E(u) (l.40–46) | **Correctos.** Mochila fraccionaria exacta. c_Ω(1/5) = 3/5 > 1/5 = max Λ₂, así que Ω nunca se puede cubrir. |
| 2b | Lema 1 (l.48) | **Correcto.** {X > x₁+x₂} ⊆ E₁ ∪ E₂; E∖E₁ ⊆ E₂; F = E∩E₁ cumple ℙ₁(F) ≤ Λ₁(x₁); c_E es decreciente. Los conjuntos S_A = [0,2] ∪ [100,102] y S_B = [0,2] ∪ [10,12] salen exactos. |
| 2c | ρ(10,5 + ½·1_A) ≥ 11 y ρ(100,5 + ½·1_B) ≥ 101 (Lema 2) | **Correctos; los valores son = 11 y = 101.** Lo comprobé de dos maneras independientes. (i) Con la fórmula de la Prop. 8, que vale con las hipótesis del ejemplo. (ii) Desde la definición de ΛVaR, sobre 20 000 asignaciones simples al azar más todas las asignaciones "de joroba" con a lo sumo 4 subceldas: el mínimo hallado es exactamente 11 y 101. La elección de xᵢ factibles con xᵢ < ρᵢ + η es correcta aunque el conjunto factible no sea una semirrecta. |
| 2d | ρ(100,5 + ½·1_A) ≤ 100,5 y ρ(10,5 + ½·1_B) ≤ 10,5 (Lema 3) | **Correctos y exactos.** ℙ₁(E₁) = 1/5 y ℙ₂(A∖E₁) = 1/10 = Λ₂(100). ℙ₁(E₁) = 1/10 = Λ₁(10) y ℙ₂(B∖E₁) = 3/16 ≤ 1/5 = Λ₂(½). Por la fórmula, los valores son exactamente 100,5 y 10,5. |
| 3 | Anidamiento e imposibilidad (l.74–81) | **Correcto.** Paso 1: si Λ(x₀) = 1, entonces ρ ≤ x₀ en todo X, pero ρ(X_A^c) ≥ c (Ω no se cubre); lo verifiqué en c ∈ [−50, 300]. Paso 2: el ínfimo ≥ 11 implica w(A) > Λ(x) en toda la ventana [10,5; 11). Paso 3: el ínfimo ≤ 10,5, junto con Λ < 1, da x ∈ [10,5; 11) con w(B) ≤ Λ(x). Entonces w(B) < w(A), y en 100,5 sale lo opuesto. La prueba sólo usa cuatro valores de ρ y la cota ρ(X_A^c) ≥ c, así que vale para **toda** Λ: ℝ → [0,1] y toda capacidad. Intenté construir un (Λ, w) que los represente: 450 candidatos al azar (Λ escalonada con 12 saltos en una grilla de 1/20; formas con inf, inf estricto y sup) y ninguno reproduce (11, 101, 100,5, 10,5). Esto es sólo ilustrativo: el argumento es general. La frase de l.81 ("los S_E son conjuntos de nivel superior de una sola Λ y están anidados") es correcta y es exactamente lo que usa la prueba. |
| 4 | Hipótesis del paper (l.29, 91) | **Se cumplen todas las de la Prop. 8 salvo la monotonía.** ℙ₁ y ℙ₂ son no atómicas (densidad constante por celda en [0,1)) y equivalentes (todas las celdas tienen masa positiva bajo ambas). Λᵢ: ℝ → (0,1), así que Λᵢ ∈ 𝓗 (𝓗 no pide continuidad), con λᵢ⁻ = 1/100 > 0. Las probabilidades son capacidades continuas. También se cumplen las de LTW, Teorema 3.1 (0 < λᵢ⁻ ≤ λᵢ⁺ < 1). |
| 5 | Variante de 4 puntos con agentes idénticos (l.85–89) | **Correcta.** La calculé con el Teorema 3 del paper por enumeración: ρ(X_A^{20,5}) = 21, ρ(X_B^{20,5}) = 20,5, ρ(X_A^{100,5}) = 100,5 y ρ(X_B^{100,5}) = 101. Ω no se puede cubrir. Las hipótesis de la Prop. 8 se cumplen: en Ω finito toda capacidad es continua, y λ⁻ = 1/10. La w no es subaditiva (verificado). El espacio es atómico, así que es una variante, no el caso no atómico. La observación sobre capacidades maxitivas idénticas (l.89) es un comentario heurístico; no la verifiqué. |
| 6 | Consecuencia para Liu–Tsanakas–Wei (l.15, 93) | **Correcta como "parcial", con un matiz.** LTW §3.1, tras su Teorema 3.1 (fórmula semiexplícita), dicen textualmente: "it is unclear what the inf-convolution of multiple ΛVaR under general heterogeneous beliefs is, leaving it as an open problem deserving further study". La cita del proyecto es exacta. Su pregunta no es literalmente "¿es una ΛVaR?", sino "¿qué es?", y la fórmula semiexplícita ya existe. Pero Liu–Schied la leen así (tras la Prop. 8: "It provides an answer to a question posed in Section 3 of [LSW24] by showing that … is of the form ΛVaR^w"). Con esa lectura, el ejemplo es una respuesta negativa para Λ no monótonas. Recomiendo decirlo así: "en la lectura de Liu–Schied". |
| 7 | Novedad (README l.20–24) | **Sin trabajo previo que lo resuelva.** arXiv:2511.00717 sigue en v1 (API de arXiv, 03/12/2026). OpenAlex le da una sola cita, Bellini–Liebrich (arXiv:2608.07122), que menciona a Liu–Schied sólo por los Λ-cuantiles bajo capacidades y no trata la inf-convolución. Los que citan a LTW son cinco trabajos de 2025–2026 sobre otros temas (seguros óptimos, cuantiles robustos, métodos numéricos), más Liu–Schied y Bellini–Liebrich. |

## Observaciones menores
- Numeración: "Prop. 5.2" debe ser Proposición 8, y "Teorema 5.1" debe ser Teorema 3 (PDF de arXiv v1; el paper numera globalmente).
- Conviene agregar al Teorema 1 que ρ tampoco es una ΛVaR^{+,w} (ver (1)), y que el resultado no depende de las convenciones de extremos.
- TEOREMA l.36: "{ΛVaR^w : Λ ∈ 𝓗, w capacidad} no es cerrada bajo inf-convolución". Es correcto, porque los ρᵢ del ejemplo tienen Λᵢ ∈ 𝓗 y el resultado no es ΛVaR^w para ninguna Λ.

## Conclusión
El Teorema 1 es correcto, con un ejemplo que cumple todas las hipótesis de la Prop. 8 salvo la monotonía. Responde negativamente la pregunta de §5 y §7 de Liu–Schied. Los cuatro valores son exactos (no sólo cotas) y la imposibilidad es robusta: no depende de la convención de extremos, de desigualdades estrictas, de {X ≥ x} ni de la forma con sup. Lo único que hay que corregir es la numeración de las citas y precisar la lectura del problema de LTW.
