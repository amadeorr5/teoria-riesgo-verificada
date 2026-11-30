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
  induction n with
  | zero => simp
  | succ n ih => rw [h.recur, ih, prod_range_succ]; ring

/-- **Lema 0.** `p 0 > 0`: si fuera `0`, por el lema 1 toda la sucesión sería `0` y no sumaría 1. -/
theorem p_zero_pos (h : IsAB0 a b p) : 0 < p 0 := by
  rcases (h.nonneg 0).lt_or_eq with hp | hp
  · exact hp
  · exfalso
    -- si `p 0 = 0`, toda la sucesión es cero
    have hz : p = fun _ => 0 := funext fun n => by rw [closed_form h n, ← hp, zero_mul]
    have hs := h.hasSum
    rw [hz] at hs
    exact one_ne_zero (hs.unique hasSum_zero)

/-- **Lema 2.** `a + b < 0` es imposible (daría `p 1 < 0`). -/
theorem not_add_neg (h : IsAB0 a b p) : ¬ a + b < 0 := by
  intro hab
  have h1 : p 1 = (a + b) * p 0 := by simpa using h.recur 0
  have : (a + b) * p 0 < 0 := mul_neg_of_neg_of_pos hab (p_zero_pos h)
  linarith [h.nonneg 1]

/-- **Lema 3.** Si `a + b = 0`, la distribución es la degenerada en 0. -/
theorem degenerate_of_add_eq_zero (h : IsAB0 a b p) (hab : a + b = 0) :
    ∀ n, p n = degenerate n := by
  -- todos los términos desde el 1 son cero
  have hzero : ∀ n, p (n + 1) = 0 := by
    intro n
    induction n with
    | zero => simpa [hab] using h.recur 0
    | succ n ih => rw [h.recur, ih, mul_zero]
  -- entonces la suma es `p 0`, y como la suma es 1, `p 0 = 1`
  have hs : HasSum p (p 0) := hasSum_single 0 fun n hn => by
    obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn
    exact hzero k
  have h0 : p 0 = 1 := hs.unique h.hasSum
  intro n
  cases n with
  | zero => simp [degenerate, h0]
  | succ k => simp [degenerate, hzero k]

/-- **Lema 4.** Si `a = 0` y `a + b > 0`, la distribución es Poisson con `λ = b`. -/
theorem poisson_of_a_eq_zero (h : IsAB0 a b p) (ha : a = 0) (hab : 0 < a + b) :
    ∀ n, p n = poisson b n := by
  subst ha
  -- el producto `∏ b/(k+1)` es `b^n / n!`
  have hprod : ∀ n, ∏ k ∈ range n, ((0 : ℝ) + b / ((k : ℝ) + 1)) = b ^ n / n.factorial := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [prod_range_succ, ih, Nat.factorial_succ]
      push_cast
      field_simp
      ring
  have hp : ∀ n, p n = p 0 * (b ^ n / n.factorial) := fun n => by rw [closed_form h n, hprod]
  -- la serie de la exponencial: `∑ b^n/n! = e^b`
  have hexp : HasSum (fun n : ℕ => b ^ n / n.factorial) (exp b) := by
    rw [Real.exp_eq_exp_ℝ]
    exact NormedSpace.expSeries_div_hasSum_exp b
  have hs : HasSum p (p 0 * exp b) := by
    convert hexp.mul_left (p 0) using 1
    exact funext hp
  have h0 : p 0 = exp (-b) := by
    have h1 : p 0 * exp b = 1 := hs.unique h.hasSum
    rw [exp_neg]
    field_simp
    linarith
  intro n
  rw [hp n, h0, poisson]
  ring

/-- Auxiliar: el coeficiente de la binomial negativa en forma de Pochhammer coincide con el binomial
generalizado `C(r + n - 1, n)` de Mathlib. -/
theorem ascPochhammer_div_factorial_eq_choose (r : ℝ) (n : ℕ) :
    (ascPochhammer ℝ n).eval r / n.factorial = Ring.choose (r + n - 1) n := by
  rw [← Ring.multichoose_eq, div_eq_iff (by positivity), mul_comm, ← nsmul_eq_mul,
    Ring.factorial_nsmul_multichoose_eq_ascPochhammer, Polynomial.ascPochhammer_smeval_eq_eval]

/-- Auxiliar: **serie binomial con exponente real**,
`∑ₙ (r)ₙ/n! xⁿ = (1 - x)^{-r}` para `|x| < 1` (vía `Real.one_div_one_sub_rpow_hasFPowerSeriesOnBall_zero`). -/
theorem hasSum_negBinomial_series (r x : ℝ) (hx : |x| < 1) :
    HasSum (fun n : ℕ => (ascPochhammer ℝ n).eval r / n.factorial * x ^ n) (1 / (1 - x) ^ r) := by
  have hball : x ∈ Metric.eball (0 : ℝ) 1 := by
    rw [Metric.mem_eball, edist_zero_right, eNorm_eq_ofReal_abs, ENNReal.ofReal_lt_one]
    exact hx
  have := (Real.one_div_one_sub_rpow_hasFPowerSeriesOnBall_zero r).hasSum hball
  simp only [FormalMultilinearSeries.ofScalars_apply_eq, smul_eq_mul, zero_add] at this
  simpa only [ascPochhammer_div_factorial_eq_choose] using this

/-- Auxiliar: `∏_{k<n} (r + k)/(k + 1) = (r)ₙ / n!`. -/
theorem prod_add_div_eq_ascPochhammer (r : ℝ) (n : ℕ) :
    ∏ k ∈ range n, ((r + k) / ((k : ℝ) + 1)) = (ascPochhammer ℝ n).eval r / n.factorial := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [prod_range_succ, ih, ascPochhammer_succ_eval, Nat.factorial_succ]
    push_cast
    field_simp

/-- **Lema 5a.** Si `a ≥ 1` y `a + b > 0`, no hay distribución: la serie no es sumable.
Ojo: con `a = 1` el criterio del cociente no decide. -/
theorem not_one_le_a (h : IsAB0 a b p) (ha : 1 ≤ a) (hab : 0 < a + b) : False := by
  -- Cada factor cumple `a + b/(k+1) > k/(k+1)`, porque `a(k+1) + b - k = (a - 1) k + (a + b) > 0`.
  have hfac : ∀ k : ℕ, (k : ℝ) / ((k : ℝ) + 1) < a + b / ((k : ℝ) + 1) := by
    intro k
    have hk : (0 : ℝ) < (k : ℝ) + 1 := by positivity
    rw [div_lt_iff₀ hk, add_mul, div_mul_cancel₀ _ hk.ne']
    nlinarith [(Nat.cast_nonneg k : (0 : ℝ) ≤ k)]
  -- Por telescopio, `∏_{k<n} (a + b/(k+2)) ≥ ∏_{k<n} (k+1)/(k+2) = 1/(n+1)`.
  have hprod : ∀ n : ℕ, 1 / ((n : ℝ) + 1) ≤ ∏ k ∈ range n, (a + b / (((k + 1 : ℕ) : ℝ) + 1)) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [prod_range_succ]
      have h1 := hfac (n + 1)
      have hpos : (0 : ℝ) < 1 / ((n : ℝ) + 1) := by positivity
      calc 1 / (((n + 1 : ℕ) : ℝ) + 1)
          = 1 / ((n : ℝ) + 1) * (((n + 1 : ℕ) : ℝ) / (((n + 1 : ℕ) : ℝ) + 1)) := by
            push_cast; field_simp
        _ ≤ (∏ k ∈ range n, (a + b / (((k + 1 : ℕ) : ℝ) + 1))) *
              (a + b / (((n + 1 : ℕ) : ℝ) + 1)) := by
            apply mul_le_mul ih h1.le (by positivity) (hpos.le.trans ih)
  -- Entonces `p (n+1) ≥ C/(n+1)` con `C = p 0 (a + b) > 0`, y la armónica no es sumable.
  set C := p 0 * (a + b) with hC
  have hCpos : 0 < C := mul_pos (p_zero_pos h) hab
  have hlow : ∀ n : ℕ, C * (1 / ((n : ℝ) + 1)) ≤ p (n + 1) := by
    intro n
    rw [closed_form h (n + 1), prod_range_succ']
    have h0 : a + b / (((0 : ℕ) : ℝ) + 1) = a + b := by simp
    rw [h0]
    have key := mul_le_mul_of_nonneg_left (hprod n) hCpos.le
    rw [hC] at key ⊢
    nlinarith [key]
  have hsum : Summable (fun n : ℕ => p (n + 1)) := (summable_nat_add_iff 1).mpr h.hasSum.summable
  have hharm : Summable (fun n : ℕ => C * (1 / ((n : ℝ) + 1))) :=
    Summable.of_nonneg_of_le (fun n => by positivity) hlow hsum
  have hharm' : Summable (fun n : ℕ => 1 / ((n : ℝ) + 1)) := by
    simpa [← mul_assoc, inv_mul_cancel₀ hCpos.ne'] using hharm.mul_left C⁻¹
  apply Real.not_summable_one_div_natCast
  rw [← summable_nat_add_iff 1]
  simpa using hharm'

/-- **Lema 5b.** Si `0 < a < 1` y `a + b > 0`, la distribución es binomial negativa con
`r = (a + b) / a` (es decir `r = 1 + b / a`). -/
theorem negBinomial_of_a_pos (h : IsAB0 a b p) (ha₀ : 0 < a) (ha₁ : a < 1) (hab : 0 < a + b) :
    ∀ n, p n = negBinomial ((a + b) / a) a n := by
  set r := (a + b) / a with hr
  have hrpos : 0 < r := div_pos hab ha₀
  -- Cada factor es `a (r + k)/(k + 1)`, porque `b = a (r - 1)`.
  have hb : b = a * (r - 1) := by rw [hr]; field_simp; ring
  have hfac : ∀ k : ℕ, a + b / ((k : ℝ) + 1) = a * ((r + k) / ((k : ℝ) + 1)) := by
    intro k; rw [hb]; field_simp; ring
  have hp : ∀ n, p n = p 0 * ((ascPochhammer ℝ n).eval r / n.factorial * a ^ n) := by
    intro n
    rw [closed_form h n]
    simp_rw [hfac]
    rw [prod_mul_distrib, prod_const, card_range, prod_add_div_eq_ascPochhammer]
    ring
  -- La suma es `p 0 (1 - a)^{-r}` por la serie binomial; como vale 1, `p 0 = (1 - a)^r`.
  have h1a : 0 < 1 - a := by linarith
  have hser := hasSum_negBinomial_series r a (by rw [abs_lt]; constructor <;> linarith)
  have hs : HasSum p (p 0 * (1 / (1 - a) ^ r)) := by
    convert hser.mul_left (p 0) using 1
    exact funext hp
  have hp0 : p 0 = (1 - a) ^ r := by
    have h1 : p 0 * (1 / (1 - a) ^ r) = 1 := hs.unique h.hasSum
    have hpow : 0 < (1 - a) ^ r := Real.rpow_pos_of_pos h1a r
    field_simp at h1
    linarith
  intro n
  rw [hp n, hp0, negBinomial]
  ring

/-- Auxiliar: `∏_{j<n} (m - j)/(j + 1) = C(m, n)`, también cuando `n > m` (ambos lados valen 0). -/
theorem prod_sub_div_eq_choose (m n : ℕ) :
    ∏ j ∈ range n, (((m : ℝ) - j) / ((j : ℝ) + 1)) = (m.choose n : ℝ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [prod_range_succ, ih]
    rcases le_or_gt n m with hnm | hnm
    · have hc : ((m.choose (n + 1) : ℕ) : ℝ) * ((n : ℝ) + 1) = (m.choose n : ℝ) * ((m : ℝ) - n) := by
        have := congrArg (fun x : ℕ => (x : ℝ)) (Nat.choose_succ_right_eq m n)
        push_cast [Nat.cast_sub hnm] at this
        linarith
      rw [← mul_div_assoc, div_eq_iff (by positivity)]
      linarith
    · rw [Nat.choose_eq_zero_of_lt hnm, Nat.choose_eq_zero_of_lt (by omega)]
      simp

/-- **Lema 6.** Si `a < 0` y `a + b > 0`, existe `m ≥ 1` con `b = -a (m + 1)` y la distribución es
binomial con `m` ensayos y `q = -a / (1 - a)`. -/
theorem binomial_of_a_neg (h : IsAB0 a b p) (ha : a < 0) (hab : 0 < a + b) :
    ∃ m : ℕ, 1 ≤ m ∧ b = -a * ((m : ℝ) + 1) ∧ ∀ n, p n = binomial m (-a / (1 - a)) n := by
  classical
  have hb : 0 < b := by linarith
  -- Paso 1: algún factor `a + b/(k+1)` es `≤ 0` (porque tienden a `a < 0`).
  have hex : ∃ k : ℕ, a + b / ((k : ℝ) + 1) ≤ 0 := by
    obtain ⟨k, hk⟩ := exists_nat_gt (b / (-a))
    refine ⟨k, ?_⟩
    have hk' : b < k * (-a) := by rwa [div_lt_iff₀ (by linarith)] at hk
    have : b / ((k : ℝ) + 1) ≤ -a := by
      rw [div_le_iff₀ (by positivity)]; nlinarith
    linarith
  -- Paso 2: tomamos el primero, `K`. Los anteriores son positivos.
  set K := Nat.find hex with hKdef
  have hK : a + b / ((K : ℝ) + 1) ≤ 0 := Nat.find_spec hex
  have hpos : ∀ j < K, 0 < a + b / ((j : ℝ) + 1) := fun j hj => not_le.mp (Nat.find_min hex hj)
  -- Paso 3: el factor `K` no puede ser negativo, porque daría `p (K+1) < 0`.
  have hKzero : a + b / ((K : ℝ) + 1) = 0 := by
    by_contra hne
    have hneg : a + b / ((K : ℝ) + 1) < 0 := lt_of_le_of_ne hK hne
    have hprod : 0 < ∏ j ∈ range K, (a + b / ((j : ℝ) + 1)) :=
      prod_pos fun j hj => hpos j (mem_range.mp hj)
    have := closed_form h (K + 1)
    rw [prod_range_succ] at this
    have : p (K + 1) < 0 := by
      rw [this, ← mul_assoc]
      exact mul_neg_of_pos_of_neg (mul_pos (p_zero_pos h) hprod) hneg
    linarith [h.nonneg (K + 1)]
  -- Paso 4: `K ≥ 1` (el factor 0 es `a + b > 0`) y `b = -a (K + 1)`.
  have hK1 : 1 ≤ K := by
    rcases Nat.eq_zero_or_pos K with h0 | h0
    · rw [h0] at hKzero; simp at hKzero; linarith
    · exact h0
  have hbK : b = -a * ((K : ℝ) + 1) := by
    have hK1' : (0 : ℝ) < (K : ℝ) + 1 := by positivity
    field_simp at hKzero
    linarith
  refine ⟨K, hK1, hbK, ?_⟩
  -- Paso 5: con ese `b`, cada factor es `(-a) (K - j)/(j + 1)`, así que `p n = p 0 (-a)^n C(K, n)`.
  have hfac : ∀ j : ℕ, a + b / ((j : ℝ) + 1) = (-a) * (((K : ℝ) - j) / ((j : ℝ) + 1)) := by
    intro j
    rw [hbK]
    field_simp
    ring
  have hp : ∀ n, p n = p 0 * ((-a) ^ n * (K.choose n : ℝ)) := by
    intro n
    rw [closed_form h n]
    simp_rw [hfac]
    rw [prod_mul_distrib, prod_const, card_range, prod_sub_div_eq_choose]
  -- Paso 6: la suma es finita y vale `p 0 (1 - a)^K` (binomio de Newton), así que `p 0 = (1 - a)^{-K}`.
  have hs : HasSum p (p 0 * (1 - a) ^ K) := by
    have hfin : ∀ n ∉ range (K + 1), p n = 0 := by
      intro n hn
      rw [mem_range, not_lt] at hn
      rw [hp n, Nat.choose_eq_zero_of_lt (by omega)]
      simp
    convert hasSum_sum_of_ne_finset_zero hfin using 1
    · rw [show (1 - a) = (-a) + 1 by ring, add_pow, mul_sum]
      refine sum_congr rfl fun n _ => ?_
      rw [hp n]
      ring
    · infer_instance
  have h1a : (0 : ℝ) < 1 - a := by linarith
  have hp0 : p 0 * (1 - a) ^ K = 1 := hs.unique h.hasSum
  -- Paso 7: comparar con la fórmula de la binomial.
  intro n
  rw [hp n, binomial]
  rcases le_or_gt n K with hnK | hnK
  · have hq : 1 - (-a / (1 - a)) = 1 / (1 - a) := by field_simp; ring
    have hsplit : (1 - a) ^ K = (1 - a) ^ n * (1 - a) ^ (K - n) := by
      rw [← pow_add, Nat.add_sub_cancel' hnK]
    have hp0' : p 0 = 1 / ((1 - a) ^ n * (1 - a) ^ (K - n)) := by
      rw [← hsplit, eq_div_iff (by positivity)]; exact hp0
    rw [hq, hp0', div_pow, one_div_pow]
    field_simp
  · rw [Nat.choose_eq_zero_of_lt hnK]
    simp

/-! ### El teorema -/

/-- **Teorema de Sundt y Jewell.** Toda distribución de la clase `(a, b, 0)` es exactamente una
de: degenerada en 0, Poisson, binomial negativa o binomial, con los parámetros indicados. -/
theorem sundt_jewell (h : IsAB0 a b p) :
    (a + b = 0 ∧ ∀ n, p n = degenerate n) ∨
    (a = 0 ∧ 0 < b ∧ ∀ n, p n = poisson b n) ∨
    (0 < a ∧ a < 1 ∧ 0 < a + b ∧ ∀ n, p n = negBinomial ((a + b) / a) a n) ∨
    (a < 0 ∧ ∃ m : ℕ, 1 ≤ m ∧ b = -a * ((m : ℝ) + 1) ∧
      ∀ n, p n = binomial m (-a / (1 - a)) n) := by
  have hab0 : 0 ≤ a + b := not_lt.mp (not_add_neg h)
  rcases hab0.eq_or_lt with hab | hab
  · exact Or.inl ⟨hab.symm, degenerate_of_add_eq_zero h hab.symm⟩
  · rcases lt_trichotomy a 0 with ha | ha | ha
    · exact Or.inr (Or.inr (Or.inr ⟨ha, binomial_of_a_neg h ha hab⟩))
    · exact Or.inr (Or.inl ⟨ha, by linarith, poisson_of_a_eq_zero h ha hab⟩)
    · rcases lt_or_ge a 1 with ha1 | ha1
      · exact Or.inr (Or.inr (Or.inl ⟨ha, ha1, hab, negBinomial_of_a_pos h ha ha1 hab⟩))
      · exact (not_one_le_a h ha1 hab).elim

/-- Los cuatro casos de parámetros son excluyentes de a pares: la degenerada tiene `a + b = 0`,
los otros tres tienen `a + b > 0` y se distinguen por el signo de `a`. -/
theorem cases_exclusive (a b : ℝ) :
    ¬ (a + b = 0 ∧ (a = 0 ∧ 0 < b)) ∧
    ¬ (a + b = 0 ∧ (0 < a ∧ a < 1 ∧ 0 < a + b)) ∧
    ¬ (a + b = 0 ∧ (a < 0 ∧ ∃ m : ℕ, 1 ≤ m ∧ b = -a * ((m : ℝ) + 1))) ∧
    ¬ ((a = 0 ∧ 0 < b) ∧ (0 < a ∧ a < 1 ∧ 0 < a + b)) ∧
    ¬ ((a = 0 ∧ 0 < b) ∧ (a < 0 ∧ ∃ m : ℕ, 1 ≤ m ∧ b = -a * ((m : ℝ) + 1))) ∧
    ¬ ((0 < a ∧ a < 1 ∧ 0 < a + b) ∧ (a < 0 ∧ ∃ m : ℕ, 1 ≤ m ∧ b = -a * ((m : ℝ) + 1))) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · rintro ⟨h1, h2, h3⟩; linarith
  · rintro ⟨h1, -, -, h2⟩; linarith
  · rintro ⟨h1, h2, m, hm, rfl⟩
    have : (1 : ℝ) ≤ m := by exact_mod_cast hm
    nlinarith
  · rintro ⟨⟨h1, -⟩, h2, -⟩; linarith
  · rintro ⟨⟨h1, -⟩, h2, -⟩; linarith
  · rintro ⟨⟨h1, -⟩, h2, -⟩; linarith

/-! ### Recíproco: cada familia está en la clase (a, b, 0)

Sirven también como prueba de que las hipótesis de `IsAB0` son satisfacibles. -/

theorem isAB0_degenerate (a : ℝ) : IsAB0 a (-a) degenerate where
  nonneg n := by unfold degenerate; split_ifs <;> norm_num
  hasSum := hasSum_ite_eq 0 1
  recur n := by cases n <;> simp [degenerate]

theorem isAB0_poisson {lam : ℝ} (hlam : 0 < lam) : IsAB0 0 lam (poisson lam) where
  nonneg n := by unfold poisson; positivity
  hasSum := by
    have hexp : HasSum (fun n : ℕ => lam ^ n / n.factorial) (exp lam) := by
      rw [Real.exp_eq_exp_ℝ]; exact NormedSpace.expSeries_div_hasSum_exp lam
    convert hexp.mul_left (exp (-lam)) using 1
    · funext n; unfold poisson; ring
    · rw [← exp_add]; simp
  recur n := by
    unfold poisson
    rw [Nat.factorial_succ]
    push_cast
    field_simp
    ring

theorem isAB0_negBinomial {r a : ℝ} (hr : 0 < r) (ha₀ : 0 < a) (ha₁ : a < 1) :
    IsAB0 a ((r - 1) * a) (negBinomial r a) where
  nonneg n := by
    have h1 := ascPochhammer_pos n r hr
    have h1a : 0 < 1 - a := by linarith
    have h2 := Real.rpow_pos_of_pos h1a r
    unfold negBinomial
    positivity
  hasSum := by
    have h1a : 0 < 1 - a := by linarith
    have hser := hasSum_negBinomial_series r a (by rw [abs_lt]; constructor <;> linarith)
    convert hser.mul_left ((1 - a) ^ r) using 1
    · funext n; unfold negBinomial; ring
    · have := Real.rpow_pos_of_pos h1a r
      field_simp
  recur n := by
    unfold negBinomial
    rw [ascPochhammer_succ_eval, Nat.factorial_succ]
    push_cast
    field_simp
    ring

theorem isAB0_binomial {m : ℕ} {q : ℝ} (hq₀ : 0 < q) (hq₁ : q < 1) :
    IsAB0 (-q / (1 - q)) ((m + 1) * q / (1 - q)) (binomial m q) where
  nonneg n := by
    have : 0 < 1 - q := by linarith
    unfold binomial; positivity
  hasSum := by
    have hfin : ∀ n ∉ range (m + 1), binomial m q n = 0 := by
      intro n hn
      rw [mem_range, not_lt] at hn
      simp [binomial, Nat.choose_eq_zero_of_lt (show m < n by omega)]
    convert hasSum_sum_of_ne_finset_zero hfin using 1
    · have := add_pow q (1 - q) m
      rw [show q + (1 - q) = 1 by ring, one_pow] at this
      rw [this]
      refine sum_congr rfl fun n _ => ?_
      unfold binomial; ring
    · infer_instance
  recur n := by
    have h1q : (1 : ℝ) - q ≠ 0 := by linarith
    have hn1 : ((n : ℝ) + 1) ≠ 0 := by positivity
    -- el factor de la recursión es `q/(1-q) · (m - n)/(n + 1)`
    have hfac : -q / (1 - q) + (m + 1) * q / (1 - q) / ((n : ℝ) + 1)
        = q / (1 - q) * (((m : ℝ) - n) / ((n : ℝ) + 1)) := by
      field_simp; ring
    rw [hfac]
    unfold binomial
    rcases lt_trichotomy n m with hnm | hnm | hnm
    · -- `n < m`: `C(m, n+1) (n+1) = C(m, n) (m - n)` y `(1-q)^(m-n) = (1-q)^(m-n-1) (1-q)`
      have hc : ((m.choose (n + 1) : ℕ) : ℝ) * ((n : ℝ) + 1) = (m.choose n : ℝ) * ((m : ℝ) - n) := by
        have := congrArg (fun x : ℕ => (x : ℝ)) (Nat.choose_succ_right_eq m n)
        push_cast [Nat.cast_sub hnm.le] at this
        linarith
      have hexp : m - n = (m - (n + 1)) + 1 := by omega
      rw [hexp, pow_succ]
      have hc' : ((m.choose (n + 1) : ℕ) : ℝ) = (m.choose n : ℝ) * ((m : ℝ) - n) / ((n : ℝ) + 1) := by
        rw [eq_div_iff hn1]; exact hc
      rw [hc']
      field_simp
      ring
    · subst hnm; simp
    · simp [Nat.choose_eq_zero_of_lt hnm, Nat.choose_eq_zero_of_lt (Nat.lt_succ_of_lt hnm)]

/-! ### Pruebas de cordura -/

/-- Con `a + b < 0` no hay distribución: instancia concreta del lema 2. -/
example (p : ℕ → ℝ) : ¬ IsAB0 1 (-2) p := fun h => not_add_neg h (by norm_num)

end SundtJewell
