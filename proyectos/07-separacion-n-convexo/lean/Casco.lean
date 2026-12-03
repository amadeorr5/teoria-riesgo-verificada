/-
Proyecto 07 — Contraejemplo a la Conjetura 5.1 de Su–Guan–Zou–Hu con n = 4 (generado por
`experimentos/gen_lean_general.py` desde `exp09_cert_n4_hull_s1.json`, índice 0).
X = ['0', '83/1000', '21/250', '537/1000', '7/100', '113/500', '0']
Y = ['1/1000', '0', '1207/3000', '89/4500', '79/150', '0', '113/2250']   (sobre {0,…,6})
-/
import Mathlib
open MeasureTheory

namespace SepNConvexo.Casco

noncomputable def pp (x : ℝ) : ℝ := max x 0
lemma pp_nonneg (x : ℝ) : 0 ≤ pp x := le_max_right _ _
lemma pp_of_le {x : ℝ} (h : x ≤ 0) : pp x = 0 := max_eq_right h
lemma pp_of_ge {x : ℝ} (h : 0 ≤ x) : pp x = x := max_eq_left h
lemma cont_pp : Continuous pp := continuous_id.max continuous_const

theorem momentos :
    ((83/1000:ℝ) * 1^1 + (21/250:ℝ) * 2^1 + (537/1000:ℝ) * 3^1 + (7/100:ℝ) * 4^1 + (113/500:ℝ) * 5^1) = ((1/1000:ℝ) * 0^1 + (1207/3000:ℝ) * 2^1 + (89/4500:ℝ) * 3^1 + (79/150:ℝ) * 4^1 + (113/2250:ℝ) * 6^1) ∧
    ((83/1000:ℝ) * 1^2 + (21/250:ℝ) * 2^2 + (537/1000:ℝ) * 3^2 + (7/100:ℝ) * 4^2 + (113/500:ℝ) * 5^2) = ((1/1000:ℝ) * 0^2 + (1207/3000:ℝ) * 2^2 + (89/4500:ℝ) * 3^2 + (79/150:ℝ) * 4^2 + (113/2250:ℝ) * 6^2) ∧
    ((83/1000:ℝ) * 1^3 + (21/250:ℝ) * 2^3 + (537/1000:ℝ) * 3^3 + (7/100:ℝ) * 4^3 + (113/500:ℝ) * 5^3) < ((1/1000:ℝ) * 0^3 + (1207/3000:ℝ) * 2^3 + (89/4500:ℝ) * 3^3 + (79/150:ℝ) * 4^3 + (113/2250:ℝ) * 6^3) := by
  norm_num

noncomputable def SX (t : ℝ) : ℝ := (83/1000:ℝ) * pp (1 - t)^3 + (21/250:ℝ) * pp (2 - t)^3 + (537/1000:ℝ) * pp (3 - t)^3 + (7/100:ℝ) * pp (4 - t)^3 + (113/500:ℝ) * pp (5 - t)^3
noncomputable def SY (t : ℝ) : ℝ := (1/1000:ℝ) * pp (0 - t)^3 + (1207/3000:ℝ) * pp (2 - t)^3 + (89/4500:ℝ) * pp (3 - t)^3 + (79/150:ℝ) * pp (4 - t)^3 + (113/2250:ℝ) * pp (6 - t)^3
noncomputable def AX (t : ℝ) : ℝ := (83/1000:ℝ) * pp (1 - t)^2 + (21/250:ℝ) * pp (2 - t)^2 + (537/1000:ℝ) * pp (3 - t)^2 + (7/100:ℝ) * pp (4 - t)^2 + (113/500:ℝ) * pp (5 - t)^2

theorem orden_wcx (t : ℝ) : SX t ≤ SY t := by
  unfold SX SY
  rcases le_or_gt t 0 with h0 | h0
  · have hs : (0:ℝ) ≤ -t := by linarith
    rw [pp_of_ge (show (0:ℝ) ≤ 0 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 1 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3]
  rcases le_or_gt t 1 with h1 | h1
  · have ha : (0:ℝ) ≤ t := by linarith
    have hb : t ≤ (1:ℝ) := h1
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 1 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 2 with h2 | h2
  · have ha : (1:ℝ) ≤ t := by linarith
    have hb : t ≤ (2:ℝ) := h2
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 3 with h3 | h3
  · have ha : (2:ℝ) ≤ t := by linarith
    have hb : t ≤ (3:ℝ) := h3
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 4 with h4 | h4
  · have ha : (3:ℝ) ≤ t := by linarith
    have hb : t ≤ (4:ℝ) := h4
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 4 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 5 with h5 | h5
  · have ha : (4:ℝ) ≤ t := by linarith
    have hb : t ≤ (5:ℝ) := h5
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 6 with h6 | h6
  · have ha : (5:ℝ) ≤ t := by linarith
    have hb : t ≤ (6:ℝ) := h6
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (5:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 6 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  · rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (4:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (5:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (6:ℝ) - t ≤ 0 by linarith)]
    simp

noncomputable def Psi (z : ℝ) : ℝ := (((((((((-5590191/7244842:ℝ) * z^0) + (10283/9706:ℝ) * z^1) + (-2077/4363:ℝ) * z^2) + (347/4999:ℝ) * z^3) + (519/4240:ℝ) * pp (z - (13/4:ℝ))^2) + (1053/4088:ℝ) * pp (z - (7/2:ℝ))^2) + (31/4479:ℝ) * pp (z - (4:ℝ))^2) + (3493/8846:ℝ) * pp (z - (17/4:ℝ))^2) + (-491/2250:ℝ) * pp (z - (11/4:ℝ))^3

theorem psi_nopos (z : ℝ) : Psi z ≤ 0 := by
  unfold Psi
  rcases le_or_gt z (-1:ℝ) with h0 | h0
  · have hs : (0:ℝ) ≤ (-1:ℝ) - z := by linarith
    rw [pp_of_le (show z - (11/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (17/4:ℝ) ≤ 0 by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3]
  rcases le_or_gt z (7/8:ℝ) with g0 | g0
  · have ha : (-1:ℝ) ≤ z := by linarith
    have hb : z ≤ (7/8:ℝ) := g0
    rw [pp_of_le (show z - (11/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (17/4:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (29/16:ℝ) with g1 | g1
  · have ha : (7/8:ℝ) ≤ z := by linarith
    have hb : z ≤ (29/16:ℝ) := g1
    rw [pp_of_le (show z - (11/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (17/4:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (131/64:ℝ) with g2 | g2
  · have ha : (29/16:ℝ) ≤ z := by linarith
    have hb : z ≤ (131/64:ℝ) := g2
    rw [pp_of_le (show z - (11/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (17/4:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (73/32:ℝ) with g3 | g3
  · have ha : (131/64:ℝ) ≤ z := by linarith
    have hb : z ≤ (73/32:ℝ) := g3
    rw [pp_of_le (show z - (11/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (17/4:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (11/4:ℝ) with g4 | g4
  · have ha : (73/32:ℝ) ≤ z := by linarith
    have hb : z ≤ (11/4:ℝ) := g4
    rw [pp_of_le (show z - (11/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (17/4:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (13/4:ℝ) with g5 | g5
  · have ha : (11/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (13/4:ℝ) := g5
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/4:ℝ) by linarith)]
    rw [pp_of_le (show z - (13/4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (17/4:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (7/2:ℝ) with g6 | g6
  · have ha : (13/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (7/2:ℝ) := g6
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/4:ℝ) by linarith)]
    rw [pp_of_le (show z - (7/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (17/4:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (4:ℝ) with g7 | g7
  · have ha : (7/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (4:ℝ) := g7
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7/2:ℝ) by linarith)]
    rw [pp_of_le (show z - (4:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (17/4:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (17/4:ℝ) with g8 | g8
  · have ha : (4:ℝ) ≤ z := by linarith
    have hb : z ≤ (17/4:ℝ) := g8
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_le (show z - (17/4:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (75/16:ℝ) with g9 | g9
  · have ha : (17/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (75/16:ℝ) := g9
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (17/4:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (157/32:ℝ) with g10 | g10
  · have ha : (75/16:ℝ) ≤ z := by linarith
    have hb : z ≤ (157/32:ℝ) := g10
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (17/4:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (41/8:ℝ) with g11 | g11
  · have ha : (157/32:ℝ) ≤ z := by linarith
    have hb : z ≤ (41/8:ℝ) := g11
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (17/4:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (6:ℝ) with g12 | g12
  · have ha : (41/8:ℝ) ≤ z := by linarith
    have hb : z ≤ (6:ℝ) := g12
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (17/4:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  · have hs : (0:ℝ) ≤ z - (6:ℝ) := by linarith
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (4:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (17/4:ℝ) by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3]

lemma abs_pow_le (z : ℝ) {k m : ℕ} (h : k ≤ m) : |z|^k ≤ 1 + |z|^m := by
  rcases le_total |z| 1 with h1 | h1
  · have := pow_le_one₀ (abs_nonneg z) h1 (n := k); have := pow_nonneg (abs_nonneg z) m; linarith
  · have := pow_le_pow_right₀ h1 h; linarith

variable (μ : Measure ℝ) [IsProbabilityMeasure μ]

lemma int_abs_pow {k m : ℕ} (hm : Integrable (fun z : ℝ => |z|^m) μ) (h : k ≤ m) :
    Integrable (fun z : ℝ => |z|^k) μ :=
  ((integrable_const (1:ℝ)).add hm).mono' (continuous_abs.pow k).aestronglyMeasurable
    (Filter.Eventually.of_forall (fun z => by
      rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg (abs_nonneg _) _)]; exact abs_pow_le z h))

lemma int_pow {k m : ℕ} (hm : Integrable (fun z : ℝ => |z|^m) μ) (h : k ≤ m) :
    Integrable (fun z : ℝ => z^k) μ :=
  (int_abs_pow μ hm h).mono' (continuous_pow k).aestronglyMeasurable
    (Filter.Eventually.of_forall (fun z => by rw [Real.norm_eq_abs, abs_pow]))

lemma int_pp {k m : ℕ} (hm : Integrable (fun z : ℝ => |z|^m) μ) (h : k ≤ m) (t : ℝ) :
    Integrable (fun z : ℝ => pp (z - t)^k) μ := by
  have hg : Integrable (fun z : ℝ => 2^(k-1) * (|z|^k + |t|^k)) μ :=
    ((int_abs_pow μ hm h).add (integrable_const _)).const_mul _
  refine hg.mono' ((cont_pp.comp (continuous_id.sub continuous_const)).pow k).aestronglyMeasurable
    (Filter.Eventually.of_forall (fun z => ?_))
  rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg (pp_nonneg _) _)]
  have hle : pp (z - t) ≤ |z| + |t| := by
    unfold pp; apply max_le
    · have := le_abs_self z; have := neg_abs_le t; linarith
    · positivity
  calc pp (z - t)^k ≤ (|z| + |t|)^k := pow_le_pow_left₀ (pp_nonneg _) hle k
    _ ≤ 2^(k-1) * (|z|^k + |t|^k) := add_pow_le (abs_nonneg _) (abs_nonneg _) k

/-- **No existe Z.** -/
theorem no_existe_Z (hd : Integrable (fun z : ℝ => |z|^3) μ)
    (hm1 : ∫ z, z^1 ∂μ = (409/125:ℝ))
    (hm2 : ∫ z, z^2 ∂μ = (6011/500:ℝ))
    (hm3 : ∫ z, z^3 ∂μ = (72461/1500:ℝ))
    (hlow : ∀ t : ℝ, AX t ≤ ∫ z, pp (z - t)^2 ∂μ)
    (hup : ∀ t : ℝ, ∫ z, pp (z - t)^3 ∂μ ≤ SY t) : False := by
  have hm0 : ∫ z, z^0 ∂μ = 1 := by simp
  have j1 : Integrable (fun z : ℝ => (-5590191/7244842:ℝ) * z^0) μ := (int_pow μ hd (by norm_num : 0 ≤ 3)).const_mul _
  have j2 : Integrable (fun z : ℝ => ((-5590191/7244842:ℝ) * z^0) + (10283/9706:ℝ) * z^1) μ := j1.add ((int_pow μ hd (by norm_num : 1 ≤ 3)).const_mul _)
  have j3 : Integrable (fun z : ℝ => (((-5590191/7244842:ℝ) * z^0) + (10283/9706:ℝ) * z^1) + (-2077/4363:ℝ) * z^2) μ := j2.add ((int_pow μ hd (by norm_num : 2 ≤ 3)).const_mul _)
  have j4 : Integrable (fun z : ℝ => ((((-5590191/7244842:ℝ) * z^0) + (10283/9706:ℝ) * z^1) + (-2077/4363:ℝ) * z^2) + (347/4999:ℝ) * z^3) μ := j3.add ((int_pow μ hd (by norm_num : 3 ≤ 3)).const_mul _)
  have j5 : Integrable (fun z : ℝ => (((((-5590191/7244842:ℝ) * z^0) + (10283/9706:ℝ) * z^1) + (-2077/4363:ℝ) * z^2) + (347/4999:ℝ) * z^3) + (519/4240:ℝ) * pp (z - (13/4:ℝ))^2) μ := j4.add ((int_pp μ hd (by norm_num : 2 ≤ 3) (13/4:ℝ)).const_mul _)
  have j6 : Integrable (fun z : ℝ => ((((((-5590191/7244842:ℝ) * z^0) + (10283/9706:ℝ) * z^1) + (-2077/4363:ℝ) * z^2) + (347/4999:ℝ) * z^3) + (519/4240:ℝ) * pp (z - (13/4:ℝ))^2) + (1053/4088:ℝ) * pp (z - (7/2:ℝ))^2) μ := j5.add ((int_pp μ hd (by norm_num : 2 ≤ 3) (7/2:ℝ)).const_mul _)
  have j7 : Integrable (fun z : ℝ => (((((((-5590191/7244842:ℝ) * z^0) + (10283/9706:ℝ) * z^1) + (-2077/4363:ℝ) * z^2) + (347/4999:ℝ) * z^3) + (519/4240:ℝ) * pp (z - (13/4:ℝ))^2) + (1053/4088:ℝ) * pp (z - (7/2:ℝ))^2) + (31/4479:ℝ) * pp (z - (4:ℝ))^2) μ := j6.add ((int_pp μ hd (by norm_num : 2 ≤ 3) (4:ℝ)).const_mul _)
  have j8 : Integrable (fun z : ℝ => ((((((((-5590191/7244842:ℝ) * z^0) + (10283/9706:ℝ) * z^1) + (-2077/4363:ℝ) * z^2) + (347/4999:ℝ) * z^3) + (519/4240:ℝ) * pp (z - (13/4:ℝ))^2) + (1053/4088:ℝ) * pp (z - (7/2:ℝ))^2) + (31/4479:ℝ) * pp (z - (4:ℝ))^2) + (3493/8846:ℝ) * pp (z - (17/4:ℝ))^2) μ := j7.add ((int_pp μ hd (by norm_num : 2 ≤ 3) (17/4:ℝ)).const_mul _)
  have j9 : Integrable (fun z : ℝ => (((((((((-5590191/7244842:ℝ) * z^0) + (10283/9706:ℝ) * z^1) + (-2077/4363:ℝ) * z^2) + (347/4999:ℝ) * z^3) + (519/4240:ℝ) * pp (z - (13/4:ℝ))^2) + (1053/4088:ℝ) * pp (z - (7/2:ℝ))^2) + (31/4479:ℝ) * pp (z - (4:ℝ))^2) + (3493/8846:ℝ) * pp (z - (17/4:ℝ))^2) + (-491/2250:ℝ) * pp (z - (11/4:ℝ))^3) μ := j8.add ((int_pp μ hd le_rfl (11/4:ℝ)).const_mul _)
  have key : ∫ z, Psi z ∂μ ≤ 0 := integral_nonpos psi_nopos
  unfold Psi at key
  rw [integral_add j8 ((int_pp μ hd le_rfl (11/4:ℝ)).const_mul _), integral_add j7 ((int_pp μ hd (by norm_num : 2 ≤ 3) (17/4:ℝ)).const_mul _), integral_add j6 ((int_pp μ hd (by norm_num : 2 ≤ 3) (4:ℝ)).const_mul _), integral_add j5 ((int_pp μ hd (by norm_num : 2 ≤ 3) (7/2:ℝ)).const_mul _), integral_add j4 ((int_pp μ hd (by norm_num : 2 ≤ 3) (13/4:ℝ)).const_mul _), integral_add j3 ((int_pow μ hd (by norm_num : 3 ≤ 3)).const_mul _), integral_add j2 ((int_pow μ hd (by norm_num : 2 ≤ 3)).const_mul _), integral_add j1 ((int_pow μ hd (by norm_num : 1 ≤ 3)).const_mul _)] at key
  simp only [integral_const_mul] at key
  have a_15 := hlow (13/4:ℝ)
  rw [show AX (13/4:ℝ) = (1463/2000:ℝ) by unfold AX pp; norm_num [max_def]] at a_15
  have a_17 := hlow (7/2:ℝ)
  rw [show AX (7/2:ℝ) = (263/500:ℝ) by unfold AX pp; norm_num [max_def]] at a_17
  have a_19 := hlow (4:ℝ)
  rw [show AX (4:ℝ) = (113/500:ℝ) by unfold AX pp; norm_num [max_def]] at a_19
  have a_21 := hlow (17/4:ℝ)
  rw [show AX (17/4:ℝ) = (1017/8000:ℝ) by unfold AX pp; norm_num [max_def]] at a_21
  have b_23 := hup (11/4:ℝ)
  rw [show SY (11/4:ℝ) = (264287/96000:ℝ) by unfold SY pp; norm_num [max_def]] at b_23
  rw [hm0, hm1, hm2, hm3] at key
  linarith

#print axioms no_existe_Z

end SepNConvexo.Casco
