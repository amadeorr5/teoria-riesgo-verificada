/-
Proyecto 14 — Teorema A: con reglas NO uniformes y un solo siniestro efectivo, la MLR vale.

Clases 0,…,K. Sin siniestros se baja una clase (la 0 se queda), con probabilidad a = P(N = 0).
Con al menos un siniestro se va a T(j), con T no decreciente. Las ecuaciones de corte entre j y j+1:
  a·π_{j+1} = (1 − a)·Σ_{i ≤ j, T(i) > j} π_i,
y como T es monótona, {i ≤ j : T(i) > j} es un intervalo [L j, j] con L no decreciente.
Con ρ = (1 − a)/a, π ∝ w_ρ, donde
  w_ρ(0) = 1,   w_ρ(j+1) = ρ · Σ_{i ∈ [L j, j]} w_ρ(i).
`mlr`: si 0 < ρ ≤ ρ', entonces j ↦ w_{ρ'}(j)/w_ρ(j) es monótona. Como ρ crece con λ
(a = P(N = 0) decrece), esto es la MLR de las leyes estacionarias.
-/
import Mathlib

namespace BonusMalusA

open Finset

/-- Pesos de la recursión de cortes; la ventana del corte j es `Ico (L j) (j+1)`. -/
noncomputable def w (L : ℕ → ℕ) (ρ : ℝ) : ℕ → ℝ
  | 0 => 1
  | j + 1 => ρ * ∑ i ∈ (Ico (L j) (j + 1)).attach, w L ρ i.1
decreasing_by have := (Finset.mem_Ico.mp i.2).2; omega

lemma w_zero (L : ℕ → ℕ) (ρ : ℝ) : w L ρ 0 = 1 := by rw [w]

lemma w_succ (L : ℕ → ℕ) (ρ : ℝ) (j : ℕ) :
    w L ρ (j + 1) = ρ * ∑ i ∈ Ico (L j) (j + 1), w L ρ i := by
  rw [w, Finset.sum_attach (Ico (L j) (j + 1)) (fun i => w L ρ i)]

/-- Promedio ponderado de x sobre `Ico a b` con pesos v. -/
noncomputable def avg (v x : ℕ → ℝ) (a b : ℕ) : ℝ :=
  (∑ i ∈ Ico a b, v i * x i) / ∑ i ∈ Ico a b, v i

section ventanas
variable {v x : ℕ → ℝ}

lemma sum_pos_Ico (hv : ∀ i, 0 < v i) {a b : ℕ} (h : a < b) : 0 < ∑ i ∈ Ico a b, v i :=
  Finset.sum_pos (fun i _ => hv i) ⟨a, Finset.mem_Ico.mpr ⟨le_rfl, h⟩⟩

/-- Agregar a la derecha un punto que no es menor que los de la ventana no baja el promedio. -/
lemma avg_derecha (hv : ∀ i, 0 < v i) {a b : ℕ} (hab : a < b)
    (hx : ∀ i ∈ Ico a b, x i ≤ x b) : avg v x a b ≤ avg v x a (b + 1) := by
  unfold avg
  rw [Finset.sum_Ico_succ_top hab.le, Finset.sum_Ico_succ_top hab.le]
  have hS := sum_pos_Ico hv hab
  have hb := hv b
  rw [div_le_div_iff₀ hS (by linarith)]
  have : ∑ i ∈ Ico a b, v i * x i ≤ (∑ i ∈ Ico a b, v i) * x b := by
    rw [Finset.sum_mul]
    exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hx i hi) (hv i).le
  nlinarith

/-- Sacar a la izquierda un punto que no es mayor que los de la ventana no baja el promedio. -/
lemma avg_izquierda (hv : ∀ i, 0 < v i) {a b : ℕ} (hab : a + 1 < b)
    (hx : ∀ i ∈ Ico a b, x a ≤ x i) : avg v x a b ≤ avg v x (a + 1) b := by
  unfold avg
  rw [Finset.sum_eq_sum_Ico_succ_bot (by omega : a < b),
    Finset.sum_eq_sum_Ico_succ_bot (by omega : a < b)]
  have hS := sum_pos_Ico hv hab
  have ha := hv a
  rw [div_le_div_iff₀ (by linarith) hS]
  have : (∑ i ∈ Ico (a + 1) b, v i) * x a ≤ ∑ i ∈ Ico (a + 1) b, v i * x i := by
    rw [Finset.sum_mul]
    refine Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hx i ?_) (hv i).le
    simp only [Finset.mem_Ico] at hi ⊢; omega
  nlinarith

/-- Correr la ventana hacia la derecha no baja el promedio de una sucesión monótona. -/
lemma avg_mono (hv : ∀ i, 0 < v i) {a b a' b' : ℕ} (ha : a ≤ a') (hb : b ≤ b')
    (hab : a < b) (hab' : a' < b') (hx : ∀ i k, i ≤ k → k < b' → x i ≤ x k) :
    avg v x a b ≤ avg v x a' b' := by
  -- primero se extiende a derecha hasta b'
  have ext : ∀ n, b + n ≤ b' → avg v x a b ≤ avg v x a (b + n) := by
    intro n
    induction n with
    | zero => intro _; simp
    | succ n ih =>
      intro h
      refine (ih (by omega)).trans ?_
      rw [← add_assoc]
      exact avg_derecha hv (by omega) fun i hi => hx i _ (Finset.mem_Ico.mp hi).2.le (by omega)
  -- después se achica a izquierda hasta a'
  have shr : ∀ n, a + n ≤ a' → avg v x a b' ≤ avg v x (a + n) b' := by
    intro n
    induction n with
    | zero => intro _; simp
    | succ n ih =>
      intro h
      refine (ih (by omega)).trans ?_
      rw [← add_assoc]
      exact avg_izquierda hv (by omega) fun i hi =>
        hx _ i (Finset.mem_Ico.mp hi).1 (Finset.mem_Ico.mp hi).2
  have e1 := ext (b' - b) (by omega)
  rw [show b + (b' - b) = b' by omega] at e1
  have e2 := shr (a' - a) (by omega)
  rw [show a + (a' - a) = a' by omega] at e2
  exact e1.trans e2

end ventanas

variable {L : ℕ → ℕ}

lemma w_pos (hL : ∀ j, L j ≤ j) {ρ : ℝ} (hρ : 0 < ρ) : ∀ j, 0 < w L ρ j := by
  intro j
  induction j using Nat.strong_induction_on with
  | _ j ih =>
    cases j with
    | zero => rw [w_zero]; exact one_pos
    | succ j =>
      rw [w_succ]
      exact mul_pos hρ (Finset.sum_pos (fun i hi => ih i (by simp at hi; omega))
        ⟨j, Finset.mem_Ico.mpr ⟨hL j, by omega⟩⟩)

/-- El cociente de pesos es (ρ'/ρ) por el promedio de los cocientes en la ventana. -/
lemma cociente_paso (hL : ∀ j, L j ≤ j) {ρ ρ' : ℝ} (hρ : 0 < ρ) (hρ' : 0 < ρ') (j : ℕ) :
    w L ρ' (j + 1) / w L ρ (j + 1) =
      ρ' / ρ * avg (w L ρ) (fun i => w L ρ' i / w L ρ i) (L j) (j + 1) := by
  have hp := w_pos hL hρ
  have hS := sum_pos_Ico hp (show L j < j + 1 by have := hL j; omega)
  rw [w_succ, w_succ, avg]
  have : ∑ i ∈ Ico (L j) (j + 1), w L ρ i * (w L ρ' i / w L ρ i) =
      ∑ i ∈ Ico (L j) (j + 1), w L ρ' i :=
    Finset.sum_congr rfl fun i _ => by field_simp [(hp i).ne']
  rw [this]
  field_simp

/-- **Teorema A (MLR).** Si L es monótona con L j ≤ j y 0 < ρ ≤ ρ', el cociente
w_{ρ'}(j)/w_ρ(j) es no decreciente en j. -/
theorem mlr (hL : ∀ j, L j ≤ j) (hLm : Monotone L) {ρ ρ' : ℝ} (hρ : 0 < ρ) (hρρ' : ρ ≤ ρ') :
    Monotone fun j => w L ρ' j / w L ρ j := by
  have hρ' : 0 < ρ' := hρ.trans_le hρρ'
  set x : ℕ → ℝ := fun j => w L ρ' j / w L ρ j with hx
  have hp := w_pos hL hρ
  have hp' := w_pos hL hρ'
  -- paso: x j ≤ x (j+1), por inducción fuerte
  have paso : ∀ j, x j ≤ x (j + 1) := by
    intro j
    induction j using Nat.strong_induction_on with
    | _ j ih =>
      have mono : ∀ i k, i ≤ k → k < j + 1 → x i ≤ x k := by
        intro i k hik hk
        induction k, hik using Nat.le_induction with
        | base => exact le_rfl
        | succ k _ ihk => exact (ihk (by omega)).trans (ih k (by omega))
      cases j with
      | zero =>
        have e := cociente_paso hL hρ hρ' 0
        have h0 : L 0 = 0 := by have := hL 0; omega
        simp only [hx]
        rw [e, h0]
        simp [avg, w_zero]
        rw [le_div_iff₀ hρ]; linarith
      | succ j =>
        simp only [hx]
        rw [cociente_paso hL hρ hρ' j, cociente_paso hL hρ hρ' (j + 1)]
        apply mul_le_mul_of_nonneg_left _ (div_pos hρ' hρ).le
        exact avg_mono hp (hLm (Nat.le_succ j)) (Nat.le_succ _)
          (by have := hL j; omega) (by have := hL (j + 1); omega) mono
  exact monotone_nat_of_le_succ paso

end BonusMalusA

#print axioms BonusMalusA.mlr
