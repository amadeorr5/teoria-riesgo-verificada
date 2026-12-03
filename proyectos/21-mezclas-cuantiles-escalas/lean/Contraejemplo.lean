/-
Proyecto 21 — Núcleo algebraico del contraejemplo a la versión (iii) de la conjetura de
Chen–Liu–Liu–Wang (mezclas de cuantiles), con n = 2 y F = ley de U² (densidad 1/(2√x) en (0,1]).

Para 0 < c ≤ min(a, 2 − a), b = 2 − a (corregido; antes decía min(a,1), que está mal para a > 1):
* máx P(X+Y = c) en D₂(F^a, F^b) = √c · (1/√a + 1/√b − √a/(√2√b) − √b/(√2√a))  (izquierda),
* máx P(X+Y = c) en D₂(F, F)     = √c · (2 − √2)                                (derecha).
Acá se prueba que izquierda > derecha para todo a ∈ (0,2) con a ≠ 1 (el factor √c se cancela),
y la versión exacta del ejemplo escalonado (5/9 > 1/3). La reducción a estas fórmulas
(masa máxima de un átomo = ∫ min(g₁(x), g₂(c−x)) dx) está en papel, en `../PRUEBA.md`.
-/
import Mathlib

namespace MezclasCuantiles

/-- Núcleo: si u, v > 0, u² + v² = 2 y u ≠ v, entonces √2 (u+v) − 2 > (2√2 − 2) u v. -/
theorem nucleo (u v : ℝ) (hu : 0 < u) (hv : 0 < v) (h : u ^ 2 + v ^ 2 = 2) (hne : u ≠ v) :
    (2 * Real.sqrt 2 - 2) * (u * v) < Real.sqrt 2 * (u + v) - 2 := by
  set r := Real.sqrt 2 with hr
  have hr2 : r ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hr0 : 0 < r := Real.sqrt_pos.mpr (by norm_num)
  have hr1 : 1 < r := by nlinarith
  have hd : 0 < (u - v) ^ 2 := by positivity
  have huv : 0 < u * v := mul_pos hu hv
  -- p = u + v cumple r < p < 2
  have hp2 : (u + v) ^ 2 < 4 := by nlinarith
  have hp_lt : u + v < 2 := by nlinarith
  have hp_gt : r < u + v := by nlinarith
  have key : 0 < (r - 1) * ((2 - (u + v)) * ((u + v) - r)) :=
    mul_pos (by linarith) (mul_pos (by linarith) (by linarith))
  nlinarith [key]

/-- Forma cerrada: para a ∈ (0,2), a ≠ 1, la masa atómica máxima normalizada de la izquierda
supera a la de la derecha, 2 − √2. -/
theorem izquierda_gt_derecha (a : ℝ) (ha0 : 0 < a) (ha2 : a < 2) (ha1 : a ≠ 1) :
    2 - Real.sqrt 2 <
      1 / Real.sqrt a + 1 / Real.sqrt (2 - a)
        - Real.sqrt a / (Real.sqrt 2 * Real.sqrt (2 - a))
        - Real.sqrt (2 - a) / (Real.sqrt 2 * Real.sqrt a) := by
  set u := Real.sqrt a with hu_def
  set v := Real.sqrt (2 - a) with hv_def
  set r := Real.sqrt 2 with hr_def
  have hu : 0 < u := Real.sqrt_pos.mpr ha0
  have hv : 0 < v := Real.sqrt_pos.mpr (by linarith)
  have hr0 : 0 < r := Real.sqrt_pos.mpr (by norm_num)
  have hr2 : r ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hu2 : u ^ 2 = a := Real.sq_sqrt ha0.le
  have hv2 : v ^ 2 = 2 - a := Real.sq_sqrt (by linarith)
  have hne : u ≠ v := by
    intro h
    apply ha1
    have : u ^ 2 = v ^ 2 := by rw [h]
    linarith
  have hn := nucleo u v hu hv (by rw [hu2, hv2]; ring) hne
  -- igualdad: el lado derecho es (r(u+v) − 2)/(r u v)
  have hexpr : 1 / u + 1 / v - u / (r * v) - v / (r * u) = (r * (u + v) - (u ^ 2 + v ^ 2)) / (r * u * v) := by
    field_simp
    ring
  have hn' : (2 * r - 2) * (u * v) < r * (u + v) - 2 := hn
  have hid : (2 - r) * (r * u * v) = (2 * r - 2) * (u * v) := by
    linear_combination (-(u * v)) * hr2
  rw [hexpr, hu2, hv2, lt_div_iff₀ (by positivity), hid]
  linarith

/-- Ejemplo escalonado exacto: F con densidad 2 en [0,1/4) y 2/3 en [1/4,1], a = 1/2, b = 3/2, c = 1/2.
Izquierda: (4/9)(1/8) + (4/3)(3/8) = 5/9. Derecha: 2(F(1/2) − F(1/4)) = 2 · (2/3)(1/4) = 1/3. -/
theorem escalonado : (2 : ℚ) * ((2 / 3) * (1 / 4)) < (4 / 9) * (1 / 8) + (4 / 3) * (3 / 8) := by
  norm_num

end MezclasCuantiles
