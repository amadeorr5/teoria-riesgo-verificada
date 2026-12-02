/-
Proyecto 05 — Certificados exactos de que X ≰_st Σ θ_i X_i para pesos no diádicos concretos.

Modelo: X ~ San Petersburgo, P(X = 2^j) = 2^{-j} para j ≥ 1; X₁, X₂ (, X₃) i.i.d.
La probabilidad de un evento de (X₁, X₂) es la serie doble de los pesos producto (la ley
producto en ℕ × ℕ, codificando X = 2^j por j).

X ≤_st S  ⟺  P(S ≥ c) ≥ P(X ≥ c) para todo c  ⟺  P(S < c) ≤ P(X < c) para todo c.
Por eso alcanza un c con P(S < c) > P(X < c). Con c = 2^{m+1}, P(X < c) = 1 − 2^{-m}.

Instancias (ver ../TEOREMA.md):
* θ = (3/4, 1/4), c = 4:      P(S < 4)  = 9/16   > 1/2    (Teorema 2(a), m = 1)
* θ = (17/32, 15/32), c = 32: P(S < 32) = 121/128 > 15/16 (Teorema 2(b), ε = 1/32, m* = 4)
-/
import Mathlib

namespace SanPetersburgo

open Finset

/-- Peso de San Petersburgo: P(X = 2^j) = 2^{-j} para j ≥ 1, y 0 para j = 0. -/
noncomputable def w (j : ℕ) : ℝ := if 1 ≤ j then (1 / 2 : ℝ) ^ j else 0

/-- P(X < c). -/
noncomputable def P1lt (c : ℝ) : ℝ := ∑' j : ℕ, if (2 : ℝ) ^ j < c then w j else 0

/-- P(a X₁ + b X₂ < c) con X₁, X₂ i.i.d. -/
noncomputable def P2lt (a b c : ℝ) : ℝ :=
  ∑' p : ℕ × ℕ, if a * 2 ^ p.1 + b * 2 ^ p.2 < c then w p.1 * w p.2 else 0

/-- Truncación: si `a, b > 0` y `a 2^(J+1) ≥ c`, `b 2^(J+1) ≥ c`, la serie doble es una suma finita. -/
lemma P2lt_eq_sum (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (J : ℕ)
    (hJa : c ≤ a * 2 ^ (J + 1)) (hJb : c ≤ b * 2 ^ (J + 1)) :
    P2lt a b c = ∑ p ∈ range (J + 1) ×ˢ range (J + 1),
      if a * 2 ^ p.1 + b * 2 ^ p.2 < c then w p.1 * w p.2 else 0 := by
  unfold P2lt
  apply tsum_eq_sum
  intro p hp
  have hp' : ¬ (p.1 ≤ J ∧ p.2 ≤ J) := by
    intro h; apply hp; simp [mem_product, mem_range]; omega
  rw [ite_eq_right]
  intro hlt
  rcases not_and_or.mp hp' with h | h
  · push Not at h
    have : a * 2 ^ (J + 1) ≤ a * 2 ^ p.1 :=
      mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by norm_num) h) ha.le
    have : 0 < b * 2 ^ p.2 := by positivity
    linarith
  · push Not at h
    have : b * 2 ^ (J + 1) ≤ b * 2 ^ p.2 :=
      mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by norm_num) h) hb.le
    have : 0 < a * 2 ^ p.1 := by positivity
    linarith

lemma P1lt_eq_sum (c : ℝ) (J : ℕ) (hJ : c ≤ 2 ^ (J + 1)) :
    P1lt c = ∑ j ∈ range (J + 1), if (2 : ℝ) ^ j < c then w j else 0 := by
  unfold P1lt
  apply tsum_eq_sum
  intro j hj
  rw [ite_eq_right]
  simp only [mem_range, not_lt] at hj
  have : (2 : ℝ) ^ (J + 1) ≤ 2 ^ j := pow_le_pow_right₀ (by norm_num) hj
  linarith

/-- θ = (3/4, 1/4): P(S < 4) = 9/16. -/
lemma caso_a_S : P2lt (3 / 4) (1 / 4) 4 = 9 / 16 := by
  rw [P2lt_eq_sum _ _ _ (by norm_num) (by norm_num) 4 (by norm_num) (by norm_num)]
  simp [sum_product, sum_range_succ, w]
  norm_num

lemma caso_a_X : P1lt 4 = 1 / 2 := by
  rw [P1lt_eq_sum 4 2 (by norm_num)]
  simp [sum_range_succ, w]
  norm_num

/-- **(3/4, 1/4) no domina:** P(S < 4) > P(X < 4). -/
theorem no_domina_3_4 : P1lt 4 < P2lt (3 / 4) (1 / 4) 4 := by
  rw [caso_a_S, caso_a_X]; norm_num

/-- θ = (17/32, 15/32) (ε = 1/32): P(S < 32) = 121/128. -/
lemma caso_b_S : P2lt (17 / 32) (15 / 32) 32 = 121 / 128 := by
  rw [P2lt_eq_sum _ _ _ (by norm_num) (by norm_num) 6 (by norm_num) (by norm_num)]
  simp [sum_product, sum_range_succ, w]
  norm_num

lemma caso_b_X : P1lt 32 = 15 / 16 := by
  rw [P1lt_eq_sum 32 4 (by norm_num)]
  simp [sum_range_succ, w]
  norm_num

/-- **(17/32, 15/32) no domina:** P(S < 32) > P(X < 32), en el umbral m* = 4 del Teorema 2. -/
theorem no_domina_17_32 : P1lt 32 < P2lt (17 / 32) (15 / 32) 32 := by
  rw [caso_b_S, caso_b_X]; norm_num

end SanPetersburgo
