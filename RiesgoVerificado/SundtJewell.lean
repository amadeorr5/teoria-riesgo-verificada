/-
Copyright (c) 2026 Amadeo Rodríguez Ribas. All rights reserved.
Released under Apache 2.0 license.
-/
import Mathlib

/-!
# El teorema de Sundt y Jewell: la clase (a, b, 0)

Una sucesión `p : ℕ → ℝ` es una distribución de la **clase (a, b, 0)** si es una distribución
de probabilidad en `ℕ` (no negativa, con `HasSum p 1`) y cumple, para todo `n ≥ 1`,

  `p n = (a + b / n) * p (n - 1)`,

que acá escribimos sin divisiones por cero ni restas truncadas como
`p (n + 1) = (a + b / (n + 1)) * p n` para todo `n : ℕ`.

El teorema de Sundt y Jewell (1981) dice que las únicas posibilidades son la degenerada en 0,
la Poisson, la binomial negativa y la binomial, con parámetros determinados por `(a, b)`.

## Resultados principales

* `SundtJewell.closed_form` (lema 1): `p n = p 0 * ∏_{k < n} (a + b / (k + 1))`.
* `SundtJewell.p_zero_pos` (lema 0): `0 < p 0`.
* `SundtJewell.not_add_neg` (lema 2): `a + b < 0` es imposible.
* `SundtJewell.degenerate_of_add_eq_zero` (lema 3): `a + b = 0` da la degenerada.
* `SundtJewell.poisson_of_a_eq_zero` (lema 4): `a = 0` da Poisson con `λ = b`.
* `SundtJewell.not_one_le_a` (lema 5a): `a ≥ 1` es imposible.
* `SundtJewell.negBinomial_of_a_pos` (lema 5b): `0 < a < 1` da binomial negativa.
* `SundtJewell.binomial_of_a_neg` (lema 6): `a < 0` da binomial con `b = -a (m + 1)`.
* `SundtJewell.sundt_jewell`: el teorema completo.
* `SundtJewell.isAB0_poisson`, etc.: cada familia cumple las hipótesis (el recíproco, y prueba de
  que las hipótesis son satisfacibles).
-/

open Finset Real

namespace SundtJewell

/-- `p` es una distribución de probabilidad en `ℕ` de la clase `(a, b, 0)`. -/
structure IsAB0 (a b : ℝ) (p : ℕ → ℝ) : Prop where
  nonneg : ∀ n, 0 ≤ p n
  hasSum : HasSum p 1
  recur : ∀ n : ℕ, p (n + 1) = (a + b / ((n : ℝ) + 1)) * p n

/-! ### Las cuatro familias, como fórmulas explícitas -/

/-- Degenerada en 0. -/
noncomputable def degenerate (n : ℕ) : ℝ := if n = 0 then 1 else 0

/-- Poisson de parámetro `λ`: `e^{-λ} λ^n / n!`. -/
noncomputable def poisson (lam : ℝ) (n : ℕ) : ℝ := exp (-lam) * lam ^ n / n.factorial

/-- Binomial negativa en la parametrización `(r, a)` con `a = β/(1+β) ∈ (0,1)`:
`C(r + n - 1, n) (1 - a)^r a^n`, con el binomial generalizado escrito como
`r (r+1) ⋯ (r+n-1) / n!` (Pochhammer ascendente). -/
noncomputable def negBinomial (r a : ℝ) (n : ℕ) : ℝ :=
  (ascPochhammer ℝ n).eval r / n.factorial * (1 - a) ^ r * a ^ n

/-- Binomial con `m` ensayos y probabilidad `q`: `C(m, n) q^n (1 - q)^(m - n)`.
Para `n > m` vale `0` porque `m.choose n = 0` (la resta truncada `m - n` no importa). -/
noncomputable def binomial (m : ℕ) (q : ℝ) (n : ℕ) : ℝ :=
  (m.choose n : ℝ) * q ^ n * (1 - q) ^ (m - n)

/-! ### Lemas -/

variable {a b : ℝ} {p : ℕ → ℝ}

/-- **Lema 1.** Fórmula cerrada por producto. -/
theorem closed_form (h : IsAB0 a b p) (n : ℕ) :
    p n = p 0 * ∏ k ∈ range n, (a + b / ((k : ℝ) + 1)) := by
  sorry

/-- **Lema 0.** `p 0 > 0`: si fuera `0`, por el lema 1 toda la sucesión sería `0` y no sumaría 1. -/
theorem p_zero_pos (h : IsAB0 a b p) : 0 < p 0 := by
  sorry

/-- **Lema 2.** `a + b < 0` es imposible (daría `p 1 < 0`). -/
theorem not_add_neg (h : IsAB0 a b p) : ¬ a + b < 0 := by
  sorry

/-- **Lema 3.** Si `a + b = 0`, la distribución es la degenerada en 0. -/
theorem degenerate_of_add_eq_zero (h : IsAB0 a b p) (hab : a + b = 0) :
    ∀ n, p n = degenerate n := by
  sorry

/-- **Lema 4.** Si `a = 0` y `a + b > 0`, la distribución es Poisson con `λ = b`. -/
theorem poisson_of_a_eq_zero (h : IsAB0 a b p) (ha : a = 0) (hab : 0 < a + b) :
    ∀ n, p n = poisson b n := by
  sorry

/-- **Lema 5a.** Si `a ≥ 1` y `a + b > 0`, no hay distribución: la serie no es sumable.
Ojo: con `a = 1` el criterio del cociente no decide. -/
theorem not_one_le_a (h : IsAB0 a b p) (ha : 1 ≤ a) (hab : 0 < a + b) : False := by
  sorry

/-- **Lema 5b.** Si `0 < a < 1` y `a + b > 0`, la distribución es binomial negativa con
`r = (a + b) / a` (es decir `r = 1 + b / a`). -/
theorem negBinomial_of_a_pos (h : IsAB0 a b p) (ha₀ : 0 < a) (ha₁ : a < 1) (hab : 0 < a + b) :
    ∀ n, p n = negBinomial ((a + b) / a) a n := by
  sorry

/-- **Lema 6.** Si `a < 0` y `a + b > 0`, existe `m ≥ 1` con `b = -a (m + 1)` y la distribución es
binomial con `m` ensayos y `q = -a / (1 - a)`. -/
theorem binomial_of_a_neg (h : IsAB0 a b p) (ha : a < 0) (hab : 0 < a + b) :
    ∃ m : ℕ, 1 ≤ m ∧ b = -a * ((m : ℝ) + 1) ∧ ∀ n, p n = binomial m (-a / (1 - a)) n := by
  sorry

/-! ### El teorema -/

/-- **Teorema de Sundt y Jewell.** Toda distribución de la clase `(a, b, 0)` es exactamente una
de: degenerada en 0, Poisson, binomial negativa o binomial, con los parámetros indicados. -/
theorem sundt_jewell (h : IsAB0 a b p) :
    (a + b = 0 ∧ ∀ n, p n = degenerate n) ∨
    (a = 0 ∧ 0 < b ∧ ∀ n, p n = poisson b n) ∨
    (0 < a ∧ a < 1 ∧ 0 < a + b ∧ ∀ n, p n = negBinomial ((a + b) / a) a n) ∨
    (a < 0 ∧ ∃ m : ℕ, 1 ≤ m ∧ b = -a * ((m : ℝ) + 1) ∧
      ∀ n, p n = binomial m (-a / (1 - a)) n) := by
  sorry

/-- Los cuatro casos de parámetros son excluyentes de a pares: la degenerada tiene `a + b = 0`,
los otros tres tienen `a + b > 0` y se distinguen por el signo de `a`. -/
theorem cases_exclusive (a b : ℝ) :
    let D := a + b = 0
    let P := a = 0 ∧ 0 < b
    let NB := 0 < a ∧ a < 1 ∧ 0 < a + b
    let B := a < 0 ∧ ∃ m : ℕ, 1 ≤ m ∧ b = -a * ((m : ℝ) + 1)
    ¬ (D ∧ P) ∧ ¬ (D ∧ NB) ∧ ¬ (D ∧ B) ∧ ¬ (P ∧ NB) ∧ ¬ (P ∧ B) ∧ ¬ (NB ∧ B) := by
  sorry

/-! ### Recíproco: cada familia está en la clase (a, b, 0)

Sirven también como prueba de que las hipótesis de `IsAB0` son satisfacibles. -/

theorem isAB0_degenerate (a : ℝ) : IsAB0 a (-a) degenerate := by
  sorry

theorem isAB0_poisson {lam : ℝ} (hlam : 0 < lam) : IsAB0 0 lam (poisson lam) := by
  sorry

theorem isAB0_negBinomial {r a : ℝ} (hr : 0 < r) (ha₀ : 0 < a) (ha₁ : a < 1) :
    IsAB0 a ((r - 1) * a) (negBinomial r a) := by
  sorry

theorem isAB0_binomial {m : ℕ} {q : ℝ} (hq₀ : 0 < q) (hq₁ : q < 1) :
    IsAB0 (-q / (1 - q)) ((m + 1) * q / (1 - q)) (binomial m q) := by
  sorry

/-! ### Pruebas de cordura -/

/-- Con `a + b < 0` no hay distribución: instancia concreta del lema 2. -/
example (p : ℕ → ℝ) : ¬ IsAB0 1 (-2) p := fun h => not_add_neg h (by norm_num)

end SundtJewell
