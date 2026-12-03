/-
Proyecto 21 — Aritmética del contraejemplo para n ≥ 3 (ver `../PRUEBA_n3.md`).
s = 1/(2(n−1)); izquierda = β((n−1)(1−s) + s); derecha (cota) = nβ/2.
-/
import Mathlib

namespace MezclasCuantiles

theorem izq_gt_der_n (n : ℕ) (hn : 3 ≤ n) (β : ℚ) (hβ : 0 < β) :
    n * β / 2 < β * ((n - 1) * (1 - 1 / (2 * (n - 1))) + 1 / (2 * (n - 1))) := by
  have hn' : (3 : ℚ) ≤ n := by exact_mod_cast hn
  have h1 : (0 : ℚ) < 2 * (n - 1) := by linarith
  have hne : (n : ℚ) - 1 ≠ 0 := by linarith
  have key : β * ((n - 1) * (1 - 1 / (2 * (n - 1))) + 1 / (2 * (n - 1))) - n * β / 2
      = β * ((n - 3) / 2 + 1 / (2 * (n - 1))) := by
    field_simp
    ring
  have : 0 < β * ((n - 3) / 2 + 1 / (2 * (n - 1))) := by
    apply mul_pos hβ
    have : (0 : ℚ) ≤ (n - 3) / 2 := by linarith
    have : (0 : ℚ) < 1 / (2 * (n - 1)) := by positivity
    linarith
  linarith

/-- La densidad es decreciente: α = (1 − β(1−s))/s ≥ β cuando 0 < s < 1 y β ≤ 1. -/
theorem alpha_ge_beta (s β : ℚ) (hs0 : 0 < s) (hβ1 : β ≤ 1) :
    β ≤ (1 - β * (1 - s)) / s := by
  rw [le_div_iff₀ hs0]
  nlinarith

end MezclasCuantiles
