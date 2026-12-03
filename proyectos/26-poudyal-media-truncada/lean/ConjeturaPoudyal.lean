/-
Proyecto 26 — Conjetura 1 de Poudyal (Risks 12(3):45, 2024): la media truncada linealizada
g_{tT}(θ) con datos agrupados es estrictamente creciente en θ para la exponencial de media θ.
Ver `../PRUEBA.md`.

1. `media_estricta`: si los pesos w (en θ) y w' (en θ') cumplen TP2 en (índice, θ) y los
   valores m crecen, la media ponderada con w' es ≥ que con w; estricta si hay un par
   i < j con m i < m j y TP2 estricto (forma de productos cruzados, sin dividir).
2. `tp2_exp`: para 0 < θ < θ' y grupos [a,b], [c,d] con b ≤ c, las probabilidades de grupo
   de la exponencial son TP2 estrictas (Cauchy, teorema del valor medio).
3. `conjetura_poudyal`: la media de una mezcla de trozos uniformes, con peso
   α_k · P_{grupo k}(θ), es estrictamente creciente en θ si hay al menos dos trozos.
-/
import Mathlib

namespace Poudyal

open Finset Real

/-- Media ponderada con pesos TP2: versión estricta en productos cruzados. -/
theorem media_estricta {n : ℕ} (w w' m : Fin n → ℝ)
    (hm : Monotone m) (htp : ∀ i j, i ≤ j → w' i * w j ≤ w' j * w i)
    (i0 j0 : Fin n) (hij : m i0 < m j0) (hstr : w' i0 * w j0 < w' j0 * w i0) :
    (∑ i, w i * m i) * (∑ j, w' j) < (∑ i, w' i * m i) * (∑ j, w j) := by
  set T : Fin n → Fin n → ℝ := fun i j => (w' i * w j - w' j * w i) * (m i - m j) with hT
  have hterm : ∀ i j, 0 ≤ T i j := by
    intro i j
    rcases le_total i j with h | h
    · have h1 := htp i j h
      have h2 := hm h
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    · have h1 := htp j i h
      have h2 := hm h
      exact mul_nonneg (by linarith) (by linarith)
  have hlt : i0 < j0 := by
    by_contra h
    rw [not_lt] at h
    have := hm h
    linarith
  have hpos : 0 < T i0 j0 :=
    mul_pos_of_neg_of_neg (by linarith) (by linarith)
  have hsum : 0 < ∑ i, ∑ j, T i j := by
    apply Finset.sum_pos' (fun i _ => Finset.sum_nonneg fun j _ => hterm i j)
    exact ⟨i0, Finset.mem_univ _,
      Finset.sum_pos' (fun j _ => hterm i0 j) ⟨j0, Finset.mem_univ _, hpos⟩⟩
  have hexp : ∑ i, ∑ j, T i j
      = 2 * ((∑ i, w' i * m i) * (∑ j, w j) - (∑ i, w i * m i) * (∑ j, w' j)) := by
    have e1 : ∑ i, ∑ j, T i j
        = ∑ i, ∑ j, (w' i * m i) * w j - ∑ i, ∑ j, (w i * m i) * w' j
          - ∑ i, ∑ j, w' i * (w j * m j) + ∑ i, ∑ j, w i * (w' j * m j) := by
      simp only [hT, ← sum_sub_distrib, ← sum_add_distrib]
      refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
      ring
    have e3 : ∑ i, ∑ j, w' i * (w j * m j) = ∑ i, ∑ j, (w i * m i) * w' j := by
      rw [sum_comm]
      refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
      ring
    have e4 : ∑ i, ∑ j, w i * (w' j * m j) = ∑ i, ∑ j, (w' i * m i) * w j := by
      rw [sum_comm]
      refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
      ring
    rw [e1, e3, e4, ← sum_mul_sum, ← sum_mul_sum]
    ring
  linarith

/-- Valor medio de Cauchy para G(x) = exp(-x/θ), H(x) = exp(-x/θ'), en forma de productos. -/
lemma cauchy_exp {θ θ' a b : ℝ} (hθ : 0 < θ) (hθ' : 0 < θ') (hab : a < b) :
    ∃ ξ ∈ Set.Ioo a b,
      (exp (-a / θ') - exp (-b / θ')) * ((1 / θ) * exp (-ξ / θ))
        = (exp (-a / θ) - exp (-b / θ)) * ((1 / θ') * exp (-ξ / θ')) := by
  have hd : ∀ (s : ℝ), 0 < s → ∀ x : ℝ,
      HasDerivAt (fun y => exp (-y / s)) (-(1 / s) * exp (-x / s)) x := by
    intro s hs x
    have h1 : HasDerivAt (fun y : ℝ => -y / s) (-1 / s) x := by
      simpa using ((hasDerivAt_id x).neg).div_const s
    have := h1.exp
    convert this using 1
    ring
  obtain ⟨ξ, hξ, h⟩ := exists_ratio_hasDerivAt_eq_ratio_slope
    (fun y => exp (-y / θ)) (fun x => -(1 / θ) * exp (-x / θ)) hab
    (by fun_prop) (fun x _ => hd θ hθ x)
    (fun y => exp (-y / θ')) (fun x => -(1 / θ') * exp (-x / θ'))
    (by fun_prop) (fun x _ => hd θ' hθ' x)
  refine ⟨ξ, hξ, ?_⟩
  linarith

/-- TP2 estricta de las probabilidades de grupo de la exponencial de media θ:
P_{[a,b]}(θ') · P_{[c,d]}(θ) < P_{[c,d]}(θ') · P_{[a,b]}(θ) si θ < θ' y b ≤ c. -/
theorem tp2_exp {θ θ' a b c d : ℝ} (hθ : 0 < θ) (hθθ' : θ < θ')
    (hab : a < b) (hbc : b ≤ c) (hcd : c < d) :
    (exp (-a / θ') - exp (-b / θ')) * (exp (-c / θ) - exp (-d / θ))
      < (exp (-c / θ') - exp (-d / θ')) * (exp (-a / θ) - exp (-b / θ)) := by
  have hθ' : 0 < θ' := lt_trans hθ hθθ'
  obtain ⟨ξ, ⟨hξa, hξb⟩, h1⟩ := cauchy_exp hθ hθ' hab
  obtain ⟨η, ⟨hηc, hηd⟩, h2⟩ := cauchy_exp hθ hθ' hcd
  have hξη : ξ < η := by linarith
  -- diferencias positivas de H
  have hX : 0 < exp (-a / θ') - exp (-b / θ') := by
    have : -b / θ' < -a / θ' := div_lt_div_of_pos_right (by linarith) hθ'
    linarith [exp_lt_exp.mpr this]
  have hY : 0 < exp (-c / θ') - exp (-d / θ') := by
    have : -d / θ' < -c / θ' := div_lt_div_of_pos_right (by linarith) hθ'
    linarith [exp_lt_exp.mpr this]
  set X := exp (-a / θ') - exp (-b / θ')
  set Y := exp (-c / θ') - exp (-d / θ')
  set gA := exp (-a / θ) - exp (-b / θ)
  set gC := exp (-c / θ) - exp (-d / θ)
  set l := 1 / θ with hl
  set k := 1 / θ' with hk
  have hk0 : 0 < k := by positivity
  have hl0 : 0 < l := by positivity
  have hkl : k < l := one_div_lt_one_div_of_lt hθ hθθ'
  -- exponentes: -x/θ = -l x
  have ex : ∀ x, exp (-x / θ) = exp (-(l * x)) := fun x => by rw [hl]; congr 1; ring
  have ex' : ∀ x, exp (-x / θ') = exp (-(k * x)) := fun x => by rw [hk]; congr 1; ring
  rw [ex, ex'] at h1 h2
  -- clave: exp(-lη - kξ) < exp(-lξ - kη)
  have hkey : exp (-(l * η)) * exp (-(k * ξ)) < exp (-(l * ξ)) * exp (-(k * η)) := by
    rw [← exp_add, ← exp_add]
    apply exp_lt_exp.mpr
    nlinarith
  have hEξ : 0 < exp (-(k * ξ)) := exp_pos _
  have hEη : 0 < exp (-(k * η)) := exp_pos _
  -- multiplicamos la meta por k² e^{-kξ} e^{-kη} > 0
  have hM : 0 < k * exp (-(k * ξ)) * (k * exp (-(k * η))) := by positivity
  have goal' : X * gC * (k * exp (-(k * ξ)) * (k * exp (-(k * η))))
      < Y * gA * (k * exp (-(k * ξ)) * (k * exp (-(k * η)))) := by
    have eL : X * gC * (k * exp (-(k * ξ)) * (k * exp (-(k * η))))
        = X * Y * l * k * (exp (-(l * η)) * exp (-(k * ξ))) := by
      have : gC * (k * exp (-(k * η))) = Y * (l * exp (-(l * η))) := by linarith
      calc X * gC * (k * exp (-(k * ξ)) * (k * exp (-(k * η))))
          = X * (gC * (k * exp (-(k * η)))) * (k * exp (-(k * ξ))) := by ring
        _ = X * (Y * (l * exp (-(l * η)))) * (k * exp (-(k * ξ))) := by rw [this]
        _ = _ := by ring
    have eR : Y * gA * (k * exp (-(k * ξ)) * (k * exp (-(k * η))))
        = X * Y * l * k * (exp (-(l * ξ)) * exp (-(k * η))) := by
      have : gA * (k * exp (-(k * ξ))) = X * (l * exp (-(l * ξ))) := by linarith
      calc Y * gA * (k * exp (-(k * ξ)) * (k * exp (-(k * η))))
          = Y * (gA * (k * exp (-(k * ξ)))) * (k * exp (-(k * η))) := by ring
        _ = Y * (X * (l * exp (-(l * ξ)))) * (k * exp (-(k * η))) := by rw [this]
        _ = _ := by ring
    rw [eL, eR]
    have hXY : 0 < X * Y * l * k := by positivity
    exact mul_lt_mul_of_pos_left hkey hXY
  exact lt_of_mul_lt_mul_right goal' hM.le

/-- Conjetura 1 de Poudyal (forma abstracta): n trozos ordenados, el trozo k dentro del grupo
[lo k, hi k] (grupos ordenados y distintos), con fracción α k > 0 y media m k estrictamente
creciente; peso α k · P_{[lo k, hi k]}(θ) bajo la exponencial de media θ. Con al menos dos
trozos, la media de la mezcla es estrictamente creciente en θ. -/
theorem conjetura_poudyal {n : ℕ} (lo hi α m : Fin n → ℝ)
    (hgr : ∀ k, lo k < hi k) (hord : ∀ k k', k < k' → hi k ≤ lo k')
    (hα : ∀ k, 0 < α k) (hm : StrictMono m) (i0 j0 : Fin n) (h01 : i0 < j0)
    {θ θ' : ℝ} (hθ : 0 < θ) (hθθ' : θ < θ') :
    let w : ℝ → Fin n → ℝ := fun s k => α k * (exp (-lo k / s) - exp (-hi k / s))
    (∑ k, w θ k * m k) / (∑ k, w θ k) < (∑ k, w θ' k * m k) / (∑ k, w θ' k) := by
  intro w
  have hθ' : 0 < θ' := lt_trans hθ hθθ'
  have hP : ∀ s, 0 < s → ∀ k, 0 < w s k := by
    intro s hs k
    have : -hi k / s < -lo k / s := div_lt_div_of_pos_right (by linarith [hgr k]) hs
    exact mul_pos (hα k) (by linarith [exp_lt_exp.mpr this])
  have hS : ∀ s, 0 < s → 0 < ∑ k, w s k := by
    intro s hs
    have : Nonempty (Fin n) := ⟨i0⟩
    exact Finset.sum_pos (fun k _ => hP s hs k) Finset.univ_nonempty
  have htp : ∀ i j, i < j → w θ' i * w θ j < w θ' j * w θ i := by
    intro i j hij
    have h := tp2_exp hθ hθθ' (hgr i) (hord i j hij) (hgr j)
    have hαα : 0 < α i * α j := mul_pos (hα i) (hα j)
    have := mul_lt_mul_of_pos_left h hαα
    simp only [w]
    nlinarith [this]
  have htp' : ∀ i j, i ≤ j → w θ' i * w θ j ≤ w θ' j * w θ i := by
    intro i j hij
    rcases hij.lt_or_eq with h | h
    · exact (htp i j h).le
    · subst h; exact le_of_eq (by ring)
  have key := media_estricta (w θ) (w θ') m hm.monotone htp' i0 j0 (hm h01) (htp i0 j0 h01)
  rw [div_lt_div_iff₀ (hS θ hθ) (hS θ' hθ')]
  linarith

end Poudyal
