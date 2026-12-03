
namespace PoudyalCompleta
/-- Caso borde t = c_l, r = l (d = 0): g es constante (c_l + T)/2. -/
theorem borde_constante (c : ℕ → ℝ) (j : ℕ) (T θ : ℝ) (hc : StrictMono c) (hT : c (j+1) < T)
    (hθ : 0 < θ) :
    gPaper c j 0 (c (j+1)) T θ = (c (j+1) + T) / 2 := by
  have h0 : c (j+1) - c j ≠ 0 := by have := hc (show j < j+1 by omega); linarith
  have h1 : c (j+1+0+1) - c (j+1+0) ≠ 0 := by
    have := hc (show j+1+0 < j+1+0+1 by omega); linarith
  have hP : 0 < Real.exp (-c (j+1) / θ) - Real.exp (-c (j+1+1) / θ) := by
    have h := hc (show j+1 < j+1+1 by omega)
    have : -c (j+1+1) / θ < -c (j+1) / θ := div_lt_div_of_pos_right (by linarith) hθ
    linarith [Real.exp_lt_exp.mpr this]
  have hα : 0 < (T - c (j+1)) / (c (j+1+1) - c (j+1)) := by
    have h := hc (show j+1 < j+1+1 by omega)
    exact div_pos (by linarith) (by linarith)
  have hpos := mul_pos hα hP
  unfold gPaper
  rw [num_eq c j 0 _ T θ h0 h1, den_eq c j 0 _ T θ h0 h1]
  norm_num [Finset.sum_range_succ, peso, alfa, medio, lo, hi]
  field_simp
  ring_nf
  have hne := hP.ne'
  ring_nf at hne
  linear_combination (c (1 + j) + T) * inv_mul_cancel₀ hne
end PoudyalCompleta
#print axioms PoudyalCompleta.borde_constante
#print axioms PoudyalCompleta.conjetura_1
#print axioms PoudyalCompleta.num_eq
#print axioms PoudyalCompleta.den_eq
