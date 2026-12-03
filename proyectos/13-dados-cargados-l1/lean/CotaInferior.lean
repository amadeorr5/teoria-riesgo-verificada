/-
Proyecto 13 — Cota inferior para la Conjetura 4.7 de Metya–Mukherjee (arXiv:2609.38243):
para dos leyes p, q en {0,…,n−1} y u la uniforme en {0,…,2n−2},
    ‖p∗q − u‖₁ ≥ (4√3 − 6)/(2n − 1) ≈ 0,9282/(2n − 1).
La conjetura afirma que el mínimo es 1/(2n − 1); esto la prueba a menos de un factor 0,9282.

Idea: los extremos r₀ = p₀q₀ y r_{2n−2} = p_{n−1}q_{n−1} y el centro
r_{n−1} ≥ p₀q_{n−1} + p_{n−1}q₀ ≥ 2√(r₀ r_{2n−2}) no pueden estar los tres cerca de u.
Como Σ(r_k − u) = 0, la norma L¹ es el doble del exceso y el doble del déficit.
-/
import Mathlib

namespace DadosCargados

open Finset

/-- Convolución: r_k = Σ_{i+j=k} p_i q_j, con i, j < n. -/
noncomputable def conv (n : ℕ) (p q : ℕ → ℝ) (k : ℕ) : ℝ :=
  ∑ i ∈ range n, ∑ j ∈ range n, if i + j = k then p i * q j else 0

/-- Desigualdad real clave. -/
lemma clave {a b c u L : ℝ} (hu : 0 < u) (ha : 0 ≤ a) (_hb : 0 ≤ b) (hc : 0 ≤ c)
    (hcab : 4 * (a * b) ≤ c ^ 2)
    (h1 : 2 * (c - u) ≤ L) (h2 : 2 * (max (u - a) 0 + max (u - b) 0) ≤ L) :
    (4 * Real.sqrt 3 - 6) * u ≤ L := by
  have s3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have s0 : 0 < Real.sqrt 3 := by positivity
  have slo : 1.73 < Real.sqrt 3 := by nlinarith
  have shi : Real.sqrt 3 < 1.74 := by nlinarith
  by_contra hL
  push Not at hL
  set k := 2 * Real.sqrt 3 - 3 with hk
  have hA : u - a ≤ max (u - a) 0 := le_max_left _ _
  have hB : u - b ≤ max (u - b) 0 := le_max_left _ _
  have hA0 : 0 ≤ max (u - a) 0 := le_max_right _ _
  have hB0 : 0 ≤ max (u - b) 0 := le_max_right _ _
  set α := max (u - a) 0
  set β := max (u - b) 0
  have hab : α + β < k * u := by nlinarith
  -- a b ≥ (u − α)(u − β) ≥ u (u − (α + β)) > (1 − k) u²
  have hα : α < u := by nlinarith
  have hβ : β < u := by nlinarith
  have hprod : (u - α) * (u - β) ≤ a * b := by
    apply mul_le_mul (by linarith) (by linarith) (by linarith) ha
  have hprod2 : u * (u - (α + β)) ≤ (u - α) * (u - β) := by nlinarith [mul_nonneg hA0 hB0]
  have hcu : c < (1 + k) * u := by nlinarith
  -- 4(1 − k) = (1 + k)², ya que k = 2√3 − 3
  have iden : 4 * (1 - k) = (1 + k) ^ 2 := by rw [hk]; nlinarith [s3]
  have hk1 : 0 < 1 - k := by rw [hk]; linarith
  have : (1 + k) ^ 2 * u ^ 2 < 4 * (a * b) := by
    rw [← iden]
    have : (1 - k) * u < u - (α + β) := by nlinarith
    nlinarith [mul_lt_mul_of_pos_left this hu]
  have : c ^ 2 < (1 + k) ^ 2 * u ^ 2 := by
    have h1k : 0 < 1 + k := by rw [hk]; linarith
    nlinarith [mul_pos h1k hu]
  linarith

variable {n : ℕ} {p q : ℕ → ℝ}

lemma conv_nonneg (hp : ∀ i, 0 ≤ p i) (hq : ∀ j, 0 ≤ q j) (k : ℕ) : 0 ≤ conv n p q k :=
  sum_nonneg fun i _ => sum_nonneg fun j _ => by split_ifs <;> [exact mul_nonneg (hp i) (hq j); rfl]

lemma conv_suma (hn : 1 ≤ n) (hp1 : ∑ i ∈ range n, p i = 1) (hq1 : ∑ j ∈ range n, q j = 1) :
    ∑ k ∈ range (2 * n - 1), conv n p q k = 1 := by
  unfold conv
  rw [sum_comm]
  have : ∀ i ∈ range n, ∑ k ∈ range (2 * n - 1), ∑ j ∈ range n,
      (if i + j = k then p i * q j else 0) = p i * ∑ j ∈ range n, q j := by
    intro i hi
    rw [sum_comm, mul_sum]
    refine sum_congr rfl fun j hj => ?_
    rw [sum_ite_eq]
    have : i + j ∈ range (2 * n - 1) := by simp at hi hj ⊢; omega
    simp [this]
  rw [sum_congr rfl this, hq1, ← sum_mul, hp1, one_mul]

/-- Un solo término de la convolución sobrevive en un índice dado. -/
lemma conv_ge (hp : ∀ i, 0 ≤ p i) (hq : ∀ j, 0 ≤ q j) {i j k : ℕ} (hi : i < n) (hj : j < n)
    (h : i + j = k) : p i * q j ≤ conv n p q k := by
  unfold conv
  have h1 : (if i + j = k then p i * q j else 0) ≤ ∑ j' ∈ range n, if i + j' = k then p i * q j' else 0 :=
    single_le_sum (f := fun j' => if i + j' = k then p i * q j' else 0)
      (fun j' _ => by split_ifs <;> [exact mul_nonneg (hp i) (hq j'); rfl]) (mem_range.mpr hj)
  have h2 := single_le_sum (f := fun i' => ∑ j' ∈ range n, if i' + j' = k then p i' * q j' else 0)
    (fun i' _ => sum_nonneg fun j' _ => by split_ifs <;> [exact mul_nonneg (hp i') (hq j'); rfl])
    (mem_range.mpr hi)
  simp only [h, ite_true] at h1
  exact h1.trans h2

lemma conv_extremo0 (hn : 1 ≤ n) : conv n p q 0 = p 0 * q 0 := by
  unfold conv
  rw [sum_eq_single 0, sum_eq_single 0]
  · simp
  · intro j _ hj; simp; omega
  · simp; omega
  · intro i _ hi; apply sum_eq_zero; intro j _; simp; omega
  · simp; omega

lemma conv_extremo1 (hn : 1 ≤ n) :
    conv n p q (2 * n - 2) = p (n - 1) * q (n - 1) := by
  unfold conv
  rw [sum_eq_single (n - 1), sum_eq_single (n - 1)]
  · simp; omega
  · intro j hj hj'; simp at hj; simp; omega
  · simp; omega
  · intro i hi hi'; apply sum_eq_zero; intro j hj; simp at hi hj; simp; omega
  · simp; omega

/-- **Cota inferior.** Para n ≥ 2: ‖p∗q − u‖₁ ≥ (4√3 − 6)/(2n − 1). -/
theorem cota_inferior (hn : 2 ≤ n) (hp : ∀ i, 0 ≤ p i) (hq : ∀ j, 0 ≤ q j)
    (hp1 : ∑ i ∈ range n, p i = 1) (hq1 : ∑ j ∈ range n, q j = 1) :
    (4 * Real.sqrt 3 - 6) / (2 * n - 1) ≤
      ∑ k ∈ range (2 * n - 1), |conv n p q k - 1 / (2 * n - 1)| := by
  set u : ℝ := 1 / (2 * n - 1) with hu_def
  have hm : (1 : ℝ) < 2 * n - 1 := by
    have : (2 : ℝ) ≤ n := by exact_mod_cast hn
    linarith
  have hu : 0 < u := by rw [hu_def]; apply div_pos one_pos; linarith
  set r := conv n p q
  set S := range (2 * n - 1)
  set L := ∑ k ∈ S, |r k - u|
  have hcard : (S.card : ℝ) * u = 1 := by
    rw [card_range, hu_def]
    have : ((2 * n - 1 : ℕ) : ℝ) = 2 * n - 1 := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    rw [this]; field_simp
  have hsum0 : ∑ k ∈ S, (r k - u) = 0 := by
    rw [sum_sub_distrib, conv_suma (by omega) hp1 hq1, sum_const, nsmul_eq_mul, hcard]; ring
  -- L ≥ 2|r_m − u| para todo m ∈ S
  have dos_abs : ∀ m ∈ S, 2 * |r m - u| ≤ L := by
    intro m hm'
    have e := add_sum_erase S (fun k => r k - u) hm'
    have e2 := add_sum_erase S (fun k => |r k - u|) hm'
    have t : |∑ k ∈ S.erase m, (r k - u)| ≤ ∑ k ∈ S.erase m, |r k - u| := abs_sum_le_sum_abs _ _
    have : ∑ k ∈ S.erase m, (r k - u) = -(r m - u) := by linarith
    rw [this, abs_neg] at t
    simp only [L]; linarith
  -- L = 2 Σ déficit ≥ 2 (déficit en 0 + déficit en 2n−2)
  have deficit : 2 * (max (u - r 0) 0 + max (u - r (2 * n - 2)) 0) ≤ L := by
    have hpt : ∀ k, |r k - u| = 2 * max (u - r k) 0 + (r k - u) := by
      intro k
      rcases le_total (r k) u with h | h
      · rw [abs_of_nonpos (by linarith), max_eq_left (by linarith)]; ring
      · rw [abs_of_nonneg (by linarith), max_eq_right (by linarith)]; ring
    have : L = 2 * ∑ k ∈ S, max (u - r k) 0 := by
      simp only [L]; rw [sum_congr rfl fun k _ => hpt k, sum_add_distrib, hsum0, mul_sum]; ring
    rw [this]
    have h0 : 0 ∈ S := by simp [S]; omega
    have h1 : 2 * n - 2 ∈ S := by simp [S]; omega
    have hne : (0 : ℕ) ≠ 2 * n - 2 := by omega
    have := sum_le_sum_of_subset_of_nonneg (f := fun k => max (u - r k) 0)
      (show ({0, 2 * n - 2} : Finset ℕ) ⊆ S by intro x hx; simp at hx; rcases hx with rfl | rfl <;> assumption)
      (fun k _ _ => le_max_right _ _)
    rw [sum_pair hne] at this
    linarith
  -- la desigualdad del centro
  have hc : p 0 * q (n - 1) + p (n - 1) * q 0 ≤ r (n - 1) := by
    have a1 : p 0 * q (n - 1) ≤ ∑ j ∈ range n, if 0 + j = n - 1 then p 0 * q j else 0 := by
      have := single_le_sum (f := fun j => if 0 + j = n - 1 then p 0 * q j else 0)
        (fun j _ => by split_ifs <;> [exact mul_nonneg (hp 0) (hq j); rfl])
        (mem_range.mpr (show n - 1 < n by omega))
      simpa using this
    have a2 : p (n - 1) * q 0 ≤ ∑ j ∈ range n, if (n - 1) + j = n - 1 then p (n - 1) * q j else 0 := by
      have := single_le_sum (f := fun j => if (n - 1) + j = n - 1 then p (n - 1) * q j else 0)
        (fun j _ => by split_ifs <;> [exact mul_nonneg (hp (n - 1)) (hq j); rfl])
        (mem_range.mpr (show 0 < n by omega))
      simpa using this
    have hne : (0 : ℕ) ≠ n - 1 := by omega
    have := sum_le_sum_of_subset_of_nonneg
      (f := fun i => ∑ j ∈ range n, if i + j = n - 1 then p i * q j else 0)
      (show ({0, n - 1} : Finset ℕ) ⊆ range n by
        intro x hx; simp at hx; rcases hx with rfl | rfl <;> simp <;> omega)
      (fun i _ _ => sum_nonneg fun j _ => by
        split_ifs <;> [exact mul_nonneg (hp i) (hq j); rfl])
    rw [sum_pair hne] at this
    simp only [r, conv]
    linarith
  have hcab : 4 * (r 0 * r (2 * n - 2)) ≤ r (n - 1) ^ 2 := by
    have e0 : r 0 = p 0 * q 0 := conv_extremo0 (by omega)
    have e1 : r (2 * n - 2) = p (n - 1) * q (n - 1) := conv_extremo1 (by omega)
    rw [e0, e1]
    have hr0 : 0 ≤ p 0 * q (n - 1) + p (n - 1) * q 0 :=
      add_nonneg (mul_nonneg (hp 0) (hq _)) (mul_nonneg (hp _) (hq 0))
    nlinarith [sq_nonneg (p 0 * q (n - 1) - p (n - 1) * q 0)]
  have hmid : n - 1 ∈ S := by simp [S]; omega
  have key := clave hu (conv_nonneg hp hq 0) (conv_nonneg hp hq _) (conv_nonneg hp hq _) hcab
    (by have := dos_abs _ hmid; have := le_abs_self (r (n - 1) - u); linarith) deficit
  rw [div_eq_mul_one_div]
  exact key

end DadosCargados

#print axioms DadosCargados.cota_inferior
