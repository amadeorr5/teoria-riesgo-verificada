/-
Proyecto 09 — Contraejemplo a la Conjetura 5.3 de Niakh (Eur. Actuar. J. 15(1), 2025;
arXiv:2303.05421): estática comparativa en orden convexo de las reglas AFPO.

Participantes con desutilidades potencia v₁(x) = x²/2, v₂(x) = x³/3 (σ₁ = 1, σ₂ = 2 = 2σ₁:
la familia de la Proposición 5.4 del paper). Con a = α₁/α₂, la condición de Borch
α₁ v₁'(h₁) = α₂ v₂'(h₂) y el reparto total h₁ + h₂ = s dan la regla del paper (ec. (h2))
  h₂(s) = √(a s + (a/2)²) − a/2,   h₁(s) = s − h₂(s),
y a queda fijado por la justicia actuarial E h₂(S) = E X₂.

Leyes:  S  ∈ {2, 12, 72} con probabilidades (1/4, 7/10, 1/20),
        S̃ ∈ {2, 72}     con probabilidades (17/20, 3/20);   E S = E S̃ = 25/2,
        E X₁ = E X̃₁ = 39/4, E X₂ = E X̃₂ = 11/4.

Se certifica:
 * `borch`: la regla cumple a·h₁ = h₂² y h₂ ≥ 0 (es la condición de Borch);
   `borch_unica`: es la única raíz no negativa.
 * `justa_S`, `justa_St`: con a = 1 (para S) y ã = 25/12 (para S̃) la regla es justa;
   `peso_unico_S`, `peso_unico_St`: son los únicos pesos que la hacen justa.
 * `S_le_cx_St`: S ≤_cx S̃ (para toda φ convexa en ℝ).
 * `falla_participante_2`, `falla_participante_1`: NO vale h_i(S) ≤_cx h̃_i(S̃) para i = 1, 2.
Fuera de Lean queda sólo el teorema de Borch (Pareto óptimo ⇔ condición de Borch), que es el
Teorema 2.3 del paper, y la lectura de E[·] para leyes finitas como suma ponderada.
-/
import Mathlib

namespace AFPO

/-- Regla de Borch del participante 2 con peso relativo a = α₁/α₂ (σ₁ = 1, σ₂ = 2). -/
noncomputable def h2 (a s : ℝ) : ℝ := Real.sqrt (a * s + (a / 2) ^ 2) - a / 2

/-- Regla del participante 1: lo que queda de s. -/
noncomputable def h1 (a s : ℝ) : ℝ := s - h2 a s

/-- Esperanza bajo la ley de S. -/
noncomputable def ES (f : ℝ → ℝ) : ℝ := 1/4 * f 2 + 7/10 * f 12 + 1/20 * f 72

/-- Esperanza bajo la ley de S̃. -/
noncomputable def ESt (f : ℝ → ℝ) : ℝ := 17/20 * f 2 + 3/20 * f 72

/-- Orden convexo entre dos leyes finitas, dadas por su operador de esperanza. -/
def CxLe (E₁ E₂ : (ℝ → ℝ) → ℝ) : Prop :=
  ∀ φ : ℝ → ℝ, ConvexOn ℝ Set.univ φ → E₁ φ ≤ E₂ φ

/-! ### La regla de Borch -/

lemma sq_sqrt' {a s : ℝ} (ha : 0 ≤ a) (hs : 0 ≤ s) :
    Real.sqrt (a * s + (a / 2) ^ 2) ^ 2 = a * s + (a / 2) ^ 2 :=
  Real.sq_sqrt (by positivity)

/-- Condición de Borch: α₁ v₁'(h₁) = α₂ v₂'(h₂) con v₁'(x) = x, v₂'(x) = x², a = α₁/α₂. -/
theorem borch {a s : ℝ} (ha : 0 ≤ a) (hs : 0 ≤ s) :
    a * h1 a s = h2 a s ^ 2 ∧ 0 ≤ h2 a s := by
  have hq := sq_sqrt' ha hs
  refine ⟨?_, ?_⟩
  · unfold h1 h2; nlinarith [hq]
  · unfold h2
    have : a / 2 ≤ Real.sqrt (a * s + (a / 2) ^ 2) := by
      apply Real.le_sqrt_of_sq_le; nlinarith [mul_nonneg ha hs]
    linarith

/-- La raíz no negativa de u² = a(s − u) es única: es h₂. -/
theorem borch_unica {a s u : ℝ} (ha : 0 ≤ a) (hs : 0 ≤ s) (hu : 0 ≤ u)
    (h : u ^ 2 = a * (s - u)) : u = h2 a s := by
  unfold h2
  have : Real.sqrt (a * s + (a / 2) ^ 2) = u + a / 2 := by
    rw [Real.sqrt_eq_iff_mul_self_eq (by positivity) (by positivity)]
    nlinarith [h]
  linarith

/-- h₂(s; a) es estrictamente creciente en el peso a, para s > 0. -/
theorem h2_strictMono {a a' s : ℝ} (ha : 0 < a) (haa : a < a') (hs : 0 < s) :
    h2 a s < h2 a' s := by
  obtain ⟨b1, p1⟩ := borch ha.le hs.le
  obtain ⟨b2, p2⟩ := borch (ha.trans haa).le hs.le
  unfold h1 at b1 b2
  set u := h2 a s
  set w := h2 a' s
  by_contra hc
  rw [not_lt] at hc
  -- w ≤ u; de u² = a(s-u) y w² = a'(s-w)
  have hu_lt : u < s := by
    by_contra h'; rw [not_lt] at h'
    have : a * (s - u) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos ha.le (by linarith)
    have hu0 : u ^ 2 ≤ 0 := by linarith
    have : u = 0 := by nlinarith
    linarith
  have h1' : a * (s - u) < a' * (s - u) := mul_lt_mul_of_pos_right haa (by linarith)
  have h2' : a' * (s - u) ≤ a' * (s - w) :=
    mul_le_mul_of_nonneg_left (by linarith) (ha.trans haa).le
  have : u ^ 2 < w ^ 2 := by linarith
  nlinarith

/-! ### Valores explícitos -/

lemma sqrt_of_sq {x y : ℝ} (hy : 0 ≤ y) (h : x = y ^ 2) : Real.sqrt x = y := by
  rw [h, Real.sqrt_sq hy]

lemma h2_1_2 : h2 1 2 = 1 := by
  unfold h2; rw [sqrt_of_sq (y := 3/2) (by norm_num) (by norm_num)]; norm_num
lemma h2_1_12 : h2 1 12 = 3 := by
  unfold h2; rw [sqrt_of_sq (y := 7/2) (by norm_num) (by norm_num)]; norm_num
lemma h2_1_72 : h2 1 72 = 8 := by
  unfold h2; rw [sqrt_of_sq (y := 17/2) (by norm_num) (by norm_num)]; norm_num
lemma h2_t_2 : h2 (25/12) 2 = 5/4 := by
  unfold h2; rw [sqrt_of_sq (y := 55/24) (by norm_num) (by norm_num)]; norm_num
lemma h2_t_72 : h2 (25/12) 72 = 45/4 := by
  unfold h2; rw [sqrt_of_sq (y := 295/24) (by norm_num) (by norm_num)]; norm_num

/-! ### Justicia actuarial y unicidad de los pesos -/

theorem media_S : ES id = 25/2 := by unfold ES; norm_num
theorem media_St : ESt id = 25/2 := by unfold ESt; norm_num

theorem justa_S : ES (h2 1) = 11/4 ∧ ES (h1 1) = 39/4 := by
  unfold ES h1; rw [h2_1_2, h2_1_12, h2_1_72]; norm_num

theorem justa_St : ESt (h2 (25/12)) = 11/4 ∧ ESt (h1 (25/12)) = 39/4 := by
  unfold ESt h1; rw [h2_t_2, h2_t_72]; norm_num

/-- a = 1 es el único peso positivo que hace justa la regla para S. -/
theorem peso_unico_S {a : ℝ} (ha : 0 < a) (hj : ES (h2 a) = 11/4) : a = 1 := by
  rcases lt_trichotomy a 1 with h | h | h
  · have e1 := h2_strictMono ha h (by norm_num : (0:ℝ) < 2)
    have e2 := h2_strictMono ha h (by norm_num : (0:ℝ) < 12)
    have e3 := h2_strictMono ha h (by norm_num : (0:ℝ) < 72)
    rw [h2_1_2] at e1; rw [h2_1_12] at e2; rw [h2_1_72] at e3
    unfold ES at hj; linarith
  · exact h
  · have e1 := h2_strictMono one_pos h (by norm_num : (0:ℝ) < 2)
    have e2 := h2_strictMono one_pos h (by norm_num : (0:ℝ) < 12)
    have e3 := h2_strictMono one_pos h (by norm_num : (0:ℝ) < 72)
    rw [h2_1_2] at e1; rw [h2_1_12] at e2; rw [h2_1_72] at e3
    unfold ES at hj; linarith

/-- ã = 25/12 es el único peso positivo que hace justa la regla para S̃. -/
theorem peso_unico_St {a : ℝ} (ha : 0 < a) (hj : ESt (h2 a) = 11/4) : a = 25/12 := by
  rcases lt_trichotomy a (25/12) with h | h | h
  · have e1 := h2_strictMono ha h (by norm_num : (0:ℝ) < 2)
    have e3 := h2_strictMono ha h (by norm_num : (0:ℝ) < 72)
    rw [h2_t_2] at e1; rw [h2_t_72] at e3
    unfold ESt at hj; linarith
  · exact h
  · have e1 := h2_strictMono (by norm_num) h (by norm_num : (0:ℝ) < 2)
    have e3 := h2_strictMono (by norm_num) h (by norm_num : (0:ℝ) < 72)
    rw [h2_t_2] at e1; rw [h2_t_72] at e3
    unfold ESt at hj; linarith

/-! ### Hipótesis de la conjetura: S ≤_cx S̃ -/

theorem S_le_cx_St : CxLe ES ESt := by
  intro φ hφ
  have h := hφ.2 (Set.mem_univ (2:ℝ)) (Set.mem_univ (72:ℝ))
    (show (0:ℝ) ≤ 6/7 by norm_num) (show (0:ℝ) ≤ 1/7 by norm_num) (by norm_num)
  simp only [smul_eq_mul] at h
  have e : (6/7:ℝ) * 2 + 1/7 * 72 = 12 := by norm_num
  rw [e] at h
  unfold ES ESt; linarith

/-! ### La conclusión falla para los dos participantes -/

/-- x ↦ max (c·x + d) 0 es convexa. -/
lemma convex_pos_part (c d : ℝ) : ConvexOn ℝ Set.univ (fun x => max (c * x + d) 0) := by
  refine ⟨convex_univ, ?_⟩
  intro x _ y _ α β hα hβ hαβ
  simp only [smul_eq_mul]
  apply max_le
  · have e : c * (α * x + β * y) + d = α * (c * x + d) + β * (c * y + d) := by
      have : d = (α + β) * d := by rw [hαβ, one_mul]
      linarith [this]
    rw [e]
    exact add_le_add (mul_le_mul_of_nonneg_left (le_max_left _ _) hα)
      (mul_le_mul_of_nonneg_left (le_max_left _ _) hβ)
  · positivity

theorem falla_participante_2 :
    ¬ CxLe (fun φ => ES (φ ∘ h2 1)) (fun φ => ESt (φ ∘ h2 (25/12))) := by
  intro h
  have := h _ (convex_pos_part (-1) (5/4))
  simp only [ES, ESt, Function.comp, h2_1_2, h2_1_12, h2_1_72, h2_t_2, h2_t_72] at this
  norm_num at this

theorem falla_participante_1 :
    ¬ CxLe (fun φ => ES (φ ∘ h1 1)) (fun φ => ESt (φ ∘ h1 (25/12))) := by
  intro h
  have := h _ (convex_pos_part 1 (-243/4))
  simp only [ES, ESt, Function.comp, h1, h2_1_2, h2_1_12, h2_1_72, h2_t_2, h2_t_72] at this
  norm_num at this

/-- Resumen: la Conjetura 5.3 falla en este par de pools, para los dos participantes. -/
theorem conjetura_5_3_falsa :
    CxLe ES ESt ∧ ES id = ESt id ∧
    (ES (h2 1) = 11/4 ∧ ESt (h2 (25/12)) = 11/4) ∧
    (ES (h1 1) = 39/4 ∧ ESt (h1 (25/12)) = 39/4) ∧
    (∀ a, 0 < a → ES (h2 a) = 11/4 → a = 1) ∧
    (∀ a, 0 < a → ESt (h2 a) = 11/4 → a = 25/12) ∧
    ¬ CxLe (fun φ => ES (φ ∘ h1 1)) (fun φ => ESt (φ ∘ h1 (25/12))) ∧
    ¬ CxLe (fun φ => ES (φ ∘ h2 1)) (fun φ => ESt (φ ∘ h2 (25/12))) :=
  ⟨S_le_cx_St, by rw [media_S, media_St], ⟨justa_S.1, justa_St.1⟩, ⟨justa_S.2, justa_St.2⟩,
    fun _ ha hj => peso_unico_S ha hj, fun _ ha hj => peso_unico_St ha hj,
    falla_participante_1, falla_participante_2⟩

end AFPO

#print axioms AFPO.conjetura_5_3_falsa
#print axioms AFPO.borch
#print axioms AFPO.borch_unica
