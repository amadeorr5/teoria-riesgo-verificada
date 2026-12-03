/-
Proyecto 15 — Teorema 5 (borde λ = n entero, k = n + 1) de PRUEBA.md, en Lean.

Para λ = n y k = n + 1 se prueba C1+(n, n+1) < C1−(n, n+1):
* n = 1: incondicional (equivale a e > 8/3).
* n ≥ 2: **condicional** a la desigualdad de Szegő (1928) y Watson (1929) para el θ_n de Ramanujan,
  P(Y ≤ n−1) + θ_n·π_n = 1/2 con 1/3 < θ_n < 1/2, que entra como hipótesis (no está en Mathlib).
  Stirling (n! ≥ √(2πn)(n/e)ⁿ) sale de Mathlib: `Stirling.le_factorial_stirling`.
Las definiciones de pmf, F, Fbar, C1minus y C1plus son las de `Contraejemplo.lean` (repetidas acá
para que el archivo compile solo).
-/
import Mathlib

namespace SteinPoissonBorde

open Finset

noncomputable def pmf (l : ℝ) (n : ℕ) : ℝ := Real.exp (-l) * (l ^ n / (n.factorial : ℝ))
noncomputable def F (l : ℝ) (n : ℕ) : ℝ := ∑ i ∈ range (n + 1), pmf l i
noncomputable def Fbar (l : ℝ) (n : ℕ) : ℝ := ∑' i, pmf l (i + n)
noncomputable def C1minus (l : ℝ) (k : ℕ) : ℝ :=
  F l (k - 1) / (k * pmf l k) * (1 - F l (k - 2) / F l (k - 1) * (l / ((k : ℝ) - 1)))
noncomputable def C1plus (l : ℝ) (k : ℕ) : ℝ :=
  F l (k - 1) / (k * pmf l k) * (1 - Fbar l (k + 1) / Fbar l k * ((k : ℝ) / l))

theorem hasSum_pmf (l : ℝ) : HasSum (pmf l) 1 := by
  have h := NormedSpace.expSeries_div_hasSum_exp (𝔸 := ℝ) l
  rw [← Real.exp_eq_exp_ℝ] at h
  have h2 := h.mul_left (Real.exp (-l))
  rw [← Real.exp_add, neg_add_cancel, Real.exp_zero] at h2
  exact h2

theorem F_add_Fbar (l : ℝ) (n : ℕ) : F l n + Fbar l (n + 1) = 1 := by
  have h := (hasSum_pmf l).summable.sum_add_tsum_nat_add (n + 1)
  rw [(hasSum_pmf l).tsum_eq] at h
  exact h

theorem pmf_pos {l : ℝ} (hl : 0 < l) (n : ℕ) : 0 < pmf l n := by
  unfold pmf; positivity

theorem pmf_succ (l : ℝ) (n : ℕ) : pmf l (n + 1) = pmf l n * (l / (n + 1)) := by
  unfold pmf
  rw [Nat.factorial_succ, pow_succ]; push_cast
  field_simp

theorem F_succ (l : ℝ) (n : ℕ) : F l (n + 1) = F l n + pmf l (n + 1) := by
  unfold F; rw [sum_range_succ]

theorem F_pos {l : ℝ} (hl : 0 < l) (n : ℕ) : 0 < F l n := by
  unfold F
  exact sum_pos (fun i _ => pmf_pos hl i) ⟨0, by simp⟩

/-- Reducción (Lema 1 en el borde): con a = F(n), b = 1 − a y m = π_n,
C1+(n, n+1) < C1−(n, n+1) ⟺ ab − n·m·(a − b) > 0 (sólo se usa ⇐). -/
theorem borde_de_G (j : ℕ) (hb : 0 < 1 - F ((j : ℝ) + 1) (j + 1))
    (hG : 0 < F ((j : ℝ) + 1) (j + 1) * (1 - F ((j : ℝ) + 1) (j + 1))
      - ((j : ℝ) + 1) * pmf ((j : ℝ) + 1) (j + 1)
        * (F ((j : ℝ) + 1) (j + 1) - (1 - F ((j : ℝ) + 1) (j + 1)))) :
    C1plus ((j : ℝ) + 1) (j + 2) < C1minus ((j : ℝ) + 1) (j + 2) := by
  set l : ℝ := (j : ℝ) + 1 with hl
  have hl0 : 0 < l := by positivity
  set a := F l (j + 1) with ha
  set m := pmf l (j + 1) with hm
  have ha0 : 0 < a := F_pos hl0 _
  have hm0 : 0 < m := pmf_pos hl0 _
  have hk : pmf l (j + 2) = m * (l / (l + 1)) := by
    rw [pmf_succ]; congr 1; rw [hl]; push_cast; ring
  have hFj : F l j = a - m := by rw [ha, F_succ]; ring
  have hB1 : Fbar l (j + 2) = 1 - a := by
    have := F_add_Fbar l (j + 1); rw [← ha] at this; linarith
  have hB2 : Fbar l (j + 3) = 1 - a - m * (l / (l + 1)) := by
    have := F_add_Fbar l (j + 2); rw [F_succ, ← ha, hk] at this; linarith
  have hcast : ((j + 2 : ℕ) : ℝ) = l + 1 := by rw [hl]; push_cast; ring
  have e1 : j + 2 - 1 = j + 1 := rfl
  have e2 : j + 2 - 2 = j := rfl
  have e3 : j + 2 + 1 = j + 3 := rfl
  unfold C1minus C1plus
  rw [e1, e2, e3, hcast, hk, hFj, hB1, hB2, ← ha]
  have hD : 0 < a / ((l + 1) * (m * (l / (l + 1)))) := by positivity
  apply mul_lt_mul_of_pos_left _ hD
  have eq1 : 1 - (a - m) / a * (l / (l + 1 - 1)) = m / a := by
    rw [show l + 1 - 1 = l by ring, div_self hl0.ne']; field_simp; ring
  have eq2 : 1 - (1 - a - m * (l / (l + 1))) / (1 - a) * ((l + 1) / l)
      = m / (1 - a) - 1 / l := by
    field_simp; ring
  rw [eq1, eq2]
  have key : m / a - (m / (1 - a) - 1 / l)
      = (a * (1 - a) - l * m * (a - (1 - a))) / (l * a * (1 - a)) := by
    field_simp; ring
  have : 0 < m / a - (m / (1 - a) - 1 / l) := by rw [key]; positivity
  linarith

/-- Stirling (Mathlib): π_n(n)² ≤ 1/(2πn). -/
theorem pmf_sq_le (n : ℕ) (hn : 0 < n) :
    pmf (n : ℝ) n ^ 2 * (2 * Real.pi * n) ≤ 1 := by
  have hS := Stirling.le_factorial_stirling n
  have hf : (0 : ℝ) < n.factorial := by exact_mod_cast Nat.factorial_pos n
  have hnr : (0 : ℝ) < n := by exact_mod_cast hn
  have hpow : ((n : ℝ) / Real.exp 1) ^ n = Real.exp (-(n : ℝ)) * (n : ℝ) ^ n := by
    rw [div_pow, ← Real.exp_nat_mul, mul_one, Real.exp_neg]; field_simp
  have hm : pmf (n : ℝ) n = ((n : ℝ) / Real.exp 1) ^ n / n.factorial := by
    rw [hpow, pmf]; ring
  rw [hm]
  have h2 : 0 ≤ 2 * Real.pi * n := by positivity
  have hsq : Real.sqrt (2 * Real.pi * n) ^ 2 = 2 * Real.pi * n := Real.sq_sqrt h2
  set q := ((n : ℝ) / Real.exp 1) ^ n
  have hq : 0 ≤ q := by positivity
  set s := Real.sqrt (2 * Real.pi * n)
  have hs : 0 ≤ s := Real.sqrt_nonneg _
  rw [div_pow, ← hsq, div_mul_eq_mul_div, div_le_one (by positivity)]
  have : s * q ≤ (n.factorial : ℝ) := hS
  calc q ^ 2 * s ^ 2 = (s * q) ^ 2 := by ring
    _ ≤ (n.factorial : ℝ) ^ 2 := by gcongr

/-- **Teorema 5, n = 1 (incondicional).** -/
theorem borde_uno : C1plus 1 2 < C1minus 1 2 := by
  have h := borde_de_G 0
  simp only [Nat.cast_zero, zero_add] at h
  have hF : F 1 1 = 2 * Real.exp (-1) := by
    simp [F, pmf, sum_range_succ]; ring
  have hp : pmf 1 1 = Real.exp (-1) := by simp [pmf]
  rw [hF, hp] at h
  have he : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have hE : Real.exp (-1) < 3 / 8 := by
    rw [Real.exp_neg, inv_lt_comm₀ (Real.exp_pos _) (by norm_num)]; linarith
  have hE' : Real.exp (-1) < 2 / 5 := by linarith
  have hE0 : 0 < Real.exp (-1) := Real.exp_pos _
  apply h <;> nlinarith

/-- **Teorema 5, n ≥ 2, condicional a Szegő–Watson:** si P(Y ≤ n−1) + θ·π_n = 1/2 con
1/3 < θ < 1/2 (λ = n), entonces C1+(n, n+1) < C1−(n, n+1). -/
theorem borde_condicional (n : ℕ) (hn : 2 ≤ n) (θ : ℝ)
    (hθ : F (n : ℝ) (n - 1) + θ * pmf (n : ℝ) n = 1 / 2)
    (h1 : 1 / 3 < θ) (h2 : θ < 1 / 2) :
    C1plus (n : ℝ) (n + 1) < C1minus (n : ℝ) (n + 1) := by
  obtain ⟨j, rfl⟩ : ∃ j, n = j + 1 := ⟨n - 1, by omega⟩
  have hc : ((j + 1 : ℕ) : ℝ) = (j : ℝ) + 1 := by push_cast; ring
  have e : j + 1 - 1 = j := rfl
  rw [e, hc] at hθ
  rw [hc]
  set l : ℝ := (j : ℝ) + 1 with hl
  have hl2 : (2 : ℝ) ≤ l := by
    rw [hl]; have : (1 : ℝ) ≤ j := by exact_mod_cast (by omega : 1 ≤ j)
    linarith
  set m := pmf l (j + 1) with hm
  have hm0 : 0 < m := pmf_pos (by linarith) _
  have ha : F l (j + 1) = 1 / 2 + (1 - θ) * m := by rw [F_succ, ← hm]; linarith
  have hS := pmf_sq_le (j + 1) (by omega)
  rw [hc, ← hm] at hS
  have hpi : (3.14 : ℝ) < Real.pi := Real.pi_gt_d2
  set τ := 1 - θ with hτ
  have hτ1 : 1 / 2 < τ := by linarith
  have hτ2 : τ < 2 / 3 := by linarith
  -- m² τ(τ + 2l) < 1/4
  have hM : m ^ 2 * (2 * Real.pi * l) ≤ 1 := hS
  have hm1 : m < 1 / 2 := by
    by_contra hc
    have h14 : 1 / 4 ≤ m ^ 2 := by nlinarith
    have h8 : (12 : ℝ) < 2 * Real.pi * l := by nlinarith
    nlinarith
  apply borde_de_G j
  · rw [ha]; nlinarith
  · rw [ha]
    have hA : m ^ 2 * (τ * (τ + 2 * l)) ≤ m ^ 2 * ((2 / 3) * (2 / 3 + 2 * l)) := by
      apply mul_le_mul_of_nonneg_left _ (by positivity); nlinarith
    have hB : m ^ 2 * ((2 / 3) * (2 / 3 + 2 * l)) < 1 / 4 := by
      have hl' : 0 < l := by linarith
      have h4 : (2 / 3) * (2 / 3 + 2 * l) * 4 < 2 * Real.pi * l := by nlinarith
      have hm2 : 0 ≤ m ^ 2 := by positivity
      nlinarith
    nlinarith

/-- **Hipótesis de Szegő (1928) y Watson (1929)**, en un solo enunciado: para todo n ≥ 2, el θ_n de
Ramanujan, definido por P(Y ≤ n−1) + θ_n·π_n = 1/2 con λ = n, cumple 1/3 < θ_n < 1/2.
No está en Mathlib; entra como hipótesis con nombre. -/
def SzegoWatson : Prop :=
  ∀ n : ℕ, 2 ≤ n → ∃ θ : ℝ, F (n : ℝ) (n - 1) + θ * pmf (n : ℝ) n = 1 / 2 ∧ 1 / 3 < θ ∧ θ < 1 / 2

/-- **Teorema 5 (borde λ = n, k = n + 1), como implicación:** Szegő–Watson ⇒ para todo n ≥ 1,
C1+(n, n+1) < C1−(n, n+1). El caso n = 1 no usa la hipótesis. -/
theorem borde (hSW : SzegoWatson) (n : ℕ) (hn : 1 ≤ n) :
    C1plus (n : ℝ) (n + 1) < C1minus (n : ℝ) (n + 1) := by
  rcases Nat.lt_or_ge n 2 with h | h
  · obtain rfl : n = 1 := by omega
    simpa using borde_uno
  · obtain ⟨θ, hθ, h1, h2⟩ := hSW n h
    exact borde_condicional n h θ hθ h1 h2

end SteinPoissonBorde

#print axioms SteinPoissonBorde.borde_uno
#print axioms SteinPoissonBorde.borde_condicional
#print axioms SteinPoissonBorde.borde
