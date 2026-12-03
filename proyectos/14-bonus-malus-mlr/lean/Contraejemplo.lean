/-
Proyecto 14 — La MLR de las probabilidades estacionarias falla con varios siniestros por período
(pregunta abierta de Ágoston–Papp, ASTIN Bulletin 2025, "Conclusions").

Sistema con clases 0,…,4. Con N ~ Poisson(λ) siniestros en el año:
  * N = 0: baja una clase (la 0 se queda);
  * N = 1: sube una clase (la 4 se queda);
  * N ≥ 2: va a la clase 4.
La regla es monótona en la clase y en el número de siniestros.

Con E = e^λ, p₀ = 1/E, p₁ = λ/E y p₂ = 1 − (1+λ)/E, el vector
  w = (1, E−1, E²−E−λ, E³−E²−2Eλ+λ, E⁴−E³−3E²λ+2Eλ+λ²)
cumple las ecuaciones de balance (`estacionaria`), así que es proporcional a la ley estacionaria;
la cadena es irreducible y aperiódica, por lo que la ley estacionaria es única.

Con λ = 1/20 y λ' = 1/10 el cociente π_{λ'}(j)/π_λ(j) baja de la clase 3 a la 4 (`mlr_falla`).
-/
import Mathlib

namespace BonusMalus

noncomputable section

def w0 (_l _E : ℝ) : ℝ := 1
def w1 (_l E : ℝ) : ℝ := E - 1
def w2 (l E : ℝ) : ℝ := E^2 - E - l
def w3 (l E : ℝ) : ℝ := E^3 - E^2 - 2*E*l + l
def w4 (l E : ℝ) : ℝ := E^4 - E^3 - 3*E^2*l + 2*E*l + l^2

/-- Ecuaciones de balance π P = π de la cadena, con p₀ = 1/E, p₁ = λ/E, p₂ = 1 − p₀ − p₁. -/
theorem estacionaria (l E : ℝ) (hE : E ≠ 0) :
    let p0 := 1/E; let p1 := l/E; let p2 := 1 - p0 - p1
    -- clase 0: llegan sin siniestros desde 0 y desde 1
    w0 l E = p0 * w0 l E + p0 * w1 l E ∧
    -- clase 1: sube desde 0 con un siniestro, baja desde 2
    w1 l E = p1 * w0 l E + p0 * w2 l E ∧
    w2 l E = p1 * w1 l E + p0 * w3 l E ∧
    w3 l E = p1 * w2 l E + p0 * w4 l E ∧
    -- clase 4: con ≥ 2 siniestros desde cualquier clase; con 1 desde 3 y 4
    w4 l E = p2 * (w0 l E + w1 l E + w2 l E + w3 l E + w4 l E) + p1 * (w3 l E + w4 l E) := by
  intro p0 p1 p2
  simp only [p0, p1, p2, w0, w1, w2, w3, w4]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> field_simp <;> ring

/-- Los pesos son positivos para λ > 0 (con E = e^λ ≥ 1 + λ + λ²/2). -/
lemma pesos_pos (l E : ℝ) (hl : 0 < l) (hE : 1 + l + l^2/2 ≤ E) :
    0 < w1 l E ∧ 0 < w2 l E ∧ 0 < w3 l E ∧ 0 < w4 l E := by
  have hE1 : 1 < E := by nlinarith
  refine ⟨by unfold w1; linarith, ?_, ?_, ?_⟩
  · unfold w2; nlinarith
  · unfold w3; nlinarith [mul_pos hl (sub_pos.mpr hE1), sq_nonneg (E - 1)]
  · unfold w4; nlinarith [mul_pos hl (sub_pos.mpr hE1), sq_nonneg (E - 1), mul_pos hl hl,
      mul_pos (mul_pos hl (sub_pos.mpr hE1)) (sub_pos.mpr hE1)]

set_option maxHeartbeats 2000000 in
/-- Desigualdad polinomial: con E ∈ [lo, lo + 1/36000], lo = 1 + 1/20 + 1/800,
w₄(1/10, E²)·w₃(1/20, E) < w₃(1/10, E²)·w₄(1/20, E). -/
lemma desigualdad (E : ℝ) (h1 : 1 + 1/20 + (1/20)^2/2 ≤ E)
    (h2 : E ≤ 1 + 1/20 + (1/20)^2/2 + 1/36000) :
    w4 (1/10) (E^2) * w3 (1/20) E < w3 (1/10) (E^2) * w4 (1/20) E := by
  obtain ⟨d, rfl⟩ : ∃ d, E = 1 + 1/20 + (1/20)^2/2 + d := ⟨E - (1 + 1/20 + (1/20)^2/2), by ring⟩
  have hd0 : 0 ≤ d := by linarith
  have hd1 : d ≤ 1/36000 := by linarith
  have key : w4 (1/10) ((1 + 1/20 + (1/20)^2/2 + d)^2) * w3 (1/20) (1 + 1/20 + (1/20)^2/2 + d)
      - w3 (1/10) ((1 + 1/20 + (1/20)^2/2 + d)^2) * w4 (1/20) (1 + 1/20 + (1/20)^2/2 + d) =
      (-36007623412443562015968359/85899345920000000000000000000000) + (-64384013868320083814427589/107374182400000000000000000000)*d + (903429576883142686449571/26843545600000000000000000)*d^2 + (129902068360532791114593/33554432000000000000000)*d^3 + (538340316101153230873/20971520000000000000)*d^4 + (9968451983927274871/131072000000000000)*d^5 + (21178014405650431/163840000000000)*d^6 + (5629160242113/40960000000)*d^7 + (9572719993/102400000)*d^8 + (5076091/128000)*d^9 + (7651/800)*d^10 + (1)*d^11 := by
    unfold w3 w4; ring
  have r : ∀ k : ℕ, d^(k+1) ≤ d * (1/36000:ℝ)^k := fun k => by
    rw [pow_succ']
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hd0 hd1 k) hd0
  have r2 := r 1; have r3 := r 2; have r4 := r 3; have r5 := r 4; have r6 := r 5
  have r7 := r 6; have r8 := r 7; have r9 := r 8; have r10 := r 9; have r11 := r 10
  norm_num at r2 r3 r4 r5 r6 r7 r8 r9 r10 r11
  linarith [key, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, hd0]

/-- Cotas racionales de e^{1/20}. -/
lemma cotas_exp :
    1 + 1/20 + (1/20:ℝ)^2/2 ≤ Real.exp (1/20) ∧
    Real.exp (1/20) ≤ 1 + 1/20 + (1/20:ℝ)^2/2 + 1/36000 := by
  constructor
  · exact Real.quadratic_le_exp_of_nonneg (by norm_num)
  · have h := Real.exp_bound' (x := 1/20) (by norm_num) (by norm_num) (n := 3) (by norm_num)
    simp [Finset.sum_range_succ, Nat.factorial] at h
    norm_num at h ⊢
    linarith

/-- **La MLR falla.** Con λ = 1/20 < λ' = 1/10, las leyes estacionarias π_λ ∝ w(λ, e^λ) y
π_{λ'} ∝ w(λ', e^{λ'}) cumplen π_{λ'}(4)/π_λ(4) < π_{λ'}(3)/π_λ(3). -/
theorem mlr_falla :
    w4 (1/10) (Real.exp (1/10)) / w4 (1/20) (Real.exp (1/20)) <
      w3 (1/10) (Real.exp (1/10)) / w3 (1/20) (Real.exp (1/20)) := by
  obtain ⟨lo, hi⟩ := cotas_exp
  have he : Real.exp (1/10) = Real.exp (1/20) ^ 2 := by
    rw [sq, ← Real.exp_add]; norm_num
  rw [he]
  have pos := pesos_pos (1/20) (Real.exp (1/20)) (by norm_num) lo
  rw [div_lt_div_iff₀ pos.2.2.2 pos.2.2.1]
  exact desigualdad _ lo hi

end

end BonusMalus

#print axioms BonusMalus.mlr_falla
#print axioms BonusMalus.estacionaria
