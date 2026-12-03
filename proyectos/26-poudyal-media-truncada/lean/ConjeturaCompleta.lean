/-
Proyecto 26 — Conjetura 1 de Poudyal, completa en Lean para la exponencial (incluye el Lema 1).
Ver `../PRUEBA.md`. Este archivo es autocontenido: repite `media_estricta`, `cauchy_exp` y `tp2_exp`
de `ConjeturaPoudyal.lean` (mismas pruebas) y agrega:

* `numPaper`, `denPaper`, `gPaper`: el numerador N*, el denominador H* y g_{tT}(θ) de la ec. (gTt1)
  de la fuente, literalmente, con F(x|θ) = 1 − exp(−x/θ), l = j+1, r = j+1+d
  (así c_{l−1} = c j y la suma Σ_{i=l+1}^{r} es sobre `Ico (j+2) (j+d+2)`).
* `num_eq`, `den_eq` (Lema 1): N* y H* son Σ_k peso_k · medio_k y Σ_k peso_k, con d+2 trozos.
* `conjetura_1`: si c es estrictamente creciente, c_{l−1} < t ≤ c_l ≤ c_r < T ≤ c_{r+1}, y la
  ventana corta al menos dos grupos en longitud positiva (t < c_l o r > l), entonces g_{tT} es
  estrictamente creciente en θ > 0.
* `borde_constante` (de la revisión, `experimentos/revision_lean_extra.lean`): con t = c_l y r = l,
  g_{tT} ≡ (c_l + T)/2, así que la hipótesis de `conjetura_1` es necesaria.

No cubre el último grupo abierto (T > c_m) ni t = 0, y trata sólo la exponencial.
-/
import Mathlib

namespace PoudyalCompleta

open Finset Real

theorem media_estricta {n : ℕ} (w w' m : Fin n → ℝ)
    (hm : Monotone m) (htp : ∀ i j, i ≤ j → w' i * w j ≤ w' j * w i)
    (i0 j0 : Fin n) (hij : m i0 < m j0) (hstr : w' i0 * w j0 < w' j0 * w i0) :
    (∑ i, w i * m i) * (∑ j, w' j) < (∑ i, w' i * m i) * (∑ j, w j) := by
  set T : Fin n → Fin n → ℝ := fun i j => (w' i * w j - w' j * w i) * (m i - m j) with hT
  have hterm : ∀ i j, 0 ≤ T i j := by
    intro i j
    rcases le_total i j with h | h
    · have h1 := htp i j h
      have h2 := hm h
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    · have h1 := htp j i h
      have h2 := hm h
      exact mul_nonneg (by linarith) (by linarith)
  have hlt : i0 < j0 := by
    by_contra h
    rw [not_lt] at h
    have := hm h
    linarith
  have hpos : 0 < T i0 j0 :=
    mul_pos_of_neg_of_neg (by linarith) (by linarith)
  have hsum : 0 < ∑ i, ∑ j, T i j := by
    apply Finset.sum_pos' (fun i _ => Finset.sum_nonneg fun j _ => hterm i j)
    exact ⟨i0, Finset.mem_univ _,
      Finset.sum_pos' (fun j _ => hterm i0 j) ⟨j0, Finset.mem_univ _, hpos⟩⟩
  have hexp : ∑ i, ∑ j, T i j
      = 2 * ((∑ i, w' i * m i) * (∑ j, w j) - (∑ i, w i * m i) * (∑ j, w' j)) := by
    have e1 : ∑ i, ∑ j, T i j
        = ∑ i, ∑ j, (w' i * m i) * w j - ∑ i, ∑ j, (w i * m i) * w' j
          - ∑ i, ∑ j, w' i * (w j * m j) + ∑ i, ∑ j, w i * (w' j * m j) := by
      simp only [hT, ← sum_sub_distrib, ← sum_add_distrib]
      refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
      ring
    have e3 : ∑ i, ∑ j, w' i * (w j * m j) = ∑ i, ∑ j, (w i * m i) * w' j := by
      rw [sum_comm]
      refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
      ring
    have e4 : ∑ i, ∑ j, w i * (w' j * m j) = ∑ i, ∑ j, (w' i * m i) * w j := by
      rw [sum_comm]
      refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
      ring
    rw [e1, e3, e4, ← sum_mul_sum, ← sum_mul_sum]
    ring
  linarith

/-- Valor medio de Cauchy para G(x) = exp(-x/θ), H(x) = exp(-x/θ'), en forma de productos. -/
lemma cauchy_exp {θ θ' a b : ℝ} (hθ : 0 < θ) (hθ' : 0 < θ') (hab : a < b) :
    ∃ ξ ∈ Set.Ioo a b,
      (exp (-a / θ') - exp (-b / θ')) * ((1 / θ) * exp (-ξ / θ))
        = (exp (-a / θ) - exp (-b / θ)) * ((1 / θ') * exp (-ξ / θ')) := by
  have hd : ∀ (s : ℝ), 0 < s → ∀ x : ℝ,
      HasDerivAt (fun y => exp (-y / s)) (-(1 / s) * exp (-x / s)) x := by
    intro s hs x
    have h1 : HasDerivAt (fun y : ℝ => -y / s) (-1 / s) x := by
      simpa using ((hasDerivAt_id x).neg).div_const s
    have := h1.exp
    convert this using 1
    ring
  obtain ⟨ξ, hξ, h⟩ := exists_ratio_hasDerivAt_eq_ratio_slope
    (fun y => exp (-y / θ)) (fun x => -(1 / θ) * exp (-x / θ)) hab
    (by fun_prop) (fun x _ => hd θ hθ x)
    (fun y => exp (-y / θ')) (fun x => -(1 / θ') * exp (-x / θ'))
    (by fun_prop) (fun x _ => hd θ' hθ' x)
  refine ⟨ξ, hξ, ?_⟩
  linarith

/-- TP2 estricta de las probabilidades de grupo de la exponencial de media θ:
P_{[a,b]}(θ') · P_{[c,d]}(θ) < P_{[c,d]}(θ') · P_{[a,b]}(θ) si θ < θ' y b ≤ c. -/
theorem tp2_exp {θ θ' a b c d : ℝ} (hθ : 0 < θ) (hθθ' : θ < θ')
    (hab : a < b) (hbc : b ≤ c) (hcd : c < d) :
    (exp (-a / θ') - exp (-b / θ')) * (exp (-c / θ) - exp (-d / θ))
      < (exp (-c / θ') - exp (-d / θ')) * (exp (-a / θ) - exp (-b / θ)) := by
  have hθ' : 0 < θ' := lt_trans hθ hθθ'
  obtain ⟨ξ, ⟨hξa, hξb⟩, h1⟩ := cauchy_exp hθ hθ' hab
  obtain ⟨η, ⟨hηc, hηd⟩, h2⟩ := cauchy_exp hθ hθ' hcd
  have hξη : ξ < η := by linarith
  -- diferencias positivas de H
  have hX : 0 < exp (-a / θ') - exp (-b / θ') := by
    have : -b / θ' < -a / θ' := div_lt_div_of_pos_right (by linarith) hθ'
    linarith [exp_lt_exp.mpr this]
  have hY : 0 < exp (-c / θ') - exp (-d / θ') := by
    have : -d / θ' < -c / θ' := div_lt_div_of_pos_right (by linarith) hθ'
    linarith [exp_lt_exp.mpr this]
  set X := exp (-a / θ') - exp (-b / θ')
  set Y := exp (-c / θ') - exp (-d / θ')
  set gA := exp (-a / θ) - exp (-b / θ)
  set gC := exp (-c / θ) - exp (-d / θ)
  set l := 1 / θ with hl
  set k := 1 / θ' with hk
  have hk0 : 0 < k := by positivity
  have hl0 : 0 < l := by positivity
  have hkl : k < l := one_div_lt_one_div_of_lt hθ hθθ'
  -- exponentes: -x/θ = -l x
  have ex : ∀ x, exp (-x / θ) = exp (-(l * x)) := fun x => by rw [hl]; congr 1; ring
  have ex' : ∀ x, exp (-x / θ') = exp (-(k * x)) := fun x => by rw [hk]; congr 1; ring
  rw [ex, ex'] at h1 h2
  -- clave: exp(-lη - kξ) < exp(-lξ - kη)
  have hkey : exp (-(l * η)) * exp (-(k * ξ)) < exp (-(l * ξ)) * exp (-(k * η)) := by
    rw [← exp_add, ← exp_add]
    apply exp_lt_exp.mpr
    nlinarith
  have hEξ : 0 < exp (-(k * ξ)) := exp_pos _
  have hEη : 0 < exp (-(k * η)) := exp_pos _
  -- multiplicamos la meta por k² e^{-kξ} e^{-kη} > 0
  have hM : 0 < k * exp (-(k * ξ)) * (k * exp (-(k * η))) := by positivity
  have goal' : X * gC * (k * exp (-(k * ξ)) * (k * exp (-(k * η))))
      < Y * gA * (k * exp (-(k * ξ)) * (k * exp (-(k * η)))) := by
    have eL : X * gC * (k * exp (-(k * ξ)) * (k * exp (-(k * η))))
        = X * Y * l * k * (exp (-(l * η)) * exp (-(k * ξ))) := by
      have : gC * (k * exp (-(k * η))) = Y * (l * exp (-(l * η))) := by linarith
      calc X * gC * (k * exp (-(k * ξ)) * (k * exp (-(k * η))))
          = X * (gC * (k * exp (-(k * η)))) * (k * exp (-(k * ξ))) := by ring
        _ = X * (Y * (l * exp (-(l * η)))) * (k * exp (-(k * ξ))) := by rw [this]
        _ = _ := by ring
    have eR : Y * gA * (k * exp (-(k * ξ)) * (k * exp (-(k * η))))
        = X * Y * l * k * (exp (-(l * ξ)) * exp (-(k * η))) := by
      have : gA * (k * exp (-(k * ξ))) = X * (l * exp (-(l * ξ))) := by linarith
      calc Y * gA * (k * exp (-(k * ξ)) * (k * exp (-(k * η))))
          = Y * (gA * (k * exp (-(k * ξ)))) * (k * exp (-(k * η))) := by ring
        _ = Y * (X * (l * exp (-(l * ξ)))) * (k * exp (-(k * η))) := by rw [this]
        _ = _ := by ring
    rw [eL, eR]
    have hXY : 0 < X * Y * l * k := by positivity
    exact mul_lt_mul_of_pos_left hkey hXY
  exact lt_of_mul_lt_mul_right goal' hM.le

/-- `media_estricta` sobre `range n` con funciones en ℕ. -/
theorem media_range (n : ℕ) (w w' m : ℕ → ℝ)
    (hm : ∀ i i', i ≤ i' → i' < n → m i ≤ m i')
    (htp : ∀ i i', i ≤ i' → i' < n → w' i * w i' ≤ w' i' * w i)
    (i0 j0 : ℕ) (hj0 : j0 < n) (hle : i0 ≤ j0) (hij : m i0 < m j0)
    (hstr : w' i0 * w j0 < w' j0 * w i0) :
    (∑ i ∈ range n, w i * m i) * (∑ i ∈ range n, w' i)
      < (∑ i ∈ range n, w' i * m i) * (∑ i ∈ range n, w i) := by
  have h := media_estricta (fun i : Fin n => w i) (fun i : Fin n => w' i) (fun i : Fin n => m i)
    (fun a b hab => hm a b (Fin.le_iff_val_le_val.mp hab) b.isLt)
    (fun a b hab => htp a b (Fin.le_iff_val_le_val.mp hab) b.isLt)
    ⟨i0, lt_of_le_of_lt hle hj0⟩ ⟨j0, hj0⟩ hij hstr
  simpa only [Fin.sum_univ_eq_sum_range (fun i => w i * m i) n,
    Fin.sum_univ_eq_sum_range w n, Fin.sum_univ_eq_sum_range w' n,
    Fin.sum_univ_eq_sum_range (fun i => w' i * m i) n] using h

/-- Función de distribución de la exponencial de media θ. -/
noncomputable def F (θ x : ℝ) : ℝ := 1 - exp (-x / θ)

/-- Numerador N* de (gTt1): u_l P_l + Σ_{i=l+1}^{r} v_i P_i + z_r P_{r+1}, con l = j+1, r = j+1+d. -/
noncomputable def numPaper (c : ℕ → ℝ) (j d : ℕ) (t T θ : ℝ) : ℝ :=
  (c (j+1) ^ 2 - t ^ 2) / (2 * (c (j+1) - c j)) * (F θ (c (j+1)) - F θ (c j))
  + ∑ i ∈ Ico (j + 2) (j + d + 2), (c i + c (i - 1)) / 2 * (F θ (c i) - F θ (c (i - 1)))
  + (T ^ 2 - c (j+1+d) ^ 2) / (2 * (c (j+1+d+1) - c (j+1+d)))
      * (F θ (c (j+1+d+1)) - F θ (c (j+1+d)))

/-- Denominador H* de (gTt1): A₂ p_r + B₂ p_{r+1} − A₁ p_{l−1} − B₁ p_l. -/
noncomputable def denPaper (c : ℕ → ℝ) (j d : ℕ) (t T θ : ℝ) : ℝ :=
  (c (j+1+d+1) - T) / (c (j+1+d+1) - c (j+1+d)) * F θ (c (j+1+d))
  + (T - c (j+1+d)) / (c (j+1+d+1) - c (j+1+d)) * F θ (c (j+1+d+1))
  - (c (j+1) - t) / (c (j+1) - c j) * F θ (c j)
  - (t - c j) / (c (j+1) - c j) * F θ (c (j+1))

/-- g_{tT}(θ) de la ec. (gTt1). -/
noncomputable def gPaper (c : ℕ → ℝ) (j d : ℕ) (t T θ : ℝ) : ℝ :=
  numPaper c j d t T θ / denPaper c j d t T θ

/-- Fracción del grupo [c (j+k), c (j+k+1)] que cae en la ventana (trozo k, 0 ≤ k ≤ d+1). -/
noncomputable def alfa (c : ℕ → ℝ) (j d : ℕ) (t T : ℝ) (k : ℕ) : ℝ :=
  if k = 0 then (c (j+1) - t) / (c (j+1) - c j)
  else if k = d + 1 then (T - c (j+1+d)) / (c (j+1+d+1) - c (j+1+d)) else 1

/-- Extremos del trozo k. -/
noncomputable def lo (c : ℕ → ℝ) (j : ℕ) (t : ℝ) (k : ℕ) : ℝ := if k = 0 then t else c (j + k)
noncomputable def hi (c : ℕ → ℝ) (j d : ℕ) (T : ℝ) (k : ℕ) : ℝ :=
  if k = d + 1 then T else c (j + k + 1)

/-- Punto medio del trozo k. -/
noncomputable def medio (c : ℕ → ℝ) (j d : ℕ) (t T : ℝ) (k : ℕ) : ℝ :=
  (lo c j t k + hi c j d T k) / 2

/-- Peso del trozo k: fracción por probabilidad del grupo. -/
noncomputable def peso (c : ℕ → ℝ) (j d : ℕ) (t T θ : ℝ) (k : ℕ) : ℝ :=
  alfa c j d t T k * (exp (-c (j + k) / θ) - exp (-c (j + k + 1) / θ))

lemma telesc (f : ℕ → ℝ) (j d : ℕ) :
    ∑ k ∈ range d, (f (j + (k + 1)) - f (j + (k + 1) + 1)) = f (j + 1) - f (j + 1 + d) := by
  induction d with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih]
    have h : j + 1 + (n + 1) = j + (n + 1) + 1 := by omega
    rw [h]; ring_nf

/-- Lema 1, denominador. -/
theorem den_eq (c : ℕ → ℝ) (j d : ℕ) (t T θ : ℝ)
    (h1 : c (j+1) - c j ≠ 0) (h2 : c (j+1+d+1) - c (j+1+d) ≠ 0) :
    denPaper c j d t T θ = ∑ k ∈ range (d + 2), peso c j d t T θ k := by
  rw [show d + 2 = d + 1 + 1 from rfl, sum_range_succ, sum_range_succ']
  have hint : ∑ k ∈ range d, peso c j d t T θ (k + 1)
      = ∑ k ∈ range d, (exp (-c (j + (k + 1)) / θ) - exp (-c (j + (k + 1) + 1) / θ)) := by
    refine sum_congr rfl fun k hk => ?_
    have hk' : k < d := mem_range.mp hk
    have : k ≠ d := by omega
    simp [peso, alfa, this]
  have tel := telesc (fun i => exp (-c i / θ)) j d
  rw [hint, tel]
  have e1 : j + (d + 1) = j + 1 + d := by omega
  simp only [peso, alfa, ite_true, add_zero, Nat.add_one_ne_zero, ite_false, e1]
  simp only [denPaper, F]
  field_simp
  ring

/-- Lema 1, numerador. -/
theorem num_eq (c : ℕ → ℝ) (j d : ℕ) (t T θ : ℝ)
    (h1 : c (j+1) - c j ≠ 0) (h2 : c (j+1+d+1) - c (j+1+d) ≠ 0) :
    numPaper c j d t T θ = ∑ k ∈ range (d + 2), peso c j d t T θ k * medio c j d t T k := by
  rw [show d + 2 = d + 1 + 1 from rfl, sum_range_succ, sum_range_succ']
  have hint : ∑ k ∈ range d, peso c j d t T θ (k + 1) * medio c j d t T (k + 1)
      = ∑ i ∈ Ico (j + 2) (j + d + 2), (c i + c (i - 1)) / 2 * (F θ (c i) - F θ (c (i - 1))) := by
    rw [sum_Ico_eq_sum_range, show j + d + 2 - (j + 2) = d by omega]
    refine sum_congr rfl fun k hk => ?_
    have hk' : k < d := mem_range.mp hk
    have : k + 1 ≠ d + 1 := by omega
    have ea : j + 2 + k - 1 = j + (k + 1) := by omega
    have eb : j + 2 + k = j + (k + 1) + 1 := by omega
    rw [ea, eb]
    simp only [peso, alfa, medio, lo, hi, this, Nat.add_one_ne_zero, ite_false, F]
    ring
  rw [hint]
  have e1 : j + (d + 1) = j + 1 + d := by omega
  simp only [peso, alfa, medio, lo, hi, ite_true, add_zero, Nat.add_one_ne_zero, ite_false, e1,
    show (0 : ℕ) ≠ d + 1 from (Nat.succ_ne_zero d).symm]
  simp only [numPaper, F]
  field_simp
  ring

/-- **Conjetura 1 de Poudyal** (Risks 12(3):45, 2024), para la exponencial de media θ,
con la fórmula (gTt1) tal cual: g_{tT} es estrictamente creciente en θ > 0 si la ventana corta al menos dos
grupos en longitud positiva. -/
theorem conjetura_1 (c : ℕ → ℝ) (j d : ℕ) (t T : ℝ) (hc : StrictMono c)
    (ht : c j < t) (ht' : t ≤ c (j+1)) (hT : c (j+1+d) < T) (hT' : T ≤ c (j+1+d+1))
    (hdos : t < c (j+1) ∨ 1 ≤ d) {θ θ' : ℝ} (hθ : 0 < θ) (hθθ' : θ < θ') :
    gPaper c j d t T θ < gPaper c j d t T θ' := by
  have hθ' : 0 < θ' := lt_trans hθ hθθ'
  have mono : ∀ a b, a ≤ b → c a ≤ c b := fun a b h => hc.monotone h
  have smono : ∀ a b, a < b → c a < c b := fun a b h => hc h
  have hΔ1 : 0 < c (j+1) - c j := by linarith [smono j (j+1) (by omega)]
  have hΔ2 : 0 < c (j+1+d+1) - c (j+1+d) := by linarith [smono (j+1+d) (j+1+d+1) (by omega)]
  -- pesos
  have halfa : ∀ k, 0 ≤ alfa c j d t T k := by
    intro k; unfold alfa
    split_ifs
    · exact div_nonneg (by linarith) hΔ1.le
    · exact div_nonneg (by linarith) hΔ2.le
    · exact zero_le_one
  have hP : ∀ s, 0 < s → ∀ k, 0 < exp (-c (j + k) / s) - exp (-c (j + k + 1) / s) := by
    intro s hs k
    have : -c (j + k + 1) / s < -c (j + k) / s :=
      div_lt_div_of_pos_right (by linarith [smono (j+k) (j+k+1) (by omega)]) hs
    linarith [exp_lt_exp.mpr this]
  have hpeso : ∀ s, 0 < s → ∀ k, 0 ≤ peso c j d t T s k :=
    fun s hs k => mul_nonneg (halfa k) (hP s hs k).le
  have halfaL : 0 < alfa c j d t T (d + 1) := by
    simp only [alfa, Nat.add_one_ne_zero, ite_false, ite_true]
    exact div_pos (by linarith) hΔ2
  have hS : ∀ s, 0 < s → 0 < ∑ k ∈ range (d + 2), peso c j d t T s k := by
    intro s hs
    exact sum_pos' (fun k _ => hpeso s hs k)
      ⟨d + 1, mem_range.mpr (by omega), mul_pos halfaL (hP s hs (d + 1))⟩
  -- TP2 de los pesos
  have htp2 : ∀ i i', i < i' → 0 < alfa c j d t T i * alfa c j d t T i' →
      peso c j d t T θ' i * peso c j d t T θ i' < peso c j d t T θ' i' * peso c j d t T θ i := by
    intro i i' hii' hαα
    have h := tp2_exp hθ hθθ' (smono (j+i) (j+i+1) (by omega)) (mono (j+i+1) (j+i') (by omega))
      (smono (j+i') (j+i'+1) (by omega))
    have := mul_lt_mul_of_pos_left h hαα
    have e1 : peso c j d t T θ' i * peso c j d t T θ i'
        = alfa c j d t T i * alfa c j d t T i' *
          ((exp (-c (j + i) / θ') - exp (-c (j + i + 1) / θ'))
            * (exp (-c (j + i') / θ) - exp (-c (j + i' + 1) / θ))) := by
      simp only [peso]; ring
    have e2 : peso c j d t T θ' i' * peso c j d t T θ i
        = alfa c j d t T i * alfa c j d t T i' *
          ((exp (-c (j + i') / θ') - exp (-c (j + i' + 1) / θ'))
            * (exp (-c (j + i) / θ) - exp (-c (j + i + 1) / θ))) := by
      simp only [peso]; ring
    rw [e1, e2]; exact this
  have htp : ∀ i i', i ≤ i' → i' < d + 2 →
      peso c j d t T θ' i * peso c j d t T θ i' ≤ peso c j d t T θ' i' * peso c j d t T θ i := by
    intro i i' hii' _
    rcases hii'.lt_or_eq with h | h
    · rcases (mul_nonneg (halfa i) (halfa i')).lt_or_eq with hα | hα
      · exact (htp2 i i' h hα).le
      · have e : ∀ s s', peso c j d t T s i * peso c j d t T s' i'
            = (alfa c j d t T i * alfa c j d t T i') *
              ((exp (-c (j + i) / s) - exp (-c (j + i + 1) / s))
                * (exp (-c (j + i') / s') - exp (-c (j + i' + 1) / s'))) := by
          intro s s'; simp only [peso]; ring
        rw [e θ' θ, mul_comm (peso c j d t T θ' i') _, e θ θ', ← hα]; simp
    · subst h; exact le_of_eq (by ring)
  -- medias crecientes
  have hlo : ∀ i i', i ≤ i' → lo c j t i ≤ lo c j t i' := by
    intro i i' hii'; unfold lo
    split_ifs with ha hb hb
    · exact le_rfl
    · linarith [mono (j+1) (j+i') (by omega)]
    · omega
    · exact mono _ _ (by omega)
  have hhi : ∀ i i', i ≤ i' → i' < d + 2 → hi c j d T i ≤ hi c j d T i' := by
    intro i i' hii' hi'; unfold hi
    split_ifs with ha hb hb
    · exact le_rfl
    · omega
    · linarith [mono (j+i+1) (j+1+d) (by omega)]
    · exact mono _ _ (by omega)
  have hm : ∀ i i', i ≤ i' → i' < d + 2 → medio c j d t T i ≤ medio c j d t T i' := by
    intro i i' h h'
    unfold medio; linarith [hlo i i' h, hhi i i' h h']
  -- par estricto
  obtain ⟨i0, hi0, hm0, hα0⟩ : ∃ i0, i0 < d + 1 ∧ medio c j d t T i0 < medio c j d t T (d + 1)
      ∧ 0 < alfa c j d t T i0 := by
    rcases hdos with h | h
    · refine ⟨0, by omega, ?_, ?_⟩
      · have e1 : j + (d + 1) = j + 1 + d := by omega
        simp only [medio, lo, hi, ite_true, Nat.add_one_ne_zero, ite_false, e1,
          show (0 : ℕ) ≠ d + 1 from (Nat.succ_ne_zero d).symm, add_zero]
        linarith [mono (j+1) (j+1+d) (by omega)]
      · simp only [alfa, ite_true]; exact div_pos (by linarith) hΔ1
    · refine ⟨1, by omega, ?_, ?_⟩
      · have e1 : j + (d + 1) = j + 1 + d := by omega
        have hne : (1 : ℕ) ≠ d + 1 := by omega
        simp only [medio, lo, hi, ite_true, Nat.add_one_ne_zero, ite_false, e1, hne, one_ne_zero]
        linarith [mono (j+1+1) (j+1+d) (by omega), smono (j+1) (j+1+d) (by omega)]
      · have hne : (1 : ℕ) ≠ d + 1 := by omega
        simp only [alfa, one_ne_zero, hne, ite_false]; exact one_pos
  have key := media_range (d + 2) (peso c j d t T θ) (peso c j d t T θ') (medio c j d t T)
    hm htp i0 (d + 1) (by omega) (by omega) hm0 (htp2 i0 (d + 1) hi0 (mul_pos hα0 halfaL))
  unfold gPaper
  rw [num_eq c j d t T θ hΔ1.ne' hΔ2.ne', den_eq c j d t T θ hΔ1.ne' hΔ2.ne',
    num_eq c j d t T θ' hΔ1.ne' hΔ2.ne', den_eq c j d t T θ' hΔ1.ne' hΔ2.ne',
    div_lt_div_iff₀ (hS θ hθ) (hS θ' hθ')]
  linarith

/-- Caso borde t = c_l, r = l (d = 0): g es constante (c_l + T)/2.
Lema de la revisión independiente (`revision_lean.md`). -/
theorem borde_constante (c : ℕ → ℝ) (j : ℕ) (T θ : ℝ) (hc : StrictMono c) (hT : c (j+1) < T)
    (hθ : 0 < θ) :
    gPaper c j 0 (c (j+1)) T θ = (c (j+1) + T) / 2 := by
  have h0 : c (j+1) - c j ≠ 0 := by have := hc (show j < j+1 by omega); linarith
  have h1 : c (j+1+0+1) - c (j+1+0) ≠ 0 := by
    have := hc (show j+1+0 < j+1+0+1 by omega); linarith
  have hP : 0 < Real.exp (-c (j+1) / θ) - Real.exp (-c (j+1+1) / θ) := by
    have h := hc (show j+1 < j+1+1 by omega)
    have : -c (j+1+1) / θ < -c (j+1) / θ := div_lt_div_of_pos_right (by linarith) hθ
    linarith [Real.exp_lt_exp.mpr this]
  have hα : 0 < (T - c (j+1)) / (c (j+1+1) - c (j+1)) := by
    have h := hc (show j+1 < j+1+1 by omega)
    exact div_pos (by linarith) (by linarith)
  have hpos := mul_pos hα hP
  unfold gPaper
  rw [num_eq c j 0 _ T θ h0 h1, den_eq c j 0 _ T θ h0 h1]
  norm_num [Finset.sum_range_succ, peso, alfa, medio, lo, hi]
  field_simp
  ring_nf
  have hne := hP.ne'
  ring_nf at hne
  linear_combination (c (1 + j) + T) * inv_mul_cancel₀ hne

end PoudyalCompleta
