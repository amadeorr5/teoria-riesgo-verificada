/-
Conjetura de Grigutis–Jankauskas (Results Math. 77 (2022) 204, Conjecture 1).
Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605).

Modelo: W(n) = u + 2n − ∑ Z_i, h_k = P(Z = k), h₀ > 0.
x₀ = 1, x₁ = 0, y₀ = 0, y₁ = 1 y, para n ≥ 2,
  h₀ f_n = f_{n−2} − ∑_{i=1}^{n−1} h_{n−i} f_i      (f = x, y).
D_n = x_n y_{n+1} − x_{n+1} y_n.

Teorema: 1 ≤ D_{2n} ≤ D_{2n+2} y D_{2n+3} ≤ D_{2n+1} ≤ −1, para toda
sucesión h ≥ 0 con h₀ > 0 y sumas parciales ≤ 1.

Estrategia (ver ../PRUEBA.md, §7): con c_{i,j} = (x_i y_{j+1} − y_i x_{j+1})/D_j y
d_{i,j} = (y_i x_j − x_i y_j)/D_j (probabilidades de primera entrada a [j,∞) en j
o en j+1), se prueba por inducción en j que D_j ≠ 0, c, d ≥ 0 y c + d ≤ 1, y que
h₀ D_{j+1} = −D_j (1 − σ_j) con σ_j = ∑_{i=1}^{j} h_{j+2−i} c_{i,j} ≤ 1 − h₀.
-/
import Mathlib

open Finset
namespace DeterminantesRuina
variable (h : ℕ → ℝ)
/-- La recurrencia (5)–(6) de Grigutis–Jankauskas, con n+2 en lugar de n:
`h₀ f_{n+2} = f_n − ∑_{i=1}^{n+1} h_{n+2−i} f_i`. -/
def EsSol (f : ℕ → ℝ) : Prop :=
  ∀ n, h 0 * f (n + 2) = f n - ∑ i ∈ Ico 1 (n + 2), h (n + 2 - i) * f i
section
variable (x y : ℕ → ℝ)
/-- El determinante D_n = x_n y_{n+1} − x_{n+1} y_n, (8) de Grigutis–Jankauskas. -/
def D (n : ℕ) : ℝ := x n * y (n + 1) - x (n + 1) * y n
/-- D_j · c_{i,j}. -/
def cc (i j : ℕ) : ℝ := x i * y (j + 1) - y i * x (j + 1)
/-- D_j · d_{i,j}. -/
def dd (i j : ℕ) : ℝ := y i * x j - x i * y j
end

lemma h0_D_succ (x y : ℕ → ℝ) (hx : EsSol h x) (hy : EsSol h y) (j : ℕ) :
    h 0 * D x y (j + 1) = -D x y j + ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * cc x y i j := by
  have ex := hx j
  have ey := hy j
  rw [Finset.sum_Ico_succ_top (by omega : 1 ≤ j + 1)] at ex ey
  have hs : ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * cc x y i j =
      y (j + 1) * ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * x i -
        x (j + 1) * ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * y i := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib]
    refine sum_congr rfl (fun i _ => ?_)
    simp only [cc]; ring
  rw [hs]
  simp only [D]
  linear_combination x (j + 1) * ey - y (j + 1) * ex

lemma h0_cc_succ (x y : ℕ → ℝ) (hx : EsSol h x) (hy : EsSol h y) (j : ℕ) :
    h 0 * cc x y j (j + 1) =
      -(h 1 * D x y j + ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * dd x y i j) := by
  have ex := hx j
  have ey := hy j
  rw [Finset.sum_Ico_succ_top (by omega : 1 ≤ j + 1)] at ex ey
  have hs : ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * dd x y i j =
      x j * ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * y i -
        y j * ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * x i := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib]
    refine sum_congr rfl (fun i _ => ?_)
    simp only [dd]; ring
  rw [hs]
  have h1 : j + 2 - (j + 1) = 1 := by omega
  rw [h1] at ex ey
  simp only [D, cc]
  linear_combination x j * ey - y j * ex

lemma suma_masas (hsum : ∀ n, ∑ k ∈ range n, h k ≤ 1) (j : ℕ) :
    h 0 + h 1 + ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) ≤ 1 := by
  have e : ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) = ∑ k ∈ Ico 2 (j + 2), h k := by
    rw [Finset.sum_Ico_eq_sum_range, Finset.sum_Ico_eq_sum_range]
    have : j + 1 - 1 = j := by omega
    have : j + 2 - 2 = j := by omega
    simp only [*]
    rw [← Finset.sum_range_reflect]
    refine sum_congr rfl (fun i hi => ?_)
    simp at hi
    congr 1; omega
  rw [e]
  have := hsum (j + 2)
  rw [Finset.range_eq_Ico, ← Finset.sum_Ico_consecutive _ (by omega : 0 ≤ 2) (by omega : 2 ≤ j + 2)] at this
  simp [Finset.sum_range_succ] at this
  linarith

section
variable (x y : ℕ → ℝ)
/-- c_{i,j}: probabilidad de, desde i y sin ruina, entrar a [j,∞) en j. -/
noncomputable def c (i j : ℕ) : ℝ := cc x y i j / D x y j
/-- d_{i,j}: ídem, entrando en j+1. -/
noncomputable def d (i j : ℕ) : ℝ := dd x y i j / D x y j
/-- σ_j = ∑_{i=1}^{j} h_{j+2−i} c_{i,j}. -/
noncomputable def sig (j : ℕ) : ℝ := ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * c x y i j
/-- τ_j = ∑_{i=1}^{j} h_{j+2−i} d_{i,j}. -/
noncomputable def tau (j : ℕ) : ℝ := ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * d x y i j
end

/-- Invariante de la inducción. -/
def Inv (x y : ℕ → ℝ) (j : ℕ) : Prop :=
  D x y j ≠ 0 ∧ ∀ i ≤ j, 0 ≤ c x y i j ∧ 0 ≤ d x y i j ∧ c x y i j + d x y i j ≤ 1

theorem inv_all (x y : ℕ → ℝ) (hx : EsSol h x) (hy : EsSol h y)
    (hx0 : x 0 = 1) (hx1 : x 1 = 0) (hy0 : y 0 = 0) (hy1 : y 1 = 1)
    (hnn : ∀ k, 0 ≤ h k) (h0 : 0 < h 0) (hsum : ∀ n, ∑ k ∈ range n, h k ≤ 1) :
    ∀ j, Inv x y j := by
  intro j
  induction j with
  | zero =>
    refine ⟨?_, ?_⟩
    · simp [D, hx0, hx1, hy0, hy1]
    · intro i hi
      have : i = 0 := by omega
      subst this
      simp [c, d, cc, dd, D, hx0, hx1, hy0, hy1]
  | succ j ih =>
    obtain ⟨hD, hb⟩ := ih
    set σ := sig h x y j with hσ
    set τ := tau h x y j with hτ
    have hcc : ∀ i, cc x y i j = D x y j * c x y i j := fun i => by
      simp only [c]; field_simp
    have hdd : ∀ i, dd x y i j = D x y j * d x y i j := fun i => by
      simp only [d]; field_simp
    have hσ0 : 0 ≤ σ := sum_nonneg (fun i hi => mul_nonneg (hnn _)
      (hb i (by simp at hi; omega)).1)
    have hτ0 : 0 ≤ τ := sum_nonneg (fun i hi => mul_nonneg (hnn _)
      (hb i (by simp at hi; omega)).2.1)
    have hστ : σ + τ ≤ ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) := by
      rw [hσ, hτ, sig, tau, ← sum_add_distrib]
      apply sum_le_sum
      intro i hi
      have := (hb i (by simp at hi; omega)).2.2
      have := hnn (j + 2 - i)
      nlinarith
    have hm := suma_masas h hsum j
    have h1nn := hnn 1
    have hpos : h 0 + h 1 + τ ≤ 1 - σ := by linarith
    have hsc : ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * cc x y i j = D x y j * σ := by
      rw [hσ, sig, mul_sum]; exact sum_congr rfl (fun i _ => by rw [hcc]; ring)
    have hsd : ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * dd x y i j = D x y j * τ := by
      rw [hτ, tau, mul_sum]; exact sum_congr rfl (fun i _ => by rw [hdd]; ring)
    have hDs : h 0 * D x y (j + 1) = -D x y j * (1 - σ) := by
      rw [h0_D_succ h x y hx hy j, hsc]; ring
    have hccj : h 0 * cc x y j (j + 1) = -D x y j * (h 1 + τ) := by
      rw [h0_cc_succ h x y hx hy j, hsd]; ring
    have h1σ : 0 < 1 - σ := by linarith
    have hD1 : D x y (j + 1) ≠ 0 := by
      intro h'
      rw [h', mul_zero] at hDs
      have : D x y j * (1 - σ) = 0 := by linarith
      rcases mul_eq_zero.1 this with h'' | h''
      · exact hD h''
      · linarith
    have idc : ∀ i, D x y j * cc x y i (j + 1) =
        cc x y i j * cc x y j (j + 1) + dd x y i j * D x y (j + 1) := fun i => by
      simp only [cc, dd, D]; ring
    have idd : ∀ i, dd x y i (j + 1) = - cc x y i j := fun i => by
      simp only [cc, dd]; ring
    set α := (h 1 + τ) / (1 - σ) with hα
    set β := h 0 / (1 - σ) with hβ
    have hα0 : 0 ≤ α := div_nonneg (by linarith) h1σ.le
    have hβ0 : 0 ≤ β := div_nonneg h0.le h1σ.le
    have hαβ : α + β ≤ 1 := by
      rw [hα, hβ, ← add_div, div_le_one h1σ]; linarith
    have ec : ∀ i, c x y i (j + 1) = c x y i j * α + d x y i j := fun i => by
      have e1 := idc i
      have key : (1 - σ) * cc x y j (j + 1) = D x y (j + 1) * (h 1 + τ) := by
        apply mul_left_cancel₀ (ne_of_gt h0)
        linear_combination (1 - σ) * hccj - (h 1 + τ) * hDs
      simp only [c, d, hα]
      field_simp
      linear_combination (1 - σ) * e1 + cc x y i j * key
    have ed : ∀ i, d x y i (j + 1) = c x y i j * β := fun i => by
      simp only [c, d, hβ]
      field_simp
      rw [idd i]
      linear_combination (-(cc x y i j)) * hDs
    refine ⟨hD1, ?_⟩
    intro i hi
    rcases (show i ≤ j ∨ i = j + 1 by omega) with hij | rfl
    · obtain ⟨hc0, hd0, hcd⟩ := hb i hij
      rw [ec, ed]
      refine ⟨by positivity, by positivity, by nlinarith⟩
    · have e1 : c x y (j + 1) (j + 1) = 1 := by
        simp only [c]; rw [div_eq_one_iff_eq hD1]; simp only [cc, D]; ring
      have e2 : d x y (j + 1) (j + 1) = 0 := by
        simp only [d, dd]; ring_nf
      rw [e1, e2]; norm_num

/-- Fórmula de paso: D_{j+1} = −D_j · r_j con r_j = (1 − σ_j)/h₀ ≥ 1. -/
theorem D_succ (x y : ℕ → ℝ) (hx : EsSol h x) (hy : EsSol h y)
    (hx0 : x 0 = 1) (hx1 : x 1 = 0) (hy0 : y 0 = 0) (hy1 : y 1 = 1)
    (hnn : ∀ k, 0 ≤ h k) (h0 : 0 < h 0) (hsum : ∀ n, ∑ k ∈ range n, h k ≤ 1) (j : ℕ) :
    D x y (j + 1) = -D x y j * ((1 - sig h x y j) / h 0) ∧
      1 ≤ (1 - sig h x y j) / h 0 := by
  obtain ⟨hD, hb⟩ := inv_all h x y hx hy hx0 hx1 hy0 hy1 hnn h0 hsum j
  have hcc : ∀ i, cc x y i j = D x y j * c x y i j := fun i => by
    simp only [c]; field_simp
  have hsc : ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) * cc x y i j = D x y j * sig h x y j := by
    rw [sig, mul_sum]; exact sum_congr rfl (fun i _ => by rw [hcc]; ring)
  have hDs : h 0 * D x y (j + 1) = -D x y j * (1 - sig h x y j) := by
    rw [h0_D_succ h x y hx hy j, hsc]; ring
  have hσ : sig h x y j ≤ ∑ i ∈ Ico 1 (j + 1), h (j + 2 - i) := by
    rw [sig]
    apply sum_le_sum
    intro i hi
    obtain ⟨hc0, hd0, hcd⟩ := hb i (by simp at hi; omega)
    have := hnn (j + 2 - i)
    nlinarith
  have hm := suma_masas h hsum j
  have h1nn := hnn 1
  refine ⟨?_, ?_⟩
  · field_simp
    linear_combination hDs
  · rw [le_div_iff₀ h0]; linarith

/-- **Conjetura de Grigutis–Jankauskas** (Results Math. 77 (2022), Conjecture 1). -/
theorem grigutis_jankauskas (x y : ℕ → ℝ) (hx : EsSol h x) (hy : EsSol h y)
    (hx0 : x 0 = 1) (hx1 : x 1 = 0) (hy0 : y 0 = 0) (hy1 : y 1 = 1)
    (hnn : ∀ k, 0 ≤ h k) (h0 : 0 < h 0) (hsum : ∀ n, ∑ k ∈ range n, h k ≤ 1) (n : ℕ) :
    1 ≤ D x y (2 * n) ∧ D x y (2 * n) ≤ D x y (2 * n + 2) ∧
      D x y (2 * n + 3) ≤ D x y (2 * n + 1) ∧ D x y (2 * n + 1) ≤ -1 := by
  have paso := D_succ h x y hx hy hx0 hx1 hy0 hy1 hnn h0 hsum
  -- dos pasos: D_{j+2} = D_j · r_j r_{j+1}, con r_j r_{j+1} ≥ 1
  have dos : ∀ j, ∃ r, 1 ≤ r ∧ D x y (j + 2) = D x y j * r := by
    intro j
    obtain ⟨e1, r1⟩ := paso j
    obtain ⟨e2, r2⟩ := paso (j + 1)
    refine ⟨(1 - sig h x y j) / h 0 * ((1 - sig h x y (j + 1)) / h 0), by nlinarith, ?_⟩
    rw [e2, e1]; ring
  have par : ∀ n, 1 ≤ D x y (2 * n) := by
    intro n
    induction n with
    | zero => simp [D, hx0, hx1, hy0, hy1]
    | succ n ih =>
      obtain ⟨r, hr, e⟩ := dos (2 * n)
      rw [show 2 * (n + 1) = 2 * n + 2 by ring, e]
      nlinarith
  have impar : ∀ n, D x y (2 * n + 1) ≤ -1 := by
    intro n
    obtain ⟨e, r⟩ := paso (2 * n)
    rw [e]
    have := par n
    nlinarith
  refine ⟨par n, ?_, ?_, impar n⟩
  · obtain ⟨r, hr, e⟩ := dos (2 * n)
    rw [e]; have := par n; nlinarith
  · obtain ⟨r, hr, e⟩ := dos (2 * n + 1)
    rw [show 2 * n + 3 = 2 * n + 1 + 2 by ring, e]; have := impar n; nlinarith

/-! ### Las sucesiones x_n, y_n existen (las hipótesis no son vacías) -/

set_option linter.unusedTactic false in
/-- Solución de la recurrencia con valores iniciales f₀ = a, f₁ = b. -/
noncomputable def sol (a b : ℝ) : ℕ → ℝ
  | 0 => a
  | 1 => b
  | (n + 2) => (sol a b n - ∑ i : Fin (n + 1), h (n + 1 - i) * sol a b (i + 1)) / h 0
decreasing_by all_goals (simp_wf; try omega)

lemma sol_esSol (h0 : h 0 ≠ 0) (a b : ℝ) : EsSol h (sol h a b) := by
  intro n
  rw [sol]
  have e : ∑ i : Fin (n + 1), h (n + 1 - i) * sol h a b (i + 1) =
      ∑ i ∈ Ico 1 (n + 2), h (n + 2 - i) * sol h a b i := by
    rw [Fin.sum_univ_eq_sum_range (fun i => h (n + 1 - i) * sol h a b (i + 1)),
      Finset.sum_Ico_eq_sum_range]
    refine sum_congr (by congr 1) (fun i hi => ?_)
    simp at hi
    rw [show n + 2 - (1 + i) = n + 1 - i by omega, add_comm 1 i]
  rw [e]
  field_simp

/-- Las sucesiones x_n, y_n de Grigutis–Jankauskas. -/
noncomputable def xGJ : ℕ → ℝ := sol h 1 0
noncomputable def yGJ : ℕ → ℝ := sol h 0 1

/-- La conjetura, para las sucesiones x_n, y_n definidas por la recurrencia. -/
theorem grigutis_jankauskas' (hnn : ∀ k, 0 ≤ h k) (h0 : 0 < h 0)
    (hsum : ∀ n, ∑ k ∈ range n, h k ≤ 1) (n : ℕ) :
    1 ≤ D (xGJ h) (yGJ h) (2 * n) ∧ D (xGJ h) (yGJ h) (2 * n) ≤ D (xGJ h) (yGJ h) (2 * n + 2) ∧
      D (xGJ h) (yGJ h) (2 * n + 3) ≤ D (xGJ h) (yGJ h) (2 * n + 1) ∧
        D (xGJ h) (yGJ h) (2 * n + 1) ≤ -1 :=
  grigutis_jankauskas h _ _ (sol_esSol h h0.ne' 1 0) (sol_esSol h h0.ne' 0 1)
    (by simp [sol]) (by simp [sol]) (by simp [sol]) (by simp [sol])
    hnn h0 hsum n

/-- Prueba de cordura: h = (1/3, 1/3, 1/3, 0, …) cumple las tres hipótesis
(incluida la de sumas parciales ≤ 1) y el teorema se le aplica. -/
noncomputable def hTercios (k : ℕ) : ℝ := if k < 3 then 1 / 3 else 0

lemma hTercios_sum (n : ℕ) : ∑ k ∈ range n, hTercios k ≤ 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    rcases (show n < 3 ∨ 3 ≤ n by omega) with hn | hn
    · interval_cases n <;> simp [Finset.sum_range_succ, hTercios] <;> norm_num
    · have h0 : hTercios n = 0 := by simp only [hTercios]; split_ifs <;> first | rfl | omega
      rw [h0]; linarith

example (n : ℕ) :
    1 ≤ D (xGJ hTercios) (yGJ hTercios) (2 * n) ∧
      D (xGJ hTercios) (yGJ hTercios) (2 * n) ≤ D (xGJ hTercios) (yGJ hTercios) (2 * n + 2) ∧
      D (xGJ hTercios) (yGJ hTercios) (2 * n + 3) ≤ D (xGJ hTercios) (yGJ hTercios) (2 * n + 1) ∧
      D (xGJ hTercios) (yGJ hTercios) (2 * n + 1) ≤ -1 :=
  grigutis_jankauskas' hTercios
    (fun k => by unfold hTercios; split_ifs <;> norm_num)
    (by norm_num [hTercios]) hTercios_sum n

end DeterminantesRuina

#print axioms DeterminantesRuina.grigutis_jankauskas'
