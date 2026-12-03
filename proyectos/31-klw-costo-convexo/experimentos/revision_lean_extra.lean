/-
Proyecto 31 — Koike–Lin–Wang (Math. Oper. Res. 2024), §6, pregunta 4: caso n = 3, F uniforme en {0,1,2},
|K| = 2, f(s) = (s − 2)₊. Un acoplamiento es una función de masa w en {0,1,2}³ con las tres marginales uniformes.
* `jm_valor`: toda mezcla conjunta (masa sólo en x₀+x₁+x₂ = 3) da E f(X₀+X₁) = 1/3.
* `cota_inferior`: todo acoplamiento cumple (1/3)·Σ_{pares} E f(X_i+X_j) ≥ 2/9 (certificado dual φ = (−2/9, 0, 4/9)).
* `acoplamiento_wstar`: el acoplamiento intercambiable uniforme sobre las permutaciones de (0,0,2), (0,2,2) y (1,1,1),
  con masa 1/3 cada órbita, tiene marginales uniformes y E f(X_i+X_j) = 2/9 para cada par.
* `ninguna_jm_optima`: el peor par de `wstar` es estrictamente menor que el valor de cualquier mezcla conjunta.
-/
import Mathlib

namespace KLW

/-- f(a + b) = (a + b − 2)₊ en la grilla {0,1,2}². -/
def f : Fin 3 → Fin 3 → ℚ
  | 1, 2 => 1
  | 2, 1 => 1
  | 2, 2 => 2
  | _, _ => 0

/-- Marginales uniformes en las tres coordenadas. -/
def Marginales (w : Fin 3 → Fin 3 → Fin 3 → ℚ) : Prop :=
  (∀ a, ∑ b, ∑ c, w a b c = 1/3) ∧ (∀ b, ∑ a, ∑ c, w a b c = 1/3) ∧ (∀ c, ∑ a, ∑ b, w a b c = 1/3)

/-- Valor esperado de g(X₀, X₁, X₂) bajo w. -/
def E (w : Fin 3 → Fin 3 → Fin 3 → ℚ) (g : Fin 3 → Fin 3 → Fin 3 → ℚ) : ℚ :=
  ∑ a, ∑ b, ∑ c, w a b c * g a b c

theorem jm_valor (w : Fin 3 → Fin 3 → Fin 3 → ℚ) (hm : Marginales w)
    (hjm : ∀ a b c : Fin 3, (a : ℕ) + b + c ≠ 3 → w a b c = 0) :
    E w (fun a b _ => f a b) = 1/3 := by
  obtain ⟨-, -, h3⟩ := hm
  have c0 := h3 0; have c1 := h3 1; have c2 := h3 2
  simp only [Fin.sum_univ_three] at c0 c1 c2
  have z : ∀ a b c : Fin 3, (a : ℕ) + b + c ≠ 3 → w a b c = 0 := hjm
  simp only [E, Fin.sum_univ_three, f]
  have := z 0 0 0 (by decide)
  have := z 0 0 1 (by decide)
  have := z 0 0 2 (by decide)
  have := z 0 1 0 (by decide)
  have := z 0 1 1 (by decide)
  have := z 0 2 0 (by decide)
  have := z 0 2 2 (by decide)
  have := z 1 0 0 (by decide)
  have := z 1 0 1 (by decide)
  have := z 1 1 0 (by decide)
  have := z 1 1 2 (by decide)
  have := z 1 2 1 (by decide)
  have := z 1 2 2 (by decide)
  have := z 2 0 0 (by decide)
  have := z 2 0 2 (by decide)
  have := z 2 1 1 (by decide)
  have := z 2 1 2 (by decide)
  have := z 2 2 0 (by decide)
  have := z 2 2 1 (by decide)
  have := z 2 2 2 (by decide)
  linarith

theorem cota_inferior (w : Fin 3 → Fin 3 → Fin 3 → ℚ) (hm : Marginales w) (hw : ∀ a b c, 0 ≤ w a b c) :
    2/9 ≤ (E w (fun a b _ => f a b) + E w (fun a _ c => f a c) + E w (fun _ b c => f b c)) / 3 := by
  obtain ⟨h1, h2, h3⟩ := hm
  have a0 := h1 0; have a1 := h1 1; have a2 := h1 2
  have b0 := h2 0; have b1 := h2 1; have b2 := h2 2
  have c0 := h3 0; have c1 := h3 1; have c2 := h3 2
  simp only [Fin.sum_univ_three] at a0 a1 a2 b0 b1 b2 c0 c1 c2
  have := hw 0 0 0; have := hw 0 0 1; have := hw 0 0 2; have := hw 0 1 0; have := hw 0 1 1; have := hw 0 1 2
  have := hw 0 2 0; have := hw 0 2 1; have := hw 0 2 2; have := hw 1 0 0; have := hw 1 0 1; have := hw 1 0 2
  have := hw 1 1 0; have := hw 1 1 1; have := hw 1 1 2; have := hw 1 2 0; have := hw 1 2 1; have := hw 1 2 2
  have := hw 2 0 0; have := hw 2 0 1; have := hw 2 0 2; have := hw 2 1 0; have := hw 2 1 1; have := hw 2 1 2
  have := hw 2 2 0; have := hw 2 2 1; have := hw 2 2 2
  simp only [E, Fin.sum_univ_three, f]
  linarith

/-- El acoplamiento: uniforme en las permutaciones de (0,0,2), (0,2,2) y (1,1,1), masa 1/3 por órbita. -/
def wstar : Fin 3 → Fin 3 → Fin 3 → ℚ
  | 1, 1, 1 => 1/3
  | 0, 0, 2 => 1/9
  | 0, 2, 0 => 1/9
  | 2, 0, 0 => 1/9
  | 0, 2, 2 => 1/9
  | 2, 0, 2 => 1/9
  | 2, 2, 0 => 1/9
  | _, _, _ => 0

theorem wstar_marginales : Marginales wstar := by
  refine ⟨?_, ?_, ?_⟩ <;> intro a <;> fin_cases a <;> simp [Fin.sum_univ_three, wstar] <;> norm_num

theorem wstar_nonneg : ∀ a b c, 0 ≤ wstar a b c := by
  intro a b c; fin_cases a <;> fin_cases b <;> fin_cases c <;> simp [wstar]

theorem wstar_pares :
    E wstar (fun a b _ => f a b) = 2/9 ∧ E wstar (fun a _ c => f a c) = 2/9 ∧
      E wstar (fun _ b c => f b c) = 2/9 := by
  refine ⟨?_, ?_, ?_⟩ <;> simp [E, Fin.sum_univ_three, wstar, f] <;> norm_num

/-- Conclusión: en el peor par, `wstar` es estrictamente mejor que cualquier mezcla conjunta. -/
theorem ninguna_jm_optima (w : Fin 3 → Fin 3 → Fin 3 → ℚ) (hm : Marginales w)
    (hjm : ∀ a b c : Fin 3, (a : ℕ) + b + c ≠ 3 → w a b c = 0) :
    max (max (E wstar (fun a b _ => f a b)) (E wstar (fun a _ c => f a c))) (E wstar (fun _ b c => f b c))
      < E w (fun a b _ => f a b) := by
  obtain ⟨h1, h2, h3⟩ := wstar_pares
  rw [h1, h2, h3, jm_valor w hm hjm]; norm_num

end KLW

#print axioms KLW.jm_valor
#print axioms KLW.cota_inferior
#print axioms KLW.wstar_marginales
#print axioms KLW.wstar_nonneg
#print axioms KLW.wstar_pares
#print axioms KLW.ninguna_jm_optima
-- chequeos de fidelidad (agregados por la revision)
example : KLW.f 0 2 = 0 ∧ KLW.f 1 1 = 0 ∧ KLW.f 1 2 = 1 ∧ KLW.f 2 2 = 2 ∧ KLW.f 0 0 = 0 := by decide
example : ∀ a b : Fin 3, KLW.f a b = max 0 (((a : ℕ) + b : ℚ) - 2) := by
  intro a b; fin_cases a <;> fin_cases b <;> norm_num [KLW.f]

-- toda JM pone masa sólo en las 7 ternas con suma 3; wstar NO es JM (masa en (0,0,2))
example : ¬ (∀ a b c : Fin 3, (a : ℕ) + b + c ≠ 3 → KLW.wstar a b c = 0) := by
  intro h; have := h 0 0 2 (by decide); norm_num [KLW.wstar] at this
-- existe una JM con marginales uniformes (la hipotesis de jm_valor no es vacia)
def jm0 : Fin 3 → Fin 3 → Fin 3 → ℚ
  | 0, 1, 2 => 1/6 | 0, 2, 1 => 1/6 | 1, 0, 2 => 1/6 | 1, 2, 0 => 1/6 | 2, 0, 1 => 1/6 | 2, 1, 0 => 1/6 | _, _, _ => 0
example : KLW.Marginales jm0 ∧ ∀ a b c : Fin 3, (a : ℕ) + b + c ≠ 3 → jm0 a b c = 0 := by
  refine ⟨⟨?_, ?_, ?_⟩, ?_⟩
  · intro a; fin_cases a <;> simp [Fin.sum_univ_three, jm0] <;> norm_num
  · intro a; fin_cases a <;> simp [Fin.sum_univ_three, jm0] <;> norm_num
  · intro a; fin_cases a <;> simp [Fin.sum_univ_three, jm0] <;> norm_num
  · intro a b c h; fin_cases a <;> fin_cases b <;> fin_cases c <;> simp_all [jm0]
