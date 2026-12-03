# Proyecto 13 — Dados cargados: distancia L¹ mínima de p∗q a la uniforme (Metya–Mukherjee, Conj. 4.7)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas, buscar literatura y llevar la demostración a Lean.

Etiquetas: **[D]** demostrado en papel · **[L]** verificado en Lean · **[N]** numérico · **[C]** conjetura.

## 1. Enunciado

S. Metya, S. Mukherjee, *Approximate uniformity in finite convolution models*, arXiv:2609.38243 (v. del 01/10/2026), §4.

Sean p y q leyes en {0,…,n−1} y u la uniforme en {0,…,2n−2}.
- **Conjetura:** min ‖p∗q − u‖₁ = 1/(2n−1) para n ≥ 3.
- La cota superior la alcanzan p = ½(1,0,…,0,1) y q = (t,2,…,2,3−t)/(2n−1), con t ∈ [1,2].
- El paper dice explícitamente: "a lower bound still needs to be proven".

## 2. Resultado: cota inferior a menos de un factor 0,928 [D][L]

**Teorema.** Para todo n ≥ 2 y todas las leyes p, q en {0,…,n−1},

  ‖p∗q − u‖₁ ≥ (4√3 − 6)/(2n − 1) ≈ 0,9282/(2n − 1).

*Prueba.*
- Sean r = p∗q y m = 2n − 1.
- Como Σ(r_k − u) = 0, la norma L¹ es el doble del déficit total, y también vale L¹ ≥ 2|r_k − u| para cada k.
- Sean a = r₀ = p₀q₀, b = r_{2n−2} = p_{n−1}q_{n−1} y c = r_{n−1} ≥ p₀q_{n−1} + p_{n−1}q₀ ≥ 2√(ab).
- Sean α = (u − a)⁺, β = (u − b)⁺ y κ = 2√3 − 3. Si L¹ < 2κu, entonces:
  - α + β < κu, de donde ab ≥ (u−α)(u−β) ≥ u(u − α − β) > (1−κ)u²;
  - c < (1+κ)u.
- Pero 4(1−κ) = (1+κ)² justamente cuando κ = 2√3 − 3, así que 4ab > c², lo que contradice c ≥ 2√(ab). ∎

Lean: `lean/CotaInferior.lean`, `DadosCargados.cota_inferior`, sin `sorry` y con axiomas estándar. El enunciado es para p, q: ℕ → ℝ no negativas que suman 1 en range n, con la convolución definida como suma doble.

**La constante es exacta en n = 2 [D].** Con p = q = (s, 1−s) y s = (3−√3)/3 se tiene 1−s = √3/3, así que r = (s², 2s(1−s), 1/3). Como s² = (4−2√3)/3 y 2s(1−s) = (2√3−2)/3, la distancia es ‖r − u‖₁ = (1/3 − s²) + (2s(1−s) − 1/3) = (4√3−6)/3, exactamente la cota. En n = 2 el teorema no se puede mejorar. Por eso la conjetura (mínimo 1/(2n−1)) empieza en n = 3.

**Alcance.**
- La cota sólo usa tres coordenadas (los extremos y el centro).
- Agregar la masa de los bloques laterales no la mejora: la relajación por bloques de `exp02` también da exactamente 0,928203·u para n ≥ 4 [N]. Para llegar a 1 hace falta información fina de las coordenadas interiores.

## 3. Evidencia numérica para la conjetura [N]

- `exp01`: LP alternados (q dado p, y p dado q) con 150 arranques más perturbaciones, para n = 3,…,10.
  - El mínimo hallado nunca queda por debajo de 1/(2n−1). Los cocientes van de 1,00003 a 1,09; el método se degrada con n.
  - Los mejores puntos son las dos familias del paper (p o q de la forma (1,2,…,2)/(2n−1)).
- No apareció ningún contraejemplo.
- La revisión independiente del 03/12/2026 (`experimentos/revision.py`, Powell con muchos arranques) da un mínimo de L¹·(2n−1) igual a 1,0000 para n = 3,…,7.

## 4. Lo que sigue abierto [C]

La conjetura misma: cerrar la brecha entre 0,928 y 1.
- Posibles caminos: el certificado dual del LP en q para p fijo, parametrizado por (p₀, p_{n−1}), o usar más coordenadas: r₁ ≥ p₀q₁ + p₁q₀ y análogas.

## 5. Novedad

- El paper no da ninguna cota inferior para este problema.
- En OpenAlex no hay citas del preprint (02/12/2026).
