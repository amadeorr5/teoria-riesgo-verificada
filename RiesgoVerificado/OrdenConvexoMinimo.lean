/-
Copyright (c) 2026 Amadeo Rodríguez Ribas. All rights reserved.
Released under Apache 2.0 license.
-/
import Mathlib.Analysis.Convex.Function
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.BigOperators.Intervals

/-!
# Suma mínima en orden convexo con marginales enteras (Proyecto 02)

Tres variables `X₁, X₂, X₃` con valores en `{0, …, nᵢ - 1}` y leyes (pmf) `f₁, f₂, f₃` fijas.
Un **acoplamiento** es una pmf conjunta `π` con esas marginales. La suma `S = X₁ + X₂ + X₃`
depende del acoplamiento. Un acoplamiento `π` da la **suma mínima en orden convexo** si
`E_π φ(S) ≤ E_π' φ(S)` para todo otro acoplamiento `π'` y **toda** función convexa `φ : ℝ → ℝ`.

## Resultados

* `OrdenConvexo.cota_dual`: dualidad débil de Kantorovich. Si `u₁(a) + u₂(b) + u₃(c) ≤ G(a+b+c)`
  en toda la grilla, entonces `∑ f₁ u₁ + ∑ f₂ u₂ + ∑ f₃ u₃ ≤ E_π G(S)` para todo acoplamiento.
* `OrdenConvexo.no_existe_minimo_de_certificado`: un certificado racional finito (pesos, potenciales
  y dos acoplamientos explícitos) prueba que **no existe** la suma mínima.
* `OrdenConvexo.no_existe_minimo_de_enteros`: la misma afirmación con el certificado escrito en
  enteros, para que cada cuenta la verifique el núcleo con `decide +kernel`.
* Los ejemplos concretos (marginales unimodales sin suma mínima) están en
  `RiesgoVerificado/OrdenConvexoMinimoEjemplos.lean`.

Los números del ejemplo salen de `proyectos/02-orden-convexo-minimo/experimentos/certificado.py`;
acá se verifican de nuevo en el núcleo de Lean, en aritmética racional exacta.
-/

open Finset

namespace OrdenConvexo

variable {𝕜 : Type*} [Field 𝕜] [LinearOrder 𝕜] [IsStrictOrderedRing 𝕜]
variable {n₁ n₂ n₃ : ℕ}

/-- `π` es un acoplamiento (pmf conjunta) con marginales `f₁, f₂, f₃`. -/
def EsAcople (f₁ : Fin n₁ → 𝕜) (f₂ : Fin n₂ → 𝕜) (f₃ : Fin n₃ → 𝕜)
    (π : Fin n₁ → Fin n₂ → Fin n₃ → 𝕜) : Prop :=
  (∀ a b c, 0 ≤ π a b c) ∧
  (∀ a, ∑ b, ∑ c, π a b c = f₁ a) ∧
  (∀ b, ∑ a, ∑ c, π a b c = f₂ b) ∧
  (∀ c, ∑ a, ∑ b, π a b c = f₃ c)

/-- Valor de la suma en el punto `(a, b, c)` de la grilla. -/
def suma (a : Fin n₁) (b : Fin n₂) (c : Fin n₃) : ℕ := (a : ℕ) + (b : ℕ) + (c : ℕ)

/-- `E_π[φ(X₁ + X₂ + X₃)]`. -/
def esp (π : Fin n₁ → Fin n₂ → Fin n₃ → 𝕜) (φ : ℝ → 𝕜) : 𝕜 :=
  ∑ a, ∑ b, ∑ c, π a b c * φ ((suma a b c : ℕ) : ℝ)

/-- `π` da la suma mínima en orden convexo entre todos los acoplamientos de `f₁, f₂, f₃`. -/
def EsMinimoConvexo (f₁ : Fin n₁ → ℝ) (f₂ : Fin n₂ → ℝ) (f₃ : Fin n₃ → ℝ)
    (π : Fin n₁ → Fin n₂ → Fin n₃ → ℝ) : Prop :=
  EsAcople f₁ f₂ f₃ π ∧
    ∀ π', EsAcople f₁ f₂ f₃ π' → ∀ φ : ℝ → ℝ, ConvexOn ℝ Set.univ φ → esp π φ ≤ esp π' φ

/-- `f` es unimodal: crece (débilmente) hasta una moda `m` y decrece (débilmente) después. -/
def EsUnimodal {n : ℕ} (f : Fin n → ℝ) : Prop :=
  ∃ m : Fin n, (∀ i j : Fin n, i ≤ j → j ≤ m → f i ≤ f j) ∧
    (∀ i j : Fin n, m ≤ i → i ≤ j → f j ≤ f i)

/-- Unimodalidad a partir de pesos enteros. -/
theorem unimodal_de_enteros {n : ℕ} (F : Fin n → ℤ) (D : ℤ) (hD : 0 < D) (m : Fin n)
    (h : (∀ i j : Fin n, i ≤ j → j ≤ m → F i ≤ F j) ∧
      (∀ i j : Fin n, m ≤ i → i ≤ j → F j ≤ F i)) :
    EsUnimodal (fun v => (F v : ℝ) / D) := by
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  refine ⟨m, fun i j h1 h2 => ?_, fun i j h1 h2 => ?_⟩
  · exact div_le_div_of_nonneg_right (by exact_mod_cast h.1 i j h1 h2) hD'.le
  · exact div_le_div_of_nonneg_right (by exact_mod_cast h.2 i j h1 h2) hD'.le

/-- `f` es estrictamente unimodal: crece estrictamente hasta la moda y decrece estrictamente después. -/
def EsEstrictamenteUnimodal {n : ℕ} (f : Fin n → ℝ) : Prop :=
  ∃ m : Fin n, (∀ i j : Fin n, i < j → j ≤ m → f i < f j) ∧
    (∀ i j : Fin n, m ≤ i → i < j → f j < f i)

theorem estrictamenteUnimodal_de_enteros {n : ℕ} (F : Fin n → ℤ) (D : ℤ) (hD : 0 < D) (m : Fin n)
    (h : (∀ i j : Fin n, i < j → j ≤ m → F i < F j) ∧
      (∀ i j : Fin n, m ≤ i → i < j → F j < F i)) :
    EsEstrictamenteUnimodal (fun v => (F v : ℝ) / D) := by
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  refine ⟨m, fun i j h1 h2 => ?_, fun i j h1 h2 => ?_⟩
  · exact div_lt_div_of_pos_right (by exact_mod_cast h.1 i j h1 h2) hD'
  · exact div_lt_div_of_pos_right (by exact_mod_cast h.2 i j h1 h2) hD'

/-- Dualidad débil de Kantorovich para tres marginales. -/
theorem cota_dual {f₁ : Fin n₁ → ℝ} {f₂ : Fin n₂ → ℝ} {f₃ : Fin n₃ → ℝ}
    {π : Fin n₁ → Fin n₂ → Fin n₃ → ℝ} (h : EsAcople f₁ f₂ f₃ π)
    (u₁ : Fin n₁ → ℝ) (u₂ : Fin n₂ → ℝ) (u₃ : Fin n₃ → ℝ) (G : ℝ → ℝ)
    (hu : ∀ a b c, u₁ a + u₂ b + u₃ c ≤ G ((suma a b c : ℕ) : ℝ)) :
    ∑ a, f₁ a * u₁ a + ∑ b, f₂ b * u₂ b + ∑ c, f₃ c * u₃ c ≤ esp π G := by
  obtain ⟨h0, h1, h2, h3⟩ := h
  -- cada término de la izquierda se reescribe como una suma sobre toda la grilla
  have e1 : ∑ a, f₁ a * u₁ a = ∑ a, ∑ b, ∑ c, π a b c * u₁ a := by
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [← h1 a, Finset.sum_mul]
    exact Finset.sum_congr rfl fun b _ => Finset.sum_mul _ _ _
  have e2 : ∑ b, f₂ b * u₂ b = ∑ a, ∑ b, ∑ c, π a b c * u₂ b := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [← h2 b, Finset.sum_mul]
    exact Finset.sum_congr rfl fun a _ => Finset.sum_mul _ _ _
  have e3 : ∑ c, f₃ c * u₃ c = ∑ a, ∑ b, ∑ c, π a b c * u₃ c := by
    calc ∑ c, f₃ c * u₃ c = ∑ c, ∑ a, ∑ b, π a b c * u₃ c := by
          refine Finset.sum_congr rfl fun c _ => ?_
          rw [← h3 c, Finset.sum_mul]
          exact Finset.sum_congr rfl fun a _ => Finset.sum_mul _ _ _
      _ = ∑ a, ∑ c, ∑ b, π a b c * u₃ c := Finset.sum_comm
      _ = ∑ a, ∑ b, ∑ c, π a b c * u₃ c :=
          Finset.sum_congr rfl fun a _ => Finset.sum_comm
  rw [e1, e2, e3, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib, esp]
  refine Finset.sum_le_sum fun a _ => ?_
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun b _ => ?_
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun c _ => ?_
  rw [← mul_add, ← mul_add]
  exact mul_le_mul_of_nonneg_left (hu a b c) (h0 a b c)

/-- La parte positiva `x ↦ max (x - k) 0` es convexa. -/
theorem convexOn_parte_pos (k : ℝ) : ConvexOn ℝ Set.univ (fun x : ℝ => max (x - k) 0) := by
  have h := ((convexOn_id (𝕜 := ℝ) convex_univ).add_const (-k)).sup
    (convexOn_const (0 : ℝ) (convex_univ (𝕜 := ℝ) (E := ℝ)))
  convert h using 1
  funext x
  simp [sub_eq_add_neg]

/-- **Certificado de no existencia.** Con pesos `w₁, w₂ ≥ 0`, potenciales `u₁, u₂, u₃` que quedan
por debajo de `G(s) = w₁ (s - k₁)₊ + w₂ (s - k₂)₊` en toda la grilla, y dos acoplamientos `π₁, π₂`
con `w₁ E_{π₁}(S - k₁)₊ + w₂ E_{π₂}(S - k₂)₊ < ∑ fᵢ uᵢ`, no existe la suma mínima. -/
theorem no_existe_minimo_de_certificado {f₁ : Fin n₁ → ℝ} {f₂ : Fin n₂ → ℝ} {f₃ : Fin n₃ → ℝ}
    (u₁ : Fin n₁ → ℝ) (u₂ : Fin n₂ → ℝ) (u₃ : Fin n₃ → ℝ) (k₁ k₂ w₁ w₂ : ℝ)
    (hw₁ : 0 ≤ w₁) (hw₂ : 0 ≤ w₂)
    (hu : ∀ a b c, u₁ a + u₂ b + u₃ c ≤
      w₁ * max ((suma a b c : ℝ) - k₁) 0 + w₂ * max ((suma a b c : ℝ) - k₂) 0)
    (π₁ π₂ : Fin n₁ → Fin n₂ → Fin n₃ → ℝ)
    (h₁ : EsAcople f₁ f₂ f₃ π₁) (h₂ : EsAcople f₁ f₂ f₃ π₂)
    (hsep : w₁ * esp π₁ (fun x => max (x - k₁) 0) + w₂ * esp π₂ (fun x => max (x - k₂) 0) <
      ∑ a, f₁ a * u₁ a + ∑ b, f₂ b * u₂ b + ∑ c, f₃ c * u₃ c) :
    ¬ ∃ π, EsMinimoConvexo f₁ f₂ f₃ π := by
  rintro ⟨π, hπ, hmin⟩
  -- el supuesto mínimo no supera a π₁ en k₁ ni a π₂ en k₂
  have c₁ := hmin π₁ h₁ _ (convexOn_parte_pos k₁)
  have c₂ := hmin π₂ h₂ _ (convexOn_parte_pos k₂)
  -- pero por dualidad la combinación con pesos w queda por encima de ∑ fᵢ uᵢ
  have hd := cota_dual hπ u₁ u₂ u₃
    (fun x => w₁ * max (x - k₁) 0 + w₂ * max (x - k₂) 0) hu
  have lin : esp π (fun x => w₁ * max (x - k₁) 0 + w₂ * max (x - k₂) 0) =
      w₁ * esp π (fun x => max (x - k₁) 0) + w₂ * esp π (fun x => max (x - k₂) 0) := by
    simp only [esp, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ =>
      Finset.sum_congr rfl fun c _ => ?_
    ring
  rw [lin] at hd
  nlinarith [mul_le_mul_of_nonneg_left c₁ hw₁, mul_le_mul_of_nonneg_left c₂ hw₂]

/-! ### De las stop-loss a todas las funciones convexas

Para sumas con valores enteros alcanza con comparar `E(S - k)₊` en cada `k ∈ ℕ`: toda `φ` convexa
coincide en los enteros con `φ 0 + s (φ 1 - φ 0) + ∑ⱼ Δ²φ(j) (s - j - 1)₊`, con `Δ²φ(j) ≥ 0`. -/

/-- Segunda diferencia de `φ` en `j`. -/
def dif2 (φ : ℝ → ℝ) (j : ℕ) : ℝ := φ ((j : ℝ) + 2) - 2 * φ ((j : ℝ) + 1) + φ j

/-- Fórmula de Taylor discreta. -/
theorem taylor_discreto (φ : ℝ → ℝ) (s : ℕ) :
    φ s = φ 0 + s * (φ 1 - φ 0) + ∑ j ∈ range s, dif2 φ j * ((s : ℝ) - 1 - j) := by
  induction s with
  | zero => simp
  | succ s ih =>
    have tel : ∑ j ∈ range s, dif2 φ j = (φ ((s : ℝ) + 1) - φ s) - (φ 1 - φ 0) := by
      have h := Finset.sum_range_sub (fun j : ℕ => φ ((j : ℝ) + 1) - φ j) s
      simp only [Nat.cast_add, Nat.cast_one, Nat.cast_zero, zero_add] at h
      rw [← h]
      refine Finset.sum_congr rfl fun j _ => ?_
      simp only [dif2]
      ring_nf
    have hs : ∑ j ∈ range s, dif2 φ j * (((s + 1 : ℕ) : ℝ) - 1 - j) =
        ∑ j ∈ range s, dif2 φ j * ((s : ℝ) - 1 - j) + ∑ j ∈ range s, dif2 φ j := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      push_cast; ring
    rw [Finset.sum_range_succ, hs]
    push_cast
    linarith

/-- La misma fórmula con stop-loss, para `s ≤ N`. -/
theorem taylor_stoploss (φ : ℝ → ℝ) {s N : ℕ} (hs : s ≤ N) :
    φ s = φ 0 + s * (φ 1 - φ 0) +
      ∑ j ∈ range N, dif2 φ j * max ((s : ℝ) - ((j : ℝ) + 1)) 0 := by
  rw [taylor_discreto φ s, ← Finset.sum_range_add_sum_Ico _ hs]
  have h0 : ∑ j ∈ Finset.Ico s N, dif2 φ j * max ((s : ℝ) - ((j : ℝ) + 1)) 0 = 0 := by
    refine Finset.sum_eq_zero fun j hj => ?_
    have : (s : ℝ) ≤ j := by exact_mod_cast (Finset.mem_Ico.mp hj).1
    rw [max_eq_right (by linarith), mul_zero]
  rw [h0, add_zero]
  congr 1
  refine Finset.sum_congr rfl fun j hj => ?_
  have : (j : ℝ) + 1 ≤ s := by exact_mod_cast Finset.mem_range.mp hj
  rw [max_eq_left (by linarith)]
  ring_nf

theorem dif2_nonneg {φ : ℝ → ℝ} (hφ : ConvexOn ℝ Set.univ φ) (j : ℕ) : 0 ≤ dif2 φ j := by
  have h := hφ.2 (Set.mem_univ (j : ℝ)) (Set.mem_univ ((j : ℝ) + 2))
    (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num)
  simp only [smul_eq_mul] at h
  have e : 1 / 2 * (j : ℝ) + 1 / 2 * ((j : ℝ) + 2) = (j : ℝ) + 1 := by ring
  rw [e] at h
  simp only [dif2]
  linarith

/-- Si `π` es acoplamiento, `∑ π (u₁ + u₂ + u₃) = ∑ f₁ u₁ + ∑ f₂ u₂ + ∑ f₃ u₃`. -/
theorem suma_potenciales {f₁ : Fin n₁ → ℝ} {f₂ : Fin n₂ → ℝ} {f₃ : Fin n₃ → ℝ}
    {π : Fin n₁ → Fin n₂ → Fin n₃ → ℝ} (h : EsAcople f₁ f₂ f₃ π)
    (u₁ : Fin n₁ → ℝ) (u₂ : Fin n₂ → ℝ) (u₃ : Fin n₃ → ℝ) :
    ∑ a, ∑ b, ∑ c, π a b c * (u₁ a + u₂ b + u₃ c) =
      ∑ a, f₁ a * u₁ a + ∑ b, f₂ b * u₂ b + ∑ c, f₃ c * u₃ c := by
  obtain ⟨_, h1, h2, h3⟩ := h
  have e1 : ∑ a, f₁ a * u₁ a = ∑ a, ∑ b, ∑ c, π a b c * u₁ a := by
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [← h1 a, Finset.sum_mul]
    exact Finset.sum_congr rfl fun b _ => Finset.sum_mul _ _ _
  have e2 : ∑ b, f₂ b * u₂ b = ∑ a, ∑ b, ∑ c, π a b c * u₂ b := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [← h2 b, Finset.sum_mul]
    exact Finset.sum_congr rfl fun a _ => Finset.sum_mul _ _ _
  have e3 : ∑ c, f₃ c * u₃ c = ∑ a, ∑ b, ∑ c, π a b c * u₃ c := by
    calc ∑ c, f₃ c * u₃ c = ∑ c, ∑ a, ∑ b, π a b c * u₃ c := by
          refine Finset.sum_congr rfl fun c _ => ?_
          rw [← h3 c, Finset.sum_mul]
          exact Finset.sum_congr rfl fun a _ => Finset.sum_mul _ _ _
      _ = ∑ a, ∑ c, ∑ b, π a b c * u₃ c := Finset.sum_comm
      _ = ∑ a, ∑ b, ∑ c, π a b c * u₃ c :=
          Finset.sum_congr rfl fun a _ => Finset.sum_comm
  rw [e1, e2, e3, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun c _ => ?_
  ring

theorem suma_le (a : Fin n₁) (b : Fin n₂) (c : Fin n₃) : suma a b c ≤ n₁ + n₂ + n₃ := by
  have := a.isLt; have := b.isLt; have := c.isLt
  simp only [suma]; omega

/-- Desarrollo de `E_π φ(S)` con la fórmula de Taylor discreta. -/
theorem esp_taylor (π : Fin n₁ → Fin n₂ → Fin n₃ → ℝ) (φ : ℝ → ℝ) :
    esp π φ = φ 0 * (∑ a, ∑ b, ∑ c, π a b c) + (φ 1 - φ 0) * esp π (fun x => x) +
      ∑ j ∈ range (n₁ + n₂ + n₃),
        dif2 φ j * esp π (fun x => max (x - ((j : ℝ) + 1)) 0) := by
  have hφ : ∀ a b c, φ ((suma a b c : ℕ) : ℝ) = φ 0 + (suma a b c : ℝ) * (φ 1 - φ 0) +
      ∑ j ∈ range (n₁ + n₂ + n₃), dif2 φ j * max ((suma a b c : ℝ) - ((j : ℝ) + 1)) 0 :=
    fun a b c => taylor_stoploss φ (suma_le a b c)
  simp only [esp, hφ, Finset.mul_sum, mul_add, Finset.sum_add_distrib]
  congr 1
  · congr 1
    · refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ =>
        Finset.sum_congr rfl fun c _ => ?_
      ring
    · refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ =>
        Finset.sum_congr rfl fun c _ => ?_
      ring
  · set N := n₁ + n₂ + n₃
    calc ∑ a, ∑ b, ∑ c, ∑ j ∈ range N,
            π a b c * (dif2 φ j * max ((suma a b c : ℝ) - ((j : ℝ) + 1)) 0)
        = ∑ a, ∑ b, ∑ j ∈ range N, ∑ c,
            π a b c * (dif2 φ j * max ((suma a b c : ℝ) - ((j : ℝ) + 1)) 0) :=
          Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => Finset.sum_comm
      _ = ∑ a, ∑ j ∈ range N, ∑ b, ∑ c,
            π a b c * (dif2 φ j * max ((suma a b c : ℝ) - ((j : ℝ) + 1)) 0) :=
          Finset.sum_congr rfl fun a _ => Finset.sum_comm
      _ = ∑ j ∈ range N, ∑ a, ∑ b, ∑ c,
            π a b c * (dif2 φ j * max ((suma a b c : ℝ) - ((j : ℝ) + 1)) 0) := Finset.sum_comm
      _ = _ := by
          refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun a _ =>
            Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun c _ => ?_
          ring

/-- **Stop-loss ⇒ orden convexo** para sumas enteras de acoplamientos de las mismas marginales. -/
theorem cx_de_stoploss {f₁ : Fin n₁ → ℝ} {f₂ : Fin n₂ → ℝ} {f₃ : Fin n₃ → ℝ}
    {π π' : Fin n₁ → Fin n₂ → Fin n₃ → ℝ} (h : EsAcople f₁ f₂ f₃ π) (h' : EsAcople f₁ f₂ f₃ π')
    (hsl : ∀ k : ℕ, esp π (fun x => max (x - k) 0) ≤ esp π' (fun x => max (x - k) 0))
    (φ : ℝ → ℝ) (hφ : ConvexOn ℝ Set.univ φ) : esp π φ ≤ esp π' φ := by
  have masa : ∀ {ρ : Fin n₁ → Fin n₂ → Fin n₃ → ℝ}, EsAcople f₁ f₂ f₃ ρ → ∑ a, ∑ b, ∑ c, ρ a b c = ∑ a, f₁ a := by
    intro ρ hρ
    exact Finset.sum_congr rfl fun a _ => hρ.2.1 a
  have media : ∀ {ρ : Fin n₁ → Fin n₂ → Fin n₃ → ℝ}, EsAcople f₁ f₂ f₃ ρ → esp ρ (fun x => x) =
      ∑ a, f₁ a * (a : ℕ) + ∑ b, f₂ b * (b : ℕ) + ∑ c, f₃ c * (c : ℕ) := by
    intro ρ hρ
    rw [← suma_potenciales hρ]
    simp only [esp, suma]
    push_cast
    rfl
  rw [esp_taylor π φ, esp_taylor π' φ, masa h, masa h', media h, media h']
  have hsum : ∑ j ∈ range (n₁ + n₂ + n₃), dif2 φ j * esp π (fun x => max (x - ((j : ℝ) + 1)) 0)
      ≤ ∑ j ∈ range (n₁ + n₂ + n₃), dif2 φ j * esp π' (fun x => max (x - ((j : ℝ) + 1)) 0) := by
    refine Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left ?_ (dif2_nonneg hφ j)
    have := hsl (j + 1)
    push_cast at this
    exact this
  linarith

/-- **Certificado de existencia.** Si para cada `k` hay potenciales que prueban que nadie baja
de `E_{π*}(S - k)₊`, entonces `π*` da la suma mínima en orden convexo. -/
theorem es_minimo_de_certificados {f₁ : Fin n₁ → ℝ} {f₂ : Fin n₂ → ℝ} {f₃ : Fin n₃ → ℝ}
    {π : Fin n₁ → Fin n₂ → Fin n₃ → ℝ} (h : EsAcople f₁ f₂ f₃ π)
    (cert : ∀ k : ℕ, k < n₁ + n₂ + n₃ → ∃ (u₁ : Fin n₁ → ℝ) (u₂ : Fin n₂ → ℝ) (u₃ : Fin n₃ → ℝ),
      (∀ a b c, u₁ a + u₂ b + u₃ c ≤ max ((suma a b c : ℝ) - k) 0) ∧
      esp π (fun x => max (x - k) 0) ≤ ∑ a, f₁ a * u₁ a + ∑ b, f₂ b * u₂ b + ∑ c, f₃ c * u₃ c) :
    EsMinimoConvexo f₁ f₂ f₃ π := by
  refine ⟨h, fun π' h' => cx_de_stoploss h h' fun k => ?_⟩
  by_cases hk : k < n₁ + n₂ + n₃
  · obtain ⟨u₁, u₂, u₃, hu, hv⟩ := cert k hk
    exact hv.trans (cota_dual h' u₁ u₂ u₃ _ hu)
  · -- para k grande la stop-loss de π vale 0 y la de π' es ≥ 0
    have h0 : esp π (fun x => max (x - k) 0) = 0 := by
      refine Finset.sum_eq_zero fun a _ => Finset.sum_eq_zero fun b _ =>
        Finset.sum_eq_zero fun c _ => ?_
      have : (suma a b c : ℝ) ≤ k := by
        have := suma_le a b c; exact_mod_cast this.trans (not_lt.mp hk)
      dsimp only
      rw [max_eq_right (by linarith), mul_zero]
    rw [h0]
    exact Finset.sum_nonneg fun a _ => Finset.sum_nonneg fun b _ => Finset.sum_nonneg
      fun c _ => mul_nonneg (h'.1 a b c) (le_max_right _ _)

/-! ### Versión con datos enteros

Para que el núcleo de Lean pueda verificar las cuentas, el certificado se escribe con enteros
sobre denominadores positivos: `fᵢ = Fᵢ / D`, `πₖ = Pₖ / Dπ`, `uᵢ = Uᵢ / E`, `wₖ = Wₖ / H`.
Cada hipótesis entera es un chequeo finito que se cierra con `decide +kernel`. -/

/-- Parte positiva entera de `s - k`. -/
def pp (s : ℕ) (k : ℤ) : ℤ := max ((s : ℤ) - k) 0

theorem cast_pp (s : ℕ) (k : ℤ) : ((pp s k : ℤ) : ℝ) = max ((s : ℝ) - k) 0 := by
  simp [pp]

/-- Una suma doble de cocientes enteros, pasada a ℝ. -/
theorem suma_doble_real {ι κ : Type*} [Fintype ι] [Fintype κ] (Q : ι → κ → ℤ) (F D Dπ : ℤ)
    (hD : 0 < D) (hDπ : 0 < Dπ) (h : D * ∑ i, ∑ j, Q i j = Dπ * F) :
    ∑ i, ∑ j, ((Q i j : ℝ) / Dπ) = (F : ℝ) / D := by
  have h' : (D : ℝ) * ∑ i, ∑ j, (Q i j : ℝ) = Dπ * F := by exact_mod_cast h
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  have hDπ' : (0 : ℝ) < Dπ := by exact_mod_cast hDπ
  simp only [← Finset.sum_div]
  rw [div_eq_div_iff hDπ'.ne' hD'.ne']
  linarith

/-- Un acoplamiento escrito con enteros es un acoplamiento real. -/
theorem esAcople_de_enteros (F₁ : Fin n₁ → ℤ) (F₂ : Fin n₂ → ℤ) (F₃ : Fin n₃ → ℤ) (D : ℤ)
    (P : Fin n₁ → Fin n₂ → Fin n₃ → ℤ) (Dπ : ℤ) (hD : 0 < D) (hDπ : 0 < Dπ)
    (h0 : ∀ a b c, 0 ≤ P a b c)
    (h1 : ∀ a, D * ∑ b, ∑ c, P a b c = Dπ * F₁ a)
    (h2 : ∀ b, D * ∑ a, ∑ c, P a b c = Dπ * F₂ b)
    (h3 : ∀ c, D * ∑ a, ∑ b, P a b c = Dπ * F₃ c) :
    EsAcople (fun a => (F₁ a : ℝ) / D) (fun b => (F₂ b : ℝ) / D) (fun c => (F₃ c : ℝ) / D)
      (fun a b c => (P a b c : ℝ) / Dπ) := by
  have hDπ' : (0 : ℝ) < Dπ := by exact_mod_cast hDπ
  refine ⟨fun a b c => div_nonneg (by exact_mod_cast h0 a b c) hDπ'.le, fun a => ?_,
    fun b => ?_, fun c => ?_⟩
  · exact suma_doble_real (fun b c => P a b c) _ D Dπ hD hDπ (h1 a)
  · exact suma_doble_real (fun a c => P a b c) _ D Dπ hD hDπ (h2 b)
  · exact suma_doble_real (fun a b => P a b c) _ D Dπ hD hDπ (h3 c)

theorem esp_de_enteros (P : Fin n₁ → Fin n₂ → Fin n₃ → ℤ) (Dπ k : ℤ) :
    esp (fun a b c => (P a b c : ℝ) / Dπ) (fun x => max (x - (k : ℝ)) 0) =
      ((∑ a, ∑ b, ∑ c, P a b c * pp (suma a b c) k : ℤ) : ℝ) / Dπ := by
  simp only [esp, Int.cast_sum, Int.cast_mul, cast_pp, Finset.sum_div]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ =>
    Finset.sum_congr rfl fun c _ => ?_
  ring

theorem suma_fu_de_enteros {m : ℕ} (F U : Fin m → ℤ) (D E : ℤ) :
    ∑ a, (F a : ℝ) / D * ((U a : ℝ) / E) = ((∑ a, F a * U a : ℤ) : ℝ) / (D * E) := by
  simp only [Int.cast_sum, Int.cast_mul, Finset.sum_div]
  refine Finset.sum_congr rfl fun a _ => ?_
  ring

/-- **Certificado entero de no existencia.** Todas las hipótesis son cuentas finitas en `ℤ`. -/
theorem no_existe_minimo_de_enteros
    (F₁ : Fin n₁ → ℤ) (F₂ : Fin n₂ → ℤ) (F₃ : Fin n₃ → ℤ) (D : ℤ)
    (P₁ P₂ : Fin n₁ → Fin n₂ → Fin n₃ → ℤ) (Dπ : ℤ)
    (U₁ : Fin n₁ → ℤ) (U₂ : Fin n₂ → ℤ) (U₃ : Fin n₃ → ℤ) (E : ℤ)
    (k₁ k₂ W₁ W₂ H : ℤ)
    (hD : 0 < D) (hDπ : 0 < Dπ) (hE : 0 < E) (hH : 0 < H) (hW₁ : 0 ≤ W₁) (hW₂ : 0 ≤ W₂)
    (hP₁0 : ∀ a b c, 0 ≤ P₁ a b c)
    (hP₁1 : ∀ a, D * ∑ b, ∑ c, P₁ a b c = Dπ * F₁ a)
    (hP₁2 : ∀ b, D * ∑ a, ∑ c, P₁ a b c = Dπ * F₂ b)
    (hP₁3 : ∀ c, D * ∑ a, ∑ b, P₁ a b c = Dπ * F₃ c)
    (hP₂0 : ∀ a b c, 0 ≤ P₂ a b c)
    (hP₂1 : ∀ a, D * ∑ b, ∑ c, P₂ a b c = Dπ * F₁ a)
    (hP₂2 : ∀ b, D * ∑ a, ∑ c, P₂ a b c = Dπ * F₂ b)
    (hP₂3 : ∀ c, D * ∑ a, ∑ b, P₂ a b c = Dπ * F₃ c)
    (hu : ∀ a b c, H * (U₁ a + U₂ b + U₃ c) ≤
      E * (W₁ * pp (suma a b c) k₁ + W₂ * pp (suma a b c) k₂))
    (hsep : D * E * (W₁ * ∑ a, ∑ b, ∑ c, P₁ a b c * pp (suma a b c) k₁ +
        W₂ * ∑ a, ∑ b, ∑ c, P₂ a b c * pp (suma a b c) k₂) <
      H * Dπ * (∑ a, F₁ a * U₁ a + ∑ b, F₂ b * U₂ b + ∑ c, F₃ c * U₃ c)) :
    ¬ ∃ π, EsMinimoConvexo (fun a => (F₁ a : ℝ) / D) (fun b => (F₂ b : ℝ) / D)
      (fun c => (F₃ c : ℝ) / D) π := by
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  have hDπ' : (0 : ℝ) < Dπ := by exact_mod_cast hDπ
  have hE' : (0 : ℝ) < E := by exact_mod_cast hE
  have hH' : (0 : ℝ) < H := by exact_mod_cast hH
  refine no_existe_minimo_de_certificado (fun a => (U₁ a : ℝ) / E) (fun b => (U₂ b : ℝ) / E)
    (fun c => (U₃ c : ℝ) / E) k₁ k₂ ((W₁ : ℝ) / H) ((W₂ : ℝ) / H)
    (div_nonneg (by exact_mod_cast hW₁) hH'.le) (div_nonneg (by exact_mod_cast hW₂) hH'.le)
    ?_ _ _ (esAcople_de_enteros F₁ F₂ F₃ D P₁ Dπ hD hDπ hP₁0 hP₁1 hP₁2 hP₁3)
    (esAcople_de_enteros F₁ F₂ F₃ D P₂ Dπ hD hDπ hP₂0 hP₂1 hP₂2 hP₂3) ?_
  · intro a b c
    have h := hu a b c
    have h' : (H : ℝ) * (U₁ a + U₂ b + U₃ c) ≤
        E * (W₁ * max ((suma a b c : ℝ) - k₁) 0 + W₂ * max ((suma a b c : ℝ) - k₂) 0) := by
      rw [← cast_pp, ← cast_pp]; exact_mod_cast h
    rw [show (U₁ a : ℝ) / E + U₂ b / E + U₃ c / E = (U₁ a + U₂ b + U₃ c) / E by ring,
      show (W₁ : ℝ) / H * max ((suma a b c : ℝ) - k₁) 0 + W₂ / H * max ((suma a b c : ℝ) - k₂) 0
        = (W₁ * max ((suma a b c : ℝ) - k₁) 0 + W₂ * max ((suma a b c : ℝ) - k₂) 0) / H by ring,
      div_le_div_iff₀ hE' hH']
    linarith
  · rw [esp_de_enteros, esp_de_enteros, suma_fu_de_enteros, suma_fu_de_enteros,
      suma_fu_de_enteros]
    set A₁ : ℤ := ∑ a, ∑ b, ∑ c, P₁ a b c * pp (suma a b c) k₁
    set A₂ : ℤ := ∑ a, ∑ b, ∑ c, P₂ a b c * pp (suma a b c) k₂
    set B₁ : ℤ := ∑ a, F₁ a * U₁ a
    set B₂ : ℤ := ∑ b, F₂ b * U₂ b
    set B₃ : ℤ := ∑ c, F₃ c * U₃ c
    have h : (D : ℝ) * E * (W₁ * A₁ + W₂ * A₂) < H * Dπ * (B₁ + B₂ + B₃) := by
      exact_mod_cast hsep
    have key : (W₁ : ℝ) / H * ((A₁ : ℝ) / Dπ) + W₂ / H * ((A₂ : ℝ) / Dπ) -
        ((B₁ : ℝ) / (D * E) + B₂ / (D * E) + B₃ / (D * E)) =
        (D * E * (W₁ * A₁ + W₂ * A₂) - H * Dπ * (B₁ + B₂ + B₃)) / (H * Dπ * (D * E)) := by
      field_simp
    have hneg : (D * E * (W₁ * A₁ + W₂ * A₂) - H * Dπ * (B₁ + B₂ + B₃) : ℝ) /
        (H * Dπ * (D * E)) < 0 := div_neg_of_neg_of_pos (by linarith) (by positivity)
    linarith

/-- **Certificado entero de existencia.** `π* = P / Dπ` da la suma mínima en orden convexo si, para
cada `k < n₁ + n₂ + n₃`, los potenciales `Uᵢ k / E` quedan bajo `(s - k)₊` y su valor dual iguala
(o supera) a `E_{π*}(S - k)₊`. Todas las hipótesis son cuentas finitas en `ℤ`. -/
theorem es_minimo_de_enteros
    (F₁ : Fin n₁ → ℤ) (F₂ : Fin n₂ → ℤ) (F₃ : Fin n₃ → ℤ) (D : ℤ)
    (P : Fin n₁ → Fin n₂ → Fin n₃ → ℤ) (Dπ : ℤ)
    (U₁ : Fin (n₁ + n₂ + n₃) → Fin n₁ → ℤ) (U₂ : Fin (n₁ + n₂ + n₃) → Fin n₂ → ℤ)
    (U₃ : Fin (n₁ + n₂ + n₃) → Fin n₃ → ℤ) (E : ℤ)
    (hD : 0 < D) (hDπ : 0 < Dπ) (hE : 0 < E)
    (hP0 : ∀ a b c, 0 ≤ P a b c)
    (hP1 : ∀ a, D * ∑ b, ∑ c, P a b c = Dπ * F₁ a)
    (hP2 : ∀ b, D * ∑ a, ∑ c, P a b c = Dπ * F₂ b)
    (hP3 : ∀ c, D * ∑ a, ∑ b, P a b c = Dπ * F₃ c)
    (hu : ∀ k : Fin (n₁ + n₂ + n₃), ∀ a b c,
      U₁ k a + U₂ k b + U₃ k c ≤ E * pp (suma a b c) (k : ℕ))
    (hopt : ∀ k : Fin (n₁ + n₂ + n₃),
      D * E * (∑ a, ∑ b, ∑ c, P a b c * pp (suma a b c) (k : ℕ)) ≤
        Dπ * (∑ a, F₁ a * U₁ k a + ∑ b, F₂ b * U₂ k b + ∑ c, F₃ c * U₃ k c)) :
    EsMinimoConvexo (fun a => (F₁ a : ℝ) / D) (fun b => (F₂ b : ℝ) / D) (fun c => (F₃ c : ℝ) / D)
      (fun a b c => (P a b c : ℝ) / Dπ) := by
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  have hDπ' : (0 : ℝ) < Dπ := by exact_mod_cast hDπ
  have hE' : (0 : ℝ) < E := by exact_mod_cast hE
  refine es_minimo_de_certificados (esAcople_de_enteros F₁ F₂ F₃ D P Dπ hD hDπ hP0 hP1 hP2 hP3)
    fun k hk => ?_
  set kk : Fin (n₁ + n₂ + n₃) := ⟨k, hk⟩
  refine ⟨fun a => (U₁ kk a : ℝ) / E, fun b => (U₂ kk b : ℝ) / E, fun c => (U₃ kk c : ℝ) / E,
    fun a b c => ?_, ?_⟩
  · have h := hu kk a b c
    have h' : ((U₁ kk a + U₂ kk b + U₃ kk c : ℤ) : ℝ) ≤ E * max ((suma a b c : ℝ) - k) 0 := by
      have := cast_pp (suma a b c) (k : ℤ)
      push_cast at this
      rw [← this]; exact_mod_cast h
    push_cast at h'
    rw [show (U₁ kk a : ℝ) / E + U₂ kk b / E + U₃ kk c / E = (U₁ kk a + U₂ kk b + U₃ kk c) / E by
      ring, div_le_iff₀ hE']
    linarith
  · have e := esp_de_enteros P Dπ (k : ℤ)
    push_cast at e
    rw [e, suma_fu_de_enteros, suma_fu_de_enteros, suma_fu_de_enteros]
    set A : ℤ := ∑ a, ∑ b, ∑ c, P a b c * pp (suma a b c) (k : ℤ)
    set B₁ : ℤ := ∑ a, F₁ a * U₁ kk a
    set B₂ : ℤ := ∑ b, F₂ b * U₂ kk b
    set B₃ : ℤ := ∑ c, F₃ c * U₃ kk c
    have h : (D : ℝ) * E * A ≤ Dπ * (B₁ + B₂ + B₃) := by exact_mod_cast hopt kk
    have key : (A : ℝ) / Dπ - ((B₁ : ℝ) / (D * E) + B₂ / (D * E) + B₃ / (D * E)) =
        (D * E * A - Dπ * (B₁ + B₂ + B₃)) / (Dπ * (D * E)) := by
      field_simp
    have hnp : (D * E * A - Dπ * (B₁ + B₂ + B₃) : ℝ) / (Dπ * (D * E)) ≤ 0 :=
      div_nonpos_of_nonpos_of_nonneg (by linarith) (by positivity)
    have hA : ((A : ℤ) : ℝ) =
        ∑ a, ∑ b, ∑ c, (P a b c : ℝ) * ((pp (suma a b c) (k : ℤ) : ℤ) : ℝ) := by
      simp only [A, Int.cast_sum, Int.cast_mul]
    rw [← hA]
    linarith

end OrdenConvexo
