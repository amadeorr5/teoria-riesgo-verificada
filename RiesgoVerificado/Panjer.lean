/-
Copyright (c) 2026 Amadeo Rodríguez Ribas. All rights reserved.
Released under Apache 2.0 license.
-/
import Mathlib
import RiesgoVerificado.SundtJewell

/-!
# La recursión de Panjer, vía series de potencias formales

Sea `N` un número de siniestros de la clase `(a, b, 0)` con probabilidades `p_n`, y sean
`f_k` las probabilidades del monto de cada siniestro en `ℕ`. Con `P_N(z) = ∑ p_n zⁿ`,
`F(z) = ∑ f_k zᵏ`, la generadora del agregado es `G = P_N ∘ F`, y sus coeficientes `g_s`
cumplen la **recursión de Panjer** (1981):

  `g_s = (1 - a f₀)⁻¹ ∑_{j=1}^{s} (a + b j / s) f_j g_{s-j}`,  `s ≥ 1`.

Trabajamos sobre un cuerpo `K` de característica cero (`ℝ`, `ℚ`, …) con las series de
potencias formales de Mathlib (`PowerSeries`, la derivada formal `d⁄dX` y la composición
`PowerSeries.subst`). La demostración sigue los cuatro pasos del plan:

1. `recAB_iff_ode`: la recursión `(a, b, 0)` equivale a `(1 - a z) P_N' = (a + b) P_N`.
2. `aggregate p F := P_N ∘ F` (composición formal, requiere `f₀ = 0`), con
   `coeff_aggregate`: `g_s = ∑_{n=0}^{s} p_n (f^{*n})_s`.
3. `ode_subst` / `ode_aggregate`: `(1 - a F) G' = (a + b) F' G` (regla de la cadena,
   `PowerSeries.derivative_subst`).
4. `recursion_of_ode'`: de esa ecuación diferencial se despeja la recursión, **para cualquier
   `f₀`** con `a f₀ ≠ 1`.

**Caso general `f₀ ≠ 0`.** La composición formal `P_N ∘ F` no está definida si `F` tiene
término constante. Se recentra: `Q(y) = P_N(f₀ + y)` cumple
`(1 - a f₀ - a y) Q' = (a + b) Q` y `G = Q ∘ (F - f₀)`, donde `F - f₀` ya no tiene término
constante. `panjer_recursion_general` y `panjer_eq_general` prueban la recursión para
cualquier `Q` que cumpla esa ecuación; `ode_shift_iff` dice que eso equivale a que los
coeficientes de `Q` sean de la clase `(a / (1 - a f₀), b / (1 - a f₀), 0)`.
**Falta** (fuera de este archivo): probar analíticamente que los coeficientes de
`P_N(f₀ + y)`, `q_k = ∑_n p_n C(n,k) f₀^{n-k}`, cumplen esa hipótesis y que
`Q ∘ (F - f₀)` coincide con `∑_n p_n F^n` coeficiente a coeficiente (series en `ℝ`).

## Resultados principales

* `Panjer.recAB_iff_ode` (paso 1).
* `Panjer.coeff_aggregate`, `Panjer.ode_aggregate` (pasos 2 y 3, `f₀ = 0`).
* `Panjer.recursion_of_ode'` (paso 4, cualquier `f₀`).
* `Panjer.panjer_recursion_f0_zero`, `Panjer.panjer_recursion_general`.
* `Panjer.panjer`: el algoritmo, como función computable; `Panjer.panjer_eq_aggregate` y
  `Panjer.panjer_eq_general`: calcula exactamente los coeficientes de `G`.
* `Panjer.panjer_eq_aggregate_of_isAB0`: la versión en `ℝ` con la clase
  `SundtJewell.IsAB0` de la Etapa 1.

## Referencias

* H. H. Panjer, *Recursive evaluation of a family of compound distributions*,
  ASTIN Bulletin 12 (1981), 22–26.
* S. A. Klugman, H. H. Panjer, G. E. Willmot, *Loss Models*, cap. 9 (distribuciones compuestas).
-/

open Finset PowerSeries

namespace Panjer

variable {K : Type*} [Field K]

/-- Recurrence of the `(a,b,0)` class. -/
def RecAB (a b : K) (p : ℕ → K) : Prop :=
  ∀ n : ℕ, p (n + 1) = (a + b / ((n : K) + 1)) * p n

theorem coeff_ode_lhs (a : K) (P : K⟦X⟧) (n : ℕ) :
    coeff n ((1 - C a * X) * d⁄dX P) =
      ((n : K) + 1) * coeff (n + 1) P - a * n * coeff n P := by
  rcases n with _ | n
  · rw [sub_mul, map_sub, one_mul, mul_assoc, coeff_C_mul, coeff_zero_X_mul, coeff_derivative]
    simp
  · rw [sub_mul, map_sub, one_mul, mul_assoc, coeff_C_mul, coeff_succ_X_mul, coeff_derivative,
      coeff_derivative]
    push_cast
    ring


theorem recAB_iff_ode [CharZero K] (a b : K) (p : ℕ → K) :
    RecAB a b p ↔
      (1 - C a * X) * d⁄dX (PowerSeries.mk p) = C (a + b) * PowerSeries.mk p := by
  constructor
  · intro h
    ext n
    rw [coeff_ode_lhs, coeff_C_mul, coeff_mk, coeff_mk, h n]
    have : (n : K) + 1 ≠ 0 := Nat.cast_add_one_ne_zero n
    field_simp
    ring
  · intro h n
    have e := congrArg (coeff n) h
    rw [coeff_ode_lhs, coeff_C_mul, coeff_mk, coeff_mk] at e
    have : (n : K) + 1 ≠ 0 := Nat.cast_add_one_ne_zero n
    field_simp
    linear_combination e

theorem ode_subst {c a b : K} {Q H : K⟦X⟧}
    (hQ : (C c - C a * X) * d⁄dX Q = C (a + b) * Q) (hH : constantCoeff H = 0) :
    (C c - C a * H) * d⁄dX (Q.subst H) = C (a + b) * d⁄dX H * Q.subst H := by
  have hs : HasSubst H := HasSubst.of_constantCoeff_zero' hH
  have := congrArg (substAlgHom hs (R := K)) hQ
  simp only [map_mul, map_sub, coe_substAlgHom] at this
  have hC : ∀ r : K, subst H (C r) = C r := fun r => by
    rw [← coe_substAlgHom hs]; exact (substAlgHom hs).commutes r
  rw [hC, hC, hC, subst_X hs] at this
  rw [derivative_subst hs]
  linear_combination (d⁄dX H) * this


theorem coeff_mul_derivative (F G : K⟦X⟧) (s : ℕ) :
    coeff s (F * d⁄dX G) = coeff 0 F * ((s : K) + 1) * coeff (s + 1) G +
      ∑ k ∈ range (s + 1), ((s : K) - k) * coeff (k + 1) F * coeff (s - k) G := by
  rw [coeff_mul, Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => coeff i F * coeff j (d⁄dX G)),
    sum_range_succ', sum_range_succ]
  simp only [coeff_derivative, Nat.sub_zero, sub_self, zero_mul,
    add_zero]
  rw [add_comm]
  congr 1
  · ring
  · refine sum_congr rfl fun k hk => ?_
    have hk : k < s := mem_range.mp hk
    have e : s - (k + 1) + 1 = s - k := by omega
    rw [e, Nat.cast_sub (show k + 1 ≤ s by omega)]
    push_cast
    ring

theorem coeff_derivative_mul (F G : K⟦X⟧) (s : ℕ) :
    coeff s (d⁄dX F * G) =
      ∑ k ∈ range (s + 1), ((k : K) + 1) * coeff (k + 1) F * coeff (s - k) G := by
  rw [coeff_mul, Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => coeff i (d⁄dX F) * coeff j G)]
  refine sum_congr rfl fun k _ => ?_
  rw [coeff_derivative]
  ring

/-- **Paso 4 (igualar coeficientes).** Si `(1 - a F) G' = (a + b) F' G`, entonces
`(s+1) (1 - a f₀) g_{s+1} = ∑_{k=0}^{s} (a (s+1) + b (k+1)) f_{k+1} g_{s-k}`. Vale para cualquier
`f₀`. -/
theorem recursion_of_ode {a b : K} {F G : K⟦X⟧}
    (h : (1 - C a * F) * d⁄dX G = C (a + b) * d⁄dX F * G) (s : ℕ) :
    ((s : K) + 1) * (1 - a * coeff 0 F) * coeff (s + 1) G =
      ∑ k ∈ range (s + 1), (a * ((s : K) + 1) + b * ((k : K) + 1)) * coeff (k + 1) F *
        coeff (s - k) G := by
  have e := congrArg (coeff s) h
  rw [sub_mul, one_mul, map_sub, mul_assoc, coeff_C_mul, coeff_mul_derivative,
    mul_assoc (C (a + b)), coeff_C_mul, coeff_derivative_mul, coeff_derivative] at e
  have e2 : ∑ k ∈ range (s + 1), (a * ((s : K) + 1) + b * ((k : K) + 1)) * coeff (k + 1) F *
        coeff (s - k) G =
      a * ∑ k ∈ range (s + 1), ((s : K) - k) * coeff (k + 1) F * coeff (s - k) G +
      (a + b) * ∑ k ∈ range (s + 1), ((k : K) + 1) * coeff (k + 1) F * coeff (s - k) G := by
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_congr rfl fun k _ => ?_
    ring
  rw [e2]
  linear_combination e

/-- La forma de Panjer con el denominador despejado. -/
theorem recursion_of_ode' {a b : K} {F G : K⟦X⟧}
    (h : (1 - C a * F) * d⁄dX G = C (a + b) * d⁄dX F * G) (ha : a * coeff 0 F ≠ 1)
    [CharZero K] (s : ℕ) :
    coeff (s + 1) G = (1 - a * coeff 0 F)⁻¹ *
      ∑ k ∈ range (s + 1), (a + b * ((k : K) + 1) / ((s : K) + 1)) * coeff (k + 1) F *
        coeff (s - k) G := by
  have h1 : (1 - a * coeff 0 F) ≠ 0 := sub_ne_zero.mpr (Ne.symm ha)
  have h2 : (s : K) + 1 ≠ 0 := Nat.cast_add_one_ne_zero s
  have e := recursion_of_ode h s
  have e3 : ∑ k ∈ range (s + 1), (a + b * ((k : K) + 1) / ((s : K) + 1)) * coeff (k + 1) F *
        coeff (s - k) G = ((s : K) + 1)⁻¹ *
      ∑ k ∈ range (s + 1), (a * ((s : K) + 1) + b * ((k : K) + 1)) * coeff (k + 1) F *
        coeff (s - k) G := by
    rw [mul_sum]
    refine sum_congr rfl fun k _ => ?_
    field_simp
  rw [e3, ← e]
  field_simp


/-! ### Pasos 2 y 3 con `f₀ = 0`: `G = P_N ∘ F` como composición formal -/

/-- Generadora del agregado, `G = P_N ∘ F`, como composición formal (`PowerSeries.subst`).
Tiene sentido cuando `F` no tiene término constante (`f₀ = 0`). -/
noncomputable def aggregate (p : ℕ → K) (F : K⟦X⟧) : K⟦X⟧ := (PowerSeries.mk p).subst F

theorem coeff_pow_eq_zero_of_lt {F : K⟦X⟧} (hF : constantCoeff F = 0) {s n : ℕ} (h : s < n) :
    coeff s (F ^ n) = 0 :=
  X_pow_dvd_iff.mp (pow_dvd_pow_of_dvd (X_dvd_iff.mpr hF) n) s h

/-- `g_s = ∑_{n=0}^{s} p_n (f^{*n})_s`: la fórmula de la suma aleatoria, con `coeff s (F ^ n)`
la `n`-ésima convolución de `f` evaluada en `s`. -/
theorem coeff_aggregate {p : ℕ → K} {F : K⟦X⟧} (hF : constantCoeff F = 0) (s : ℕ) :
    coeff s (aggregate p F) = ∑ n ∈ range (s + 1), p n * coeff s (F ^ n) := by
  rw [aggregate, coeff_subst' (HasSubst.of_constantCoeff_zero' hF),
    finsum_eq_sum_of_support_subset (s := range (s + 1))]
  · simp only [coeff_mk, smul_eq_mul]
  · intro n hn
    rw [Function.mem_support] at hn
    rw [coe_range, Set.mem_Iio]
    by_contra hns
    apply hn
    rw [coeff_pow_eq_zero_of_lt hF (by omega : s < n), smul_zero]

theorem coeff_zero_aggregate {p : ℕ → K} {F : K⟦X⟧} (hF : constantCoeff F = 0) :
    coeff 0 (aggregate p F) = p 0 := by
  rw [coeff_aggregate hF]
  simp

/-- **Paso 3** con `f₀ = 0`: `(1 - a F) G' = (a + b) F' G`. -/
theorem ode_aggregate [CharZero K] {a b : K} {p : ℕ → K} {F : K⟦X⟧} (h : RecAB a b p)
    (hF : constantCoeff F = 0) :
    (1 - C a * F) * d⁄dX (aggregate p F) = C (a + b) * d⁄dX F * aggregate p F := by
  have hP := (recAB_iff_ode a b p).mp h
  have := ode_subst (c := 1) (a := a) (b := b) (Q := PowerSeries.mk p) (by rwa [map_one]) hF
  rwa [map_one] at this

/-- **Recursión de Panjer, caso `f₀ = 0`.** `g₀ = p₀` y, para `s ≥ 1`,
`g_s = ∑_{j=1}^{s} (a + b j / s) f_j g_{s-j}` (escrito con `s + 1` y `j = k + 1`). -/
theorem panjer_recursion_f0_zero [CharZero K] {a b : K} {p : ℕ → K} {F : K⟦X⟧}
    (h : RecAB a b p) (hF : constantCoeff F = 0) (s : ℕ) :
    coeff (s + 1) (aggregate p F) =
      ∑ k ∈ range (s + 1), (a + b * ((k : K) + 1) / ((s : K) + 1)) * coeff (k + 1) F *
        coeff (s - k) (aggregate p F) := by
  have hF0 : coeff 0 F = 0 := by rwa [coeff_zero_eq_constantCoeff_apply]
  have := recursion_of_ode' (ode_aggregate h hF) (by rw [hF0, mul_zero]; exact zero_ne_one) s
  rwa [hF0, mul_zero, sub_zero, inv_one, one_mul] at this

/-! ### Caso general `f₀`: recentrar `P_N` en `f₀` -/

theorem coeff_ode_lhs' (c a : K) (P : K⟦X⟧) (n : ℕ) :
    coeff n ((C c - C a * X) * d⁄dX P) =
      c * ((n : K) + 1) * coeff (n + 1) P - a * n * coeff n P := by
  rcases n with _ | n
  · rw [sub_mul, map_sub, mul_assoc, coeff_C_mul, coeff_C_mul, coeff_zero_X_mul, coeff_derivative]
    simp
  · rw [sub_mul, map_sub, mul_assoc, coeff_C_mul, coeff_C_mul, coeff_succ_X_mul, coeff_derivative,
      coeff_derivative]
    push_cast
    ring

/-- Si `Q(y) = P_N(f₀ + y)`, la ecuación `(1 - a f₀ - a y) Q' = (a + b) Q` dice que los
coeficientes de `Q` son de la clase `(a', b', 0)` con `a' = a / (1 - a f₀)`,
`b' = b / (1 - a f₀)` (sin normalizar). -/
theorem ode_shift_iff [CharZero K] {c a b : K} (hc : c ≠ 0) (q : ℕ → K) :
    (C c - C a * X) * d⁄dX (PowerSeries.mk q) = C (a + b) * PowerSeries.mk q ↔
      RecAB (a / c) (b / c) q := by
  constructor
  · intro h n
    have e := congrArg (coeff n) h
    rw [coeff_ode_lhs', coeff_C_mul, coeff_mk, coeff_mk] at e
    have : (n : K) + 1 ≠ 0 := Nat.cast_add_one_ne_zero n
    field_simp
    linear_combination e
  · intro h
    ext n
    rw [coeff_ode_lhs', coeff_C_mul, coeff_mk, coeff_mk, h n]
    have : (n : K) + 1 ≠ 0 := Nat.cast_add_one_ne_zero n
    field_simp
    ring

/-- **Paso 3, caso general.** Si `Q` cumple `(1 - a f₀ - a y) Q'(y) = (a + b) Q(y)` (es decir,
`Q(y) = P_N(f₀ + y)`), entonces `G = Q ∘ (F - f₀)` cumple `(1 - a F) G' = (a + b) F' G`. -/
theorem ode_aggregate_general {a b : K} {Q F : K⟦X⟧}
    (hQ : (C (1 - a * coeff 0 F) - C a * X) * d⁄dX Q = C (a + b) * Q) :
    (1 - C a * F) * d⁄dX (Q.subst (F - C (coeff 0 F))) =
      C (a + b) * d⁄dX F * Q.subst (F - C (coeff 0 F)) := by
  have hH : constantCoeff (F - C (coeff 0 F)) = 0 := by
    rw [map_sub, constantCoeff_C, ← coeff_zero_eq_constantCoeff_apply, sub_self]
  have hd : d⁄dX (F - C (coeff 0 F)) = d⁄dX F := by rw [map_sub, derivative_C, sub_zero]
  have hl : C (1 - a * coeff 0 F) - C a * (F - C (coeff 0 F)) = 1 - C a * F := by
    rw [map_sub, map_one, map_mul]
    ring
  have := ode_subst hQ hH
  rwa [hd, hl] at this

theorem coeff_zero_subst_shift {Q F : K⟦X⟧} :
    coeff 0 (Q.subst (F - C (coeff 0 F))) = coeff 0 Q := by
  have hH : constantCoeff (F - C (coeff 0 F)) = 0 := by
    rw [map_sub, constantCoeff_C, ← coeff_zero_eq_constantCoeff_apply, sub_self]
  have e := constantCoeff_subst_of_constantCoeff_zero hH Q
  rw [Algebra.algebraMap_self, RingHom.id_apply] at e
  rw [coeff_zero_eq_constantCoeff_apply (Q.subst _), coeff_zero_eq_constantCoeff_apply Q]
  exact e

/-- **Recursión de Panjer, caso general** (`a f₀ ≠ 1`): `g₀ = Q(0) = P_N(f₀)` y
`g_s = (1 - a f₀)⁻¹ ∑_{j=1}^{s} (a + b j / s) f_j g_{s-j}`. -/
theorem panjer_recursion_general [CharZero K] {a b : K} {Q F : K⟦X⟧}
    (hQ : (C (1 - a * coeff 0 F) - C a * X) * d⁄dX Q = C (a + b) * Q)
    (ha : a * coeff 0 F ≠ 1) (s : ℕ) :
    coeff (s + 1) (Q.subst (F - C (coeff 0 F))) = (1 - a * coeff 0 F)⁻¹ *
      ∑ k ∈ range (s + 1), (a + b * ((k : K) + 1) / ((s : K) + 1)) * coeff (k + 1) F *
        coeff (s - k) (Q.subst (F - C (coeff 0 F))) :=
  recursion_of_ode' (ode_aggregate_general hQ) ha s

/-- Con `f₀ = 0` el caso general se reduce al anterior: `Q = P_N`. -/
theorem subst_shift_eq_aggregate {p : ℕ → K} {F : K⟦X⟧} (hF : constantCoeff F = 0) :
    (PowerSeries.mk p).subst (F - C (coeff 0 F)) = aggregate p F := by
  rw [coeff_zero_eq_constantCoeff_apply, hF, map_zero, sub_zero, aggregate]

/-! ### `panjer`: el algoritmo, computable -/

/-- `panjerAux a b g₀ f n i` es el valor `g_i` calculado con la recursión, para `i ≤ n`. -/
def panjerAux (a b g0 : K) (f : ℕ → K) : ℕ → ℕ → K
  | 0 => fun _ => g0
  | n + 1 => fun i => if i ≤ n then panjerAux a b g0 f n i else
      (1 - a * f 0)⁻¹ * ∑ k ∈ range (n + 1),
        (a + b * ((k : K) + 1) / ((n : K) + 1)) * f (k + 1) * panjerAux a b g0 f n (n - k)

/-- **Algoritmo de Panjer**: `g₀` dado y
`g_s = (1 - a f₀)⁻¹ ∑_{j=1}^{s} (a + b j / s) f_j g_{s-j}`. -/
def panjer (a b g0 : K) (f : ℕ → K) (s : ℕ) : K := panjerAux a b g0 f s s

/-- Cualquier sucesión que cumpla la recursión de Panjer es la que calcula `panjer`. -/
theorem panjer_eq_of_rec {a b g0 : K} {f g : ℕ → K} (h0 : g 0 = g0)
    (hs : ∀ s : ℕ, g (s + 1) = (1 - a * f 0)⁻¹ * ∑ k ∈ range (s + 1),
      (a + b * ((k : K) + 1) / ((s : K) + 1)) * f (k + 1) * g (s - k)) (s : ℕ) :
    panjer a b g0 f s = g s := by
  have key : ∀ n i, i ≤ n → panjerAux a b g0 f n i = g i := by
    intro n
    induction n with
    | zero =>
      intro i hi
      rw [Nat.le_zero.mp hi, h0]
      rfl
    | succ n ih =>
      intro i hi
      simp only [panjerAux]
      split_ifs with h
      · exact ih i h
      · obtain rfl : i = n + 1 := by omega
        rw [hs]
        congr 1
        refine sum_congr rfl fun k _ => ?_
        rw [ih _ (Nat.sub_le n k)]
  exact key s s le_rfl

/-- **Teorema principal (`f₀ = 0`).** El algoritmo `panjer` con `g₀ = p₀` calcula los
coeficientes de `G = P_N ∘ F`, es decir `g_s = ∑_n p_n (f^{*n})_s`. -/
theorem panjer_eq_aggregate [CharZero K] {a b : K} {p : ℕ → K} {F : K⟦X⟧}
    (h : RecAB a b p) (hF : constantCoeff F = 0) (s : ℕ) :
    panjer a b (p 0) (fun k => coeff k F) s = coeff s (aggregate p F) := by
  have hF0 : coeff 0 F = 0 := by rwa [coeff_zero_eq_constantCoeff_apply]
  refine panjer_eq_of_rec (g := fun s => coeff s (aggregate p F)) (coeff_zero_aggregate hF) (fun s => ?_) s
  rw [panjer_recursion_f0_zero h hF s, hF0, mul_zero, sub_zero, inv_one, one_mul]

/-- **Teorema principal, caso general** (`a f₀ ≠ 1`): `panjer` con `g₀ = Q(0) = P_N(f₀)`
calcula los coeficientes de `Q ∘ (F - f₀)`. -/
theorem panjer_eq_general [CharZero K] {a b : K} {Q F : K⟦X⟧}
    (hQ : (C (1 - a * coeff 0 F) - C a * X) * d⁄dX Q = C (a + b) * Q)
    (ha : a * coeff 0 F ≠ 1) (s : ℕ) :
    panjer a b (coeff 0 Q) (fun k => coeff k F) s =
      coeff s (Q.subst (F - C (coeff 0 F))) :=
  panjer_eq_of_rec (g := fun s => coeff s (Q.subst (F - C (coeff 0 F))))
    (coeff_zero_subst_shift (Q := Q) (F := F)) (panjer_recursion_general hQ ha) s


/-! ### Versión en `ℝ` con la clase `(a, b, 0)` de la Etapa 1 -/

theorem recAB_of_isAB0 {a b : ℝ} {p : ℕ → ℝ} (h : SundtJewell.IsAB0 a b p) : RecAB a b p :=
  h.recur

/-- **Recursión de Panjer (`ℝ`, `f₀ = 0`).** Si `N` es de la clase `(a, b, 0)` y `F` no tiene
término constante, el algoritmo `panjer` con `g₀ = p₀` da los coeficientes de `P_N ∘ F`. -/
theorem panjer_eq_aggregate_of_isAB0 {a b : ℝ} {p : ℕ → ℝ} {F : ℝ⟦X⟧}
    (h : SundtJewell.IsAB0 a b p) (hF : constantCoeff F = 0) (s : ℕ) :
    panjer a b (p 0) (fun k => coeff k F) s = coeff s (aggregate p F) :=
  panjer_eq_aggregate (recAB_of_isAB0 h) hF s

/-! ### Pruebas de cordura -/

/-- Las hipótesis se pueden cumplir: `p_n = 1 / n!` (Poisson de parámetro 1 sin el factor
`e⁻¹`) es de la clase `(0, 1, 0)`. -/
theorem recAB_poisson_one : RecAB (0 : ℚ) 1 (fun n => 1 / (n.factorial : ℚ)) := by
  intro n
  dsimp only
  rw [Nat.factorial_succ]
  push_cast
  have : (n.factorial : ℚ) ≠ 0 := by exact_mod_cast n.factorial_ne_zero
  field_simp
  ring

/-- La hipótesis del caso general también se puede cumplir, para cualquier `F`: con `a = 0`,
`Q = ∑ yᵏ / k!`. -/
example (F : ℚ⟦X⟧) :
    (C (1 - 0 * coeff 0 F) - C 0 * X) * d⁄dX (PowerSeries.mk fun n => 1 / (n.factorial : ℚ)) =
      C (0 + 1) * PowerSeries.mk (fun n => 1 / (n.factorial : ℚ)) := by
  have h1 : (1 : ℚ) - 0 * coeff 0 F ≠ 0 := by simp
  rw [ode_shift_iff h1]
  simpa using recAB_poisson_one

/-- Binomial con `m = 2`, `q = 1/2`: `p = (1/4, 1/2, 1/4)`, `a = -1`, `b = 3`; siniestros
`f₁ = f₂ = 1/2`. A mano, `g = (1/4, 1/4, 5/16, 1/8, 1/16, 0, …)`. -/
def fEjemplo : ℕ → ℚ := fun k => if k = 1 ∨ k = 2 then 1 / 2 else 0

example : panjer (-1 : ℚ) 3 (1 / 4) fEjemplo 1 = 1 / 4 := by
  norm_num [panjer, panjerAux, sum_range_succ, fEjemplo]

example : panjer (-1 : ℚ) 3 (1 / 4) fEjemplo 2 = 5 / 16 := by
  norm_num [panjer, panjerAux, sum_range_succ, fEjemplo]

example : panjer (-1 : ℚ) 3 (1 / 4) fEjemplo 3 = 1 / 8 := by
  norm_num [panjer, panjerAux, sum_range_succ, fEjemplo]

example : panjer (-1 : ℚ) 3 (1 / 4) fEjemplo 4 = 1 / 16 := by
  norm_num [panjer, panjerAux, sum_range_succ, fEjemplo]

example : panjer (-1 : ℚ) 3 (1 / 4) fEjemplo 5 = 0 := by
  norm_num [panjer, panjerAux, sum_range_succ, fEjemplo]

/-- Poisson(1) con siniestros degenerados en 1: el agregado es la misma Poisson,
`g_3 = g_0 / 3!`. -/
example : panjer (0 : ℚ) 1 1 (fun k => if k = 1 then 1 else 0) 3 = 1 / 6 := by
  norm_num [panjer, panjerAux, sum_range_succ]

/-- Un caso con `f₀ ≠ 0`: `a = 1/2`, `b = 1/2`, `f₀ = f₁ = 1/2`, `g₀ = 1`:
`g₁ = (1 - 1/4)⁻¹ (1/2 + 1/2) (1/2) = 2/3`. -/
example : panjer (1 / 2 : ℚ) (1 / 2) 1 (fun k => if k ≤ 1 then 1 / 2 else 0) 1 = 2 / 3 := by
  norm_num [panjer, panjerAux, sum_range_succ]

end Panjer
