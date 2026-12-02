/-
Proyecto 04 — Piezas algebraicas del Teorema 1 y de los Corolarios 2–3 (ver `../TEOREMA.md`).

1. `cheb_finito`: núcleo de la suficiencia para previas de soporte finito. Si la razón de
   verosimilitudes L'/L es no decreciente en r (en forma de productos cruzados, sin dividir)
   y f es no decreciente, entonces la esperanza posterior de f crece:
     (Σ π L f)(Σ π L') ≤ (Σ π L' f)(Σ π L).
2. `dos_puntos_necesidad`: núcleo de la necesidad (Paso 5): con previa de dos puntos,
   P(S>0) es afín creciente en el peso posterior del punto mayor.
3. `panjer_combinacion`: q_n = a + b/(n+1) es combinación convexa de a y a+b (Corolario 2).
4. `no_go`: si a(r)/r^ν es no decreciente, 0 ≤ a < 1 y el soporte no es acotado, a ≡ 0
   (Corolario 3).
-/
import Mathlib

namespace Credibilidad

open Finset

/-- Núcleo de la suficiencia (Paso 3a) para previas de soporte finito. -/
theorem cheb_finito {ι : Type*} (s : Finset ι) (r π L L' f : ι → ℝ)
    (hπ : ∀ i ∈ s, 0 ≤ π i)
    (hmlr : ∀ i ∈ s, ∀ j ∈ s, r i ≤ r j → L' i * L j ≤ L' j * L i)
    (hf : ∀ i ∈ s, ∀ j ∈ s, r i ≤ r j → f i ≤ f j) :
    (∑ i ∈ s, π i * L i * f i) * (∑ j ∈ s, π j * L' j)
      ≤ (∑ i ∈ s, π i * L' i * f i) * (∑ j ∈ s, π j * L j) := by
  -- cada término de la doble suma es no negativo
  have hterm : ∀ i ∈ s, ∀ j ∈ s,
      0 ≤ π i * π j * ((L' i * L j - L' j * L i) * (f i - f j)) := by
    intro i hi j hj
    have hpp : 0 ≤ π i * π j := mul_nonneg (hπ i hi) (hπ j hj)
    rcases le_total (r i) (r j) with h | h
    · have h1 := hmlr i hi j hj h
      have h2 := hf i hi j hj h
      exact mul_nonneg hpp (mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith))
    · have h1 := hmlr j hj i hi h
      have h2 := hf j hj i hi h
      exact mul_nonneg hpp (mul_nonneg (by linarith) (by linarith))
  have hsum : 0 ≤ ∑ i ∈ s, ∑ j ∈ s, π i * π j * ((L' i * L j - L' j * L i) * (f i - f j)) :=
    sum_nonneg fun i hi => sum_nonneg fun j hj => hterm i hi j hj
  -- la doble suma es 2 · (lado derecho − lado izquierdo)
  have hexp : ∑ i ∈ s, ∑ j ∈ s, π i * π j * ((L' i * L j - L' j * L i) * (f i - f j))
      = 2 * ((∑ i ∈ s, π i * L' i * f i) * (∑ j ∈ s, π j * L j)
          - (∑ i ∈ s, π i * L i * f i) * (∑ j ∈ s, π j * L' j)) := by
    have e1 : ∑ i ∈ s, ∑ j ∈ s, π i * π j * ((L' i * L j - L' j * L i) * (f i - f j))
        = ∑ i ∈ s, ∑ j ∈ s, (π i * L' i * f i) * (π j * L j)
          - ∑ i ∈ s, ∑ j ∈ s, (π i * L i * f i) * (π j * L' j)
          - ∑ i ∈ s, ∑ j ∈ s, (π i * L' i) * (π j * L j * f j)
          + ∑ i ∈ s, ∑ j ∈ s, (π i * L i) * (π j * L' j * f j) := by
      simp only [← sum_sub_distrib, ← sum_add_distrib]
      refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
      ring
    have e3 : ∑ i ∈ s, ∑ j ∈ s, (π i * L' i) * (π j * L j * f j)
        = ∑ i ∈ s, ∑ j ∈ s, (π i * L i * f i) * (π j * L' j) := by
      rw [sum_comm]
      refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
      ring
    have e4 : ∑ i ∈ s, ∑ j ∈ s, (π i * L i) * (π j * L' j * f j)
        = ∑ i ∈ s, ∑ j ∈ s, (π i * L' i * f i) * (π j * L j) := by
      rw [sum_comm]
      refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
      ring
    rw [e1, e3, e4, ← sum_mul_sum, ← sum_mul_sum]
    ring
  linarith

/-- Núcleo de la necesidad (Paso 5): con previa en dos puntos y pesos posteriores `w ≤ w'`
fallando (`w' < w`), si `p0 r₂ < p0 r₁` entonces P(S>0) baja estrictamente. -/
theorem dos_puntos_necesidad (p01 p02 w w' : ℝ) (hp : p02 < p01) (hw : w' < w) :
    (1 - w') * (1 - p01) + w' * (1 - p02) < (1 - w) * (1 - p01) + w * (1 - p02) := by
  nlinarith

/-- Corolario 2: q_n = a + b/(n+1) es combinación convexa de `a` y `a + b`. -/
theorem panjer_combinacion (a b : ℝ) (n : ℕ) :
    a + b / (n + 1) = (1 - 1 / ((n : ℝ) + 1)) * a + (1 / ((n : ℝ) + 1)) * (a + b) := by
  have : (n : ℝ) + 1 ≠ 0 := by positivity
  field_simp
  ring

/-- Corolario 3 (no-go): si `a(r)/r^ν` es no decreciente en `R`, `a < 1` en `R`, `ν > 0`
y `R` no es acotado superiormente, entonces `a r₀ ≤ 0` para todo `r₀ ∈ R`. -/
theorem no_go (R : Set ℝ) (a : ℝ → ℝ) (ν : ℝ) (hν : 0 < ν)
    (hpos : ∀ r ∈ R, 0 < r)
    (hmono : ∀ r₁ ∈ R, ∀ r₂ ∈ R, r₁ ≤ r₂ → a r₁ / r₁ ^ ν ≤ a r₂ / r₂ ^ ν)
    (hlt : ∀ r ∈ R, a r < 1)
    (hunb : ∀ M : ℝ, ∃ r ∈ R, M ≤ r) :
    ∀ r₀ ∈ R, a r₀ ≤ 0 := by
  intro r₀ h₀
  by_contra hneg
  rw [not_le] at hneg
  have hr₀ := hpos r₀ h₀
  set c := a r₀ / r₀ ^ ν with hc
  have hcpos : 0 < c := div_pos hneg (Real.rpow_pos_of_pos hr₀ ν)
  -- elegimos r ≥ r₀ con r^ν ≥ 1/c
  obtain ⟨r, hr, hrM⟩ := hunb (max r₀ ((1 / c) ^ (1 / ν)))
  have hrpos := hpos r hr
  have hr₀r : r₀ ≤ r := le_trans (le_max_left _ _) hrM
  have hbig : 1 / c ≤ r ^ ν := by
    have h1 : (1 / c) ^ (1 / ν) ≤ r := le_trans (le_max_right _ _) hrM
    have h2 : ((1 / c) ^ (1 / ν)) ^ ν ≤ r ^ ν :=
      Real.rpow_le_rpow (Real.rpow_nonneg (by positivity) _) h1 hν.le
    rwa [← Real.rpow_mul (by positivity), one_div_mul_cancel hν.ne', Real.rpow_one] at h2
  have hm := hmono r₀ h₀ r hr hr₀r
  have hrν : 0 < r ^ ν := Real.rpow_pos_of_pos hrpos ν
  have : c * r ^ ν ≤ a r := by
    rw [le_div_iff₀ hrν] at hm; linarith
  have h1 : 1 ≤ c * r ^ ν := by
    rw [div_le_iff₀ hcpos] at hbig; linarith
  linarith [hlt r hr]

end Credibilidad
