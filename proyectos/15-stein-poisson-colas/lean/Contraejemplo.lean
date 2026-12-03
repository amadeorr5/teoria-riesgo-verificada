/-
Proyecto 15 — Contraejemplo a la Conjetura 4.2 de Liu–Xia (J. Appl. Probab. 57(3), 2020;
arXiv:1906.10016): "C1−(λ,k) > C1+(λ,k) for all k > λ".

Y ~ Poisson(λ), π_n = e^{−λ} λⁿ/n!, F(n) = P(Y ≤ n), F̄(n) = P(Y ≥ n) (cola verdadera, como `tsum`).
Las constantes se definen con la forma cerrada del Lema 4.1(iii) del paper:
  C1−(λ,k) = F(k−1)/(k π_k) · (1 − F(k−2)/F(k−1) · λ/(k−1)),
  C1+(λ,k) = F(k−1)/(k π_k) · (1 − F̄(k+1)/F̄(k) · k/λ).
Se certifica: con λ = 3/2 y k = 2 (k > λ), C1−(λ,k) = 4/9 < C1+(λ,k).
La única cota numérica que se usa es e < 2,7182818286 (`Real.exp_one_lt_d9`), de la que sale
e^{3/2} < 50/11, o sea e^{−3/2} > 11/50.
Fuera de Lean queda el Lema 4.1(iii) de Liu–Xia (C1± como sup de |Δf| sobre la solución de Stein,
dividido por P(Y ≥ k)), que además se chequeó numéricamente resolviendo la ecuación de Stein
(`experimentos/exp04_stein_directo.py`).
-/
import Mathlib

namespace SteinPoisson

open Finset

/-- Función de probabilidad de la Poisson(λ). -/
noncomputable def pmf (l : ℝ) (n : ℕ) : ℝ := Real.exp (-l) * (l ^ n / (n.factorial : ℝ))

/-- F(n) = P(Y ≤ n). -/
noncomputable def F (l : ℝ) (n : ℕ) : ℝ := ∑ i ∈ range (n + 1), pmf l i

/-- F̄(n) = P(Y ≥ n), como suma infinita. -/
noncomputable def Fbar (l : ℝ) (n : ℕ) : ℝ := ∑' i, pmf l (i + n)

/-- C1−(λ,k) del Lema 4.1(iii) de Liu–Xia. -/
noncomputable def C1minus (l : ℝ) (k : ℕ) : ℝ :=
  F l (k - 1) / (k * pmf l k) * (1 - F l (k - 2) / F l (k - 1) * (l / ((k : ℝ) - 1)))

/-- C1+(λ,k) del Lema 4.1(iii) de Liu–Xia. -/
noncomputable def C1plus (l : ℝ) (k : ℕ) : ℝ :=
  F l (k - 1) / (k * pmf l k) * (1 - Fbar l (k + 1) / Fbar l k * ((k : ℝ) / l))

theorem hasSum_pmf (l : ℝ) : HasSum (pmf l) 1 := by
  have h := NormedSpace.expSeries_div_hasSum_exp (𝔸 := ℝ) l
  rw [← Real.exp_eq_exp_ℝ] at h
  have h2 := h.mul_left (Real.exp (-l))
  rw [← Real.exp_add, neg_add_cancel, Real.exp_zero] at h2
  exact h2

/-- F(n) + F̄(n+1) = 1. -/
theorem F_add_Fbar (l : ℝ) (n : ℕ) : F l n + Fbar l (n + 1) = 1 := by
  have h := (hasSum_pmf l).summable.sum_add_tsum_nat_add (n + 1)
  rw [(hasSum_pmf l).tsum_eq] at h
  exact h

/-- e^{−3/2} > 11/50 (equivale a e³ < (50/11)²). -/
theorem exp_neg_tres_medios : (11 / 50 : ℝ) < Real.exp (-(3 / 2)) := by
  have he : Real.exp 1 < 2.7182818286 := Real.exp_one_lt_d9
  have hpos : 0 < Real.exp 1 := Real.exp_pos 1
  have h3 : Real.exp (3 / 2) ^ 2 = Real.exp 1 ^ 3 := by
    rw [← Real.exp_nat_mul, ← Real.exp_nat_mul]; norm_num
  have hlt : Real.exp (3 / 2) ^ 2 < (50 / 11 : ℝ) ^ 2 := by
    rw [h3]
    have : Real.exp 1 ^ 3 < (2.7182818286 : ℝ) ^ 3 := by gcongr
    linarith [show (2.7182818286 : ℝ) ^ 3 < (50 / 11) ^ 2 by norm_num]
  have hx : Real.exp (3 / 2) < 50 / 11 := by
    have := Real.exp_pos (3 / 2)
    nlinarith
  rw [Real.exp_neg]
  rw [lt_inv_comm₀ (by norm_num) (Real.exp_pos _)]
  linarith

/-- **Contraejemplo a la Conjetura 4.2 de Liu–Xia:** con λ = 3/2 < k = 2, C1− < C1+. -/
theorem contraejemplo : (3 / 2 : ℝ) < 2 ∧ C1minus (3 / 2) 2 < C1plus (3 / 2) 2 := by
  refine ⟨by norm_num, ?_⟩
  set E := Real.exp (-(3 / 2 : ℝ)) with hE
  have hE0 : 0 < E := Real.exp_pos _
  have hE1 : (11 / 50 : ℝ) < E := exp_neg_tres_medios
  -- E < 2/5, de e^{3/2} > 1 + 3/2
  have hE2 : E < 2 / 5 := by
    have h := Real.add_one_lt_exp (x := (3 / 2 : ℝ)) (by norm_num)
    rw [hE, Real.exp_neg, inv_lt_comm₀ (Real.exp_pos _) (by norm_num)]
    linarith
  have hF0 : F (3 / 2) 0 = E := by simp [F, pmf, hE]
  have hF1 : F (3 / 2) 1 = E * (5 / 2) := by
    simp [F, pmf, hE, sum_range_succ]; ring
  have hF2 : F (3 / 2) 2 = E * (29 / 8) := by
    simp [F, pmf, hE, sum_range_succ, Nat.factorial]; ring
  have hp2 : pmf (3 / 2) 2 = E * (9 / 8) := by
    simp [pmf, hE, Nat.factorial]; ring
  have hFb2 : Fbar (3 / 2) 2 = 1 - E * (5 / 2) := by
    have := F_add_Fbar (3 / 2) 1; rw [hF1] at this; linarith
  have hFb3 : Fbar (3 / 2) 3 = 1 - E * (29 / 8) := by
    have := F_add_Fbar (3 / 2) 2; rw [hF2] at this; linarith
  have hm : C1minus (3 / 2) 2 = 4 / 9 := by
    simp only [C1minus]
    norm_num [hF0, hF1, hp2]
    field_simp
    ring
  have hp : C1plus (3 / 2) 2
      = 10 / 9 * (1 - (1 - E * (29 / 8)) / (1 - E * (5 / 2)) * (4 / 3)) := by
    simp only [C1plus]
    norm_num [hF1, hp2, hFb2, hFb3]
    left
    field_simp
    ring
  rw [hm, hp]
  have hD : 0 < 1 - E * (5 / 2) := by linarith
  have key : (1 - E * (29 / 8)) / (1 - E * (5 / 2)) < 3 / 5 * (3 / 4) := by
    rw [div_lt_iff₀ hD]; nlinarith
  nlinarith

end SteinPoisson

#print axioms SteinPoisson.contraejemplo
