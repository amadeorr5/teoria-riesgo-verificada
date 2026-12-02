/-
Copyright (c) 2026 Amadeo Rodríguez Ribas. All rights reserved.
Released under Apache 2.0 license.
Authors: Amadeo Rodríguez Ribas
-/
import Mathlib.Analysis.Analytic.Binomial
import Mathlib.MeasureTheory.Integral.Bochner.SumMeasure
import Mathlib.Probability.Distributions.Geometric
import RiesgoVerificado.SundtJewell

/-! # Negative binomial distributions

We define the negative binomial distributions over the natural numbers. For a real shape
parameter `r ≥ 0` and a success probability `0 < p ≤ 1`, `negativeBinomialMeasure r p` is the
measure which to `{n}` associates

  `Ring.choose (r + n - 1) n * p ^ r * (1 - p) ^ n`,

where `Ring.choose` is the generalized binomial coefficient and `p ^ r` is `Real.rpow`.

When `r` is a natural number, imagine a certain experiment which has success probability `p`.
If you repeat this experiment infinitely many times and independently, the number of failures
before the `r`-th success follows a negative binomial distribution with parameters `r` and `p`.
This is the same convention as `geometricMeasure` (number of failures, not number of trials),
and `negativeBinomialMeasure 1 p = geometricMeasure p`.

## Main definitions

* `negativeBinomialPMFReal r p n`: the probability mass function, as a real number.
* `negativeBinomialMeasure r p`: the negative binomial measure on `ℕ`, parametrized by the
  shape `r : ℝ≥0` and the success probability `p : unitInterval`.

## Main results

* `hasSum_negativeBinomialPMFReal`: the pmf sums to `1` (via the binomial series
  `Real.one_div_one_sub_rpow_hasFPowerSeriesOnBall_zero`).
* `hasSum_mul_negativeBinomialPMFReal`: the mean is `r (1 - p) / p`.
* `hasSum_sq_sub_mean_mul_negativeBinomialPMFReal`: the variance is `r (1 - p) / p ^ 2`.
* `integral_id_negativeBinomialMeasure`: the mean, as an integral against the measure.
* `negativeBinomialMeasure_one`: the case `r = 1` is the geometric distribution.
* `isAB0_negativeBinomialPMFReal`: the pmf belongs to the Panjer class `(a, b, 0)`
  with `a = 1 - p` and `b = (r - 1) (1 - p)` (project-specific, uses `RiesgoVerificado.SundtJewell`).

## Implementation note

As in `geometricMeasure`, to avoid carrying a hypothesis `p ≠ 0` we define
`negativeBinomialMeasure r 0 := Measure.dirac 0`, so that `IsProbabilityMeasure` is inferred.
The shape `r = 0` needs no special case: the formula already gives the Dirac mass at `0`.

## Tags

negative binomial distribution, Pascal distribution
-/

open scoped ENNReal NNReal Nat

open MeasureTheory Real Set Finset

namespace ProbabilityTheory

/-! ### The probability mass function -/

/-- The probability mass function of the negative binomial distribution with shape `r` and
success probability `p`: `Ring.choose (r + n - 1) n * p ^ r * (1 - p) ^ n`. -/
noncomputable def negativeBinomialPMFReal (r p : ℝ) (n : ℕ) : ℝ :=
  Ring.choose (r + n - 1) n * p ^ r * (1 - p) ^ n

/-- The generalized binomial coefficient `C(r + n - 1, n)` is the rising factorial `(r)ₙ / n!`. -/
lemma ring_choose_add_sub_one_eq (r : ℝ) (n : ℕ) :
    Ring.choose (r + n - 1) n = (ascPochhammer ℝ n).eval r / n ! := by
  rw [← Ring.multichoose_eq, eq_div_iff (by positivity), mul_comm, ← nsmul_eq_mul,
    Ring.factorial_nsmul_multichoose_eq_ascPochhammer, Polynomial.ascPochhammer_smeval_eq_eval]

/-- The pmf written with the rising factorial (Pochhammer symbol). -/
lemma negativeBinomialPMFReal_eq (r p : ℝ) (n : ℕ) :
    negativeBinomialPMFReal r p n = (ascPochhammer ℝ n).eval r / n ! * p ^ r * (1 - p) ^ n := by
  rw [negativeBinomialPMFReal, ring_choose_add_sub_one_eq]

-- `(r)ₙ ≥ 0` para `r ≥ 0`
lemma ascPochhammer_eval_nonneg {r : ℝ} (hr : 0 ≤ r) (n : ℕ) :
    0 ≤ (ascPochhammer ℝ n).eval r := by
  induction n with
  | zero => simp only [ascPochhammer_zero, Polynomial.eval_one, zero_le_one]
  | succ n ih =>
    rw [ascPochhammer_succ_eval]
    positivity

lemma negativeBinomialPMFReal_nonneg {r p : ℝ} (hr : 0 ≤ r) (hp₀ : 0 ≤ p) (hp₁ : p ≤ 1)
    (n : ℕ) : 0 ≤ negativeBinomialPMFReal r p n := by
  have h1 := ascPochhammer_eval_nonneg hr n
  have h2 : 0 ≤ 1 - p := by linarith
  have h3 := Real.rpow_nonneg hp₀ r
  rw [negativeBinomialPMFReal_eq]
  positivity

lemma negativeBinomialPMFReal_pos {r p : ℝ} (hr : 0 < r) (hp₀ : 0 < p) (hp₁ : p < 1)
    (n : ℕ) : 0 < negativeBinomialPMFReal r p n := by
  have h1 := ascPochhammer_pos n r hr
  have h2 : 0 < 1 - p := by linarith
  have h3 := Real.rpow_pos_of_pos hp₀ r
  rw [negativeBinomialPMFReal_eq]
  positivity

/-- **Binomial series** with real exponent, in the form used here:
`∑ₙ C(r + n - 1, n) xⁿ = 1 / (1 - x) ^ r` for `|x| < 1`. -/
lemma hasSum_ring_choose_mul_pow (r : ℝ) {x : ℝ} (hx : |x| < 1) :
    HasSum (fun n : ℕ ↦ Ring.choose (r + n - 1) n * x ^ n) (1 / (1 - x) ^ r) := by
  have hball : x ∈ Metric.eball (0 : ℝ) 1 := by
    rw [Metric.mem_eball, edist_zero_right, eNorm_eq_ofReal_abs, ENNReal.ofReal_lt_one]
    exact hx
  have := (Real.one_div_one_sub_rpow_hasFPowerSeriesOnBall_zero r).hasSum hball
  simpa only [FormalMultilinearSeries.ofScalars_apply_eq, smul_eq_mul, zero_add, mul_comm]
    using this

/-- The negative binomial pmf sums to `1`. This holds for every real `r`; nonnegativity
needs `0 ≤ r`. -/
lemma hasSum_negativeBinomialPMFReal (r : ℝ) {p : ℝ} (hp₀ : 0 < p) (hp₁ : p ≤ 1) :
    HasSum (negativeBinomialPMFReal r p) 1 := by
  have hx : |1 - p| < 1 := by rw [abs_lt]; constructor <;> linarith
  have hser := (hasSum_ring_choose_mul_pow r hx).mul_left (p ^ r)
  have hpr : 0 < p ^ r := Real.rpow_pos_of_pos hp₀ r
  convert hser using 1
  · funext n
    simp only [negativeBinomialPMFReal]
    ring
  · rw [sub_sub_cancel]
    field_simp

/-! ### Mean and variance -/

/-- Key identity for the moments: `(n + 1) P_{r,p}(n + 1) = r (1 - p) / p * P_{r+1,p}(n)`. -/
lemma succ_mul_negativeBinomialPMFReal_succ (r : ℝ) {p : ℝ} (hp : p ≠ 0) (n : ℕ) :
    ((n + 1 : ℕ) : ℝ) * negativeBinomialPMFReal r p (n + 1) =
      r * (1 - p) / p * negativeBinomialPMFReal (r + 1) p n := by
  simp only [negativeBinomialPMFReal_eq, ascPochhammer_succ_left, Polynomial.eval_mul,
    Polynomial.eval_X, Polynomial.eval_comp, Polynomial.eval_add, Polynomial.eval_one,
    Nat.factorial_succ, Real.rpow_add_one hp, pow_succ]
  push_cast
  field_simp

/-- The **mean** of the negative binomial distribution is `r (1 - p) / p`. -/
lemma hasSum_mul_negativeBinomialPMFReal (r : ℝ) {p : ℝ} (hp₀ : 0 < p) (hp₁ : p ≤ 1) :
    HasSum (fun n : ℕ ↦ (n : ℝ) * negativeBinomialPMFReal r p n) (r * (1 - p) / p) := by
  rw [← hasSum_nat_add_iff' 1]
  simp only [range_one, sum_singleton, Nat.cast_zero, zero_mul, sub_zero]
  have h := (hasSum_negativeBinomialPMFReal (r + 1) hp₀ hp₁).mul_left (r * (1 - p) / p)
  rw [mul_one] at h
  convert h using 1
  funext n
  exact succ_mul_negativeBinomialPMFReal_succ r hp₀.ne' n

/-- The second factorial moment: `E[N (N - 1)] = r (r + 1) (1 - p)² / p²`. -/
lemma hasSum_mul_sub_one_mul_negativeBinomialPMFReal (r : ℝ) {p : ℝ} (hp₀ : 0 < p)
    (hp₁ : p ≤ 1) :
    HasSum (fun n : ℕ ↦ (n : ℝ) * ((n : ℝ) - 1) * negativeBinomialPMFReal r p n)
      (r * (r + 1) * (1 - p) ^ 2 / p ^ 2) := by
  rw [← hasSum_nat_add_iff' 2]
  simp only [sum_range_succ, range_zero, sum_empty, Nat.cast_zero, Nat.cast_one, zero_mul,
    sub_self, mul_zero, zero_add, sub_zero]
  have h := (hasSum_negativeBinomialPMFReal (r + 1 + 1) hp₀ hp₁).mul_left
    (r * (1 - p) / p * ((r + 1) * (1 - p) / p))
  rw [mul_one] at h
  convert h using 1
  · funext n
    have h1 := succ_mul_negativeBinomialPMFReal_succ r hp₀.ne' (n + 1)
    have h2 := succ_mul_negativeBinomialPMFReal_succ (r + 1) hp₀.ne' n
    push_cast at h1 h2 ⊢
    calc ((n : ℝ) + 2) * ((n : ℝ) + 2 - 1) * negativeBinomialPMFReal r p (n + 2)
        = ((n : ℝ) + 1) * (((n : ℝ) + 1 + 1) * negativeBinomialPMFReal r p (n + 1 + 1)) := by
          ring_nf
      _ = r * (1 - p) / p * (((n : ℝ) + 1) * negativeBinomialPMFReal (r + 1) p (n + 1)) := by
          rw [h1]; ring
      _ = _ := by rw [h2]; ring
  · field_simp

/-- The second moment: `E[N²] = r (r + 1) (1 - p)² / p² + r (1 - p) / p`. -/
lemma hasSum_sq_mul_negativeBinomialPMFReal (r : ℝ) {p : ℝ} (hp₀ : 0 < p) (hp₁ : p ≤ 1) :
    HasSum (fun n : ℕ ↦ (n : ℝ) ^ 2 * negativeBinomialPMFReal r p n)
      (r * (r + 1) * (1 - p) ^ 2 / p ^ 2 + r * (1 - p) / p) := by
  convert (hasSum_mul_sub_one_mul_negativeBinomialPMFReal r hp₀ hp₁).add
    (hasSum_mul_negativeBinomialPMFReal r hp₀ hp₁) using 1
  funext n
  ring

/-- The **variance** of the negative binomial distribution is `r (1 - p) / p ^ 2`. -/
lemma hasSum_sq_sub_mean_mul_negativeBinomialPMFReal (r : ℝ) {p : ℝ} (hp₀ : 0 < p)
    (hp₁ : p ≤ 1) :
    HasSum (fun n : ℕ ↦ ((n : ℝ) - r * (1 - p) / p) ^ 2 * negativeBinomialPMFReal r p n)
      (r * (1 - p) / p ^ 2) := by
  set μ := r * (1 - p) / p with hμ
  have h2 := hasSum_sq_mul_negativeBinomialPMFReal r hp₀ hp₁
  have h1 := (hasSum_mul_negativeBinomialPMFReal r hp₀ hp₁).mul_left (2 * μ)
  have h0 := (hasSum_negativeBinomialPMFReal r hp₀ hp₁).mul_left (μ ^ 2)
  convert (h2.sub h1).add h0 using 1
  · funext n
    ring
  · rw [hμ]
    field_simp
    ring

/-! ### The measure -/

/-- The negative binomial measure with shape `r` and success probability `p`, as a measure
over `ℕ`. -/
noncomputable def negativeBinomialMeasure (r : ℝ≥0) (p : unitInterval) : Measure ℕ :=
  if p ≠ 0 then
    Measure.sum (fun n ↦ ENNReal.ofReal (negativeBinomialPMFReal r p n) • .dirac n)
  else
    .dirac 0

variable {r : ℝ≥0} {p : unitInterval}

lemma negativeBinomialMeasure_eq (hp : p ≠ 0) :
    negativeBinomialMeasure r p =
      Measure.sum (fun n ↦ ENNReal.ofReal (negativeBinomialPMFReal r p n) • .dirac n) :=
  ite_eq_left hp

lemma negativeBinomialPMFReal_nonneg' (r : ℝ≥0) (p : unitInterval) (n : ℕ) :
    0 ≤ negativeBinomialPMFReal r p n :=
  negativeBinomialPMFReal_nonneg r.2 p.2.1 p.2.2 n

lemma negativeBinomialMeasure_singleton (hp : p ≠ 0) (n : ℕ) :
    negativeBinomialMeasure r p {n} = ENNReal.ofReal (negativeBinomialPMFReal r p n) := by
  rw [negativeBinomialMeasure_eq hp, Measure.sum_smul_dirac_singleton]

lemma negativeBinomialMeasure_real_singleton (hp : p ≠ 0) (n : ℕ) :
    (negativeBinomialMeasure r p).real {n} = negativeBinomialPMFReal r p n := by
  rw [measureReal_def, negativeBinomialMeasure_singleton hp,
    ENNReal.toReal_ofReal (negativeBinomialPMFReal_nonneg' r p n)]

lemma unitInterval_pos_of_ne_zero (hp : p ≠ 0) : (0 : ℝ) < p :=
  lt_of_le_of_ne p.2.1 (fun h ↦ hp (Subtype.ext h.symm))

lemma hasSum_one_negativeBinomialMeasure (hp : p ≠ 0) :
    HasSum (negativeBinomialPMFReal r p) 1 :=
  hasSum_negativeBinomialPMFReal r (unitInterval_pos_of_ne_zero hp) p.2.2

instance isProbabilityMeasure_negativeBinomialMeasure :
    IsProbabilityMeasure (negativeBinomialMeasure r p) := by
  rw [negativeBinomialMeasure]
  split_ifs with h
  · exact (hasSum_one_negativeBinomialMeasure h).isProbabilityMeasure_sum_dirac
      (negativeBinomialPMFReal_nonneg' r p)
  · infer_instance

/-- The integral of a function taking values in a finite-dimensional space against
`negativeBinomialMeasure r p` is its sum weighted by the pmf. -/
lemma integral_negativeBinomialMeasure {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [FiniteDimensional ℝ E] (hp : p ≠ 0) (f : ℕ → E) :
    ∫ n, f n ∂negativeBinomialMeasure r p = ∑' n : ℕ, negativeBinomialPMFReal r p n • f n := by
  rw [negativeBinomialMeasure_eq hp, integral_sum_dirac (by simp)]
  congr with n
  rw [ENNReal.toReal_ofReal (negativeBinomialPMFReal_nonneg' r p n)]

/-- The mean of `negativeBinomialMeasure r p`, as an integral, is `r (1 - p) / p`. -/
lemma integral_id_negativeBinomialMeasure (hp : p ≠ 0) :
    ∫ n, (n : ℝ) ∂negativeBinomialMeasure r p = r * (1 - p) / p := by
  rw [integral_negativeBinomialMeasure hp]
  simp only [smul_eq_mul, mul_comm (negativeBinomialPMFReal _ _ _)]
  exact (hasSum_mul_negativeBinomialPMFReal r (unitInterval_pos_of_ne_zero hp) p.2.2).tsum_eq

/-! ### The geometric distribution is the case `r = 1` -/

lemma negativeBinomialPMFReal_one (p : ℝ) (n : ℕ) :
    negativeBinomialPMFReal 1 p n = (1 - p) ^ n * p := by
  simp only [negativeBinomialPMFReal, add_sub_cancel_left, Ring.choose_natCast, Nat.choose_self,
    Nat.cast_one, one_mul, Real.rpow_one]
  ring

/-- The negative binomial distribution with shape `1` is the geometric distribution. -/
theorem negativeBinomialMeasure_one (p : unitInterval) :
    negativeBinomialMeasure 1 p = geometricMeasure p := by
  rw [negativeBinomialMeasure, geometricMeasure]
  split_ifs with h
  · congr with n
    rw [NNReal.coe_one, negativeBinomialPMFReal_one]
  · rfl

end ProbabilityTheory

/-! ### Connection with the `(a, b, 0)` class (Etapa 1 del proyecto) -/

namespace ProbabilityTheory

/-- The negative binomial pmf is the one in `SundtJewell.negBinomial`, with `a = 1 - p`. -/
lemma negativeBinomialPMFReal_eq_negBinomial (r p : ℝ) (n : ℕ) :
    negativeBinomialPMFReal r p n = SundtJewell.negBinomial r (1 - p) n := by
  rw [negativeBinomialPMFReal_eq, SundtJewell.negBinomial, sub_sub_cancel]

/-- The negative binomial pmf belongs to the **Panjer class `(a, b, 0)`**:
`P(n + 1) = (a + b / (n + 1)) P(n)` with `a = 1 - p` and `b = (r - 1)(1 - p)`. -/
theorem isAB0_negativeBinomialPMFReal {r p : ℝ} (hr : 0 ≤ r) (hp₀ : 0 < p) (hp₁ : p ≤ 1) :
    SundtJewell.IsAB0 (1 - p) ((r - 1) * (1 - p)) (negativeBinomialPMFReal r p) where
  nonneg := negativeBinomialPMFReal_nonneg hr hp₀.le hp₁
  hasSum := hasSum_negativeBinomialPMFReal r hp₀ hp₁
  recur n := by
    simp only [negativeBinomialPMFReal_eq, ascPochhammer_succ_eval, Nat.factorial_succ, pow_succ]
    push_cast
    field_simp
    ring

/-! ### Sanity checks -/

-- las hipótesis se pueden cumplir: `r = 2`, `p = 1/2`
example : HasSum (negativeBinomialPMFReal 2 (1 / 2)) 1 :=
  hasSum_negativeBinomialPMFReal 2 (by norm_num) (by norm_num)

example : SundtJewell.IsAB0 (1 / 2) (1 / 2) (negativeBinomialPMFReal 2 (1 / 2)) := by
  convert isAB0_negativeBinomialPMFReal (r := 2) (p := 1 / 2) (by norm_num) (by norm_num)
    (by norm_num) using 1 <;> norm_num

-- valor chico: con `r = 2`, `p = 1/2`, `P(N = 1) = C(2, 1) (1/2)² (1/2) = 1/4`
example : negativeBinomialPMFReal 2 (1 / 2) 1 = 1 / 4 := by
  rw [negativeBinomialPMFReal]
  norm_num [Ring.choose_one_right]

-- la media con `r = 2`, `p = 1/2` es `2`
example : HasSum (fun n : ℕ ↦ (n : ℝ) * negativeBinomialPMFReal 2 (1 / 2) n) 2 := by
  convert hasSum_mul_negativeBinomialPMFReal 2 (p := 1 / 2) (by norm_num) (by norm_num) using 1
  norm_num

end ProbabilityTheory
