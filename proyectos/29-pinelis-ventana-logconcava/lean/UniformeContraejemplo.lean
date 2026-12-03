import Mathlib

/-!
# La uniforme en [-√3, √3] contradice la Conjetura 1.3 de Pinelis (MIA 2026)

La conjetura dice que, entre las variables con densidad log-cóncava, media 0 y varianza 1, el mínimo de
`f_X(0)` es `e⁻¹`, y el de `P(0 < X < δ)` es `e⁻¹ (1 - e^{-δ})`. Este contraejemplo no es nuevo: ya está
en Z. He (Zenodo, 2026), y la cota `f_X(0) ≥ 1/√12` es de Fradelizi (1999). Acá se verifica en Lean.

Se prueba:
* la densidad `f = (1/(2√3)) · 1_[-√3, √3]` es log-cóncava, integra 1, tiene media 0 y segundo momento 1;
* `f 0 = 1/(2√3) < e⁻¹`;
* `P(0 < X < 1/10) = (1/10)/(2√3) < e⁻¹ (1 - e^{-1/10})`.
-/

open Real MeasureTheory intervalIntegral

noncomputable section

namespace Pinelis

/-- Valor de la densidad uniforme en su soporte. -/
def c : ℝ := 1 / (2 * √3)

/-- Densidad de la uniforme en `[-√3, √3]`. -/
def f (x : ℝ) : ℝ := Set.indicator (Set.Icc (-√3) √3) (fun _ => c) x

lemma sqrt3_pos : 0 < √3 := Real.sqrt_pos.mpr (by norm_num)

lemma c_pos : 0 < c := by unfold c; have := sqrt3_pos; positivity

/-- Log-concavidad: `f((1-t)x + t y) ≥ f(x)^(1-t) f(y)^t` para `t ∈ (0,1)`. -/
theorem f_logConcave (x y t : ℝ) (ht0 : 0 < t) (ht1 : t < 1) :
    f x ^ (1 - t) * f y ^ t ≤ f ((1 - t) * x + t * y) := by
  by_cases hx : x ∈ Set.Icc (-√3) √3
  · by_cases hy : y ∈ Set.Icc (-√3) √3
    · have h1 : (0:ℝ) ≤ 1 - t := sub_nonneg.mpr ht1.le
      have h2 : (1 - t) + t = (1:ℝ) := sub_add_cancel 1 t
      have hz : (1 - t) * x + t * y ∈ Set.Icc (-√3) √3 := by
        simpa [smul_eq_mul] using (convex_Icc (-√3) √3) hx hy h1 ht0.le h2
      simp only [f, Set.indicator_of_mem hx, Set.indicator_of_mem hy, Set.indicator_of_mem hz]
      rw [← Real.rpow_add c_pos]; norm_num
    · simp only [f, Set.indicator_of_notMem hy]
      rw [Real.zero_rpow ht0.ne', mul_zero]
      exact Set.indicator_nonneg (fun _ _ => c_pos.le) _
  · simp only [f, Set.indicator_of_notMem hx]
    rw [Real.zero_rpow (by linarith), zero_mul]
    exact Set.indicator_nonneg (fun _ _ => c_pos.le) _

/-- Los momentos de orden 0, 1 y 2 de la uniforme (sobre su soporte). -/
theorem masa : ∫ _x in (-√3)..√3, c = 1 := by
  rw [intervalIntegral.integral_const, smul_eq_mul]
  have := sqrt3_pos; simp only [c]; field_simp; ring

theorem media : ∫ x in (-√3)..√3, x * c = 0 := by
  rw [intervalIntegral.integral_mul_const, integral_id]; ring_nf

theorem segundo_momento : ∫ x in (-√3)..√3, x ^ 2 * c = 1 := by
  rw [intervalIntegral.integral_mul_const, integral_pow]
  have h3 : √3 ^ 3 = 3 * √3 := by
    rw [pow_succ, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)]
  have := sqrt3_pos
  simp only [c]; rw [show (-√3) ^ (2 + 1) = -(√3 ^ 3) by ring, h3]
  field_simp; ring

/-- `2√3 > 3.46`. -/
lemma two_sqrt3_gt : (3.46 : ℝ) < 2 * √3 := by
  have : (1.73 : ℝ) < √3 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  linarith

/-- `f(0) = 1/(2√3) < e⁻¹`: falla la parte de la densidad de la conjetura. -/
theorem densidad_en_cero : f 0 < Real.exp (-1) := by
  have h0 : (0:ℝ) ∈ Set.Icc (-√3) √3 := ⟨by linarith [sqrt3_pos], sqrt3_pos.le⟩
  simp only [f, Set.indicator_of_mem h0, c]
  rw [Real.exp_neg, one_div]
  apply inv_strictAnti₀ (Real.exp_pos 1)
  have := Real.exp_one_lt_d9
  linarith [two_sqrt3_gt]

/-- `P(0 < X < 1/10) = ∫₀^{1/10} f = (1/10)/(2√3)`. -/
theorem ventana : ∫ x in (0:ℝ)..(1/10), f x = (1/10) * c := by
  have hs : (1/10 : ℝ) ≤ √3 := by linarith [two_sqrt3_gt]
  rw [intervalIntegral.integral_congr (g := fun _ => c)]
  · simp
  · intro x hx
    rw [Set.uIcc_of_le (by norm_num)] at hx
    have hx' : x ∈ Set.Icc (-√3) √3 := ⟨by linarith [hx.1, sqrt3_pos], le_trans hx.2 hs⟩
    simp [f, Set.indicator_of_mem hx']

/-- `(1/10)/(2√3) < e⁻¹ (1 - e^{-1/10})`: falla la parte de la ventana, con `δ = 1/10`. -/
theorem ventana_lt : (1/10) * c < Real.exp (-1) * (1 - Real.exp (-(1/10))) := by
  -- e⁻¹ > 0.3678, porque e < 2.7182818286
  have he : (0.3678 : ℝ) < Real.exp (-1) := by
    rw [Real.exp_neg, lt_inv_comm₀ (by norm_num) (Real.exp_pos 1)]
    have := Real.exp_one_lt_d9; linarith
  -- e^{1/10} > 11/10, así que e^{-1/10} < 10/11
  have h1 : (11/10 : ℝ) < Real.exp (1/10) := by
    have := Real.add_one_lt_exp (by norm_num : (1/10 : ℝ) ≠ 0); linarith
  have h2 : Real.exp (-(1/10)) < 10/11 := by
    rw [Real.exp_neg]
    have h3 : (Real.exp (1/10))⁻¹ < (11/10 : ℝ)⁻¹ := inv_strictAnti₀ (by norm_num) h1
    simpa using h3
  have hc : c < 1 / 3.46 := by
    simp only [c]; exact one_div_lt_one_div_of_lt (by norm_num) two_sqrt3_gt
  have hpos : (0:ℝ) < 1 - Real.exp (-(1/10)) := by linarith
  calc (1/10) * c < (1/10) * (1 / 3.46) := by linarith
    _ < 0.3678 * (1 - 10/11) := by norm_num
    _ < Real.exp (-1) * (1 - Real.exp (-(1/10))) := by
        apply mul_lt_mul he (by linarith) (by norm_num) (Real.exp_pos _).le

end Pinelis
