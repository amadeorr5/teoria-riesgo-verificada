/-
Proyecto 07 — Contraejemplo a la Conjetura 5.1 de Su–Guan–Zou–Hu con n = 8 (generado por
`experimentos/gen_lean_general.py` desde `exp09_cert_n8_libre_s1.json`, índice 1).
X = ['1/25', '1/20', '13/50', '1/100', '0', '1/10', '0', '1/100', '51/100', '0', '1/50', '0']
Y = ['621977/22503950', '1384513/11251975', '3182071/33755925', '214607/1285940', '0', '0', '0', '269707/1800316', '16235623/45007900', '135549/1800316', '0', '22471/9644550']   (sobre {0,…,11})
-/
import Mathlib
open MeasureTheory

namespace SepNConvexo.ContraejemploN8

noncomputable def pp (x : ℝ) : ℝ := max x 0
lemma pp_nonneg (x : ℝ) : 0 ≤ pp x := le_max_right _ _
lemma pp_of_le {x : ℝ} (h : x ≤ 0) : pp x = 0 := max_eq_right h
lemma pp_of_ge {x : ℝ} (h : 0 ≤ x) : pp x = x := max_eq_left h
lemma cont_pp : Continuous pp := continuous_id.max continuous_const

theorem momentos :
    ((1/25:ℝ) * 0^1 + (1/20:ℝ) * 1^1 + (13/50:ℝ) * 2^1 + (1/100:ℝ) * 3^1 + (1/10:ℝ) * 5^1 + (1/100:ℝ) * 7^1 + (51/100:ℝ) * 8^1 + (1/50:ℝ) * 10^1) = ((621977/22503950:ℝ) * 0^1 + (1384513/11251975:ℝ) * 1^1 + (3182071/33755925:ℝ) * 2^1 + (214607/1285940:ℝ) * 3^1 + (269707/1800316:ℝ) * 7^1 + (16235623/45007900:ℝ) * 8^1 + (135549/1800316:ℝ) * 9^1 + (22471/9644550:ℝ) * 11^1) ∧
    ((1/25:ℝ) * 0^2 + (1/20:ℝ) * 1^2 + (13/50:ℝ) * 2^2 + (1/100:ℝ) * 3^2 + (1/10:ℝ) * 5^2 + (1/100:ℝ) * 7^2 + (51/100:ℝ) * 8^2 + (1/50:ℝ) * 10^2) = ((621977/22503950:ℝ) * 0^2 + (1384513/11251975:ℝ) * 1^2 + (3182071/33755925:ℝ) * 2^2 + (214607/1285940:ℝ) * 3^2 + (269707/1800316:ℝ) * 7^2 + (16235623/45007900:ℝ) * 8^2 + (135549/1800316:ℝ) * 9^2 + (22471/9644550:ℝ) * 11^2) ∧
    ((1/25:ℝ) * 0^3 + (1/20:ℝ) * 1^3 + (13/50:ℝ) * 2^3 + (1/100:ℝ) * 3^3 + (1/10:ℝ) * 5^3 + (1/100:ℝ) * 7^3 + (51/100:ℝ) * 8^3 + (1/50:ℝ) * 10^3) = ((621977/22503950:ℝ) * 0^3 + (1384513/11251975:ℝ) * 1^3 + (3182071/33755925:ℝ) * 2^3 + (214607/1285940:ℝ) * 3^3 + (269707/1800316:ℝ) * 7^3 + (16235623/45007900:ℝ) * 8^3 + (135549/1800316:ℝ) * 9^3 + (22471/9644550:ℝ) * 11^3) ∧
    ((1/25:ℝ) * 0^4 + (1/20:ℝ) * 1^4 + (13/50:ℝ) * 2^4 + (1/100:ℝ) * 3^4 + (1/10:ℝ) * 5^4 + (1/100:ℝ) * 7^4 + (51/100:ℝ) * 8^4 + (1/50:ℝ) * 10^4) = ((621977/22503950:ℝ) * 0^4 + (1384513/11251975:ℝ) * 1^4 + (3182071/33755925:ℝ) * 2^4 + (214607/1285940:ℝ) * 3^4 + (269707/1800316:ℝ) * 7^4 + (16235623/45007900:ℝ) * 8^4 + (135549/1800316:ℝ) * 9^4 + (22471/9644550:ℝ) * 11^4) ∧
    ((1/25:ℝ) * 0^5 + (1/20:ℝ) * 1^5 + (13/50:ℝ) * 2^5 + (1/100:ℝ) * 3^5 + (1/10:ℝ) * 5^5 + (1/100:ℝ) * 7^5 + (51/100:ℝ) * 8^5 + (1/50:ℝ) * 10^5) = ((621977/22503950:ℝ) * 0^5 + (1384513/11251975:ℝ) * 1^5 + (3182071/33755925:ℝ) * 2^5 + (214607/1285940:ℝ) * 3^5 + (269707/1800316:ℝ) * 7^5 + (16235623/45007900:ℝ) * 8^5 + (135549/1800316:ℝ) * 9^5 + (22471/9644550:ℝ) * 11^5) ∧
    ((1/25:ℝ) * 0^6 + (1/20:ℝ) * 1^6 + (13/50:ℝ) * 2^6 + (1/100:ℝ) * 3^6 + (1/10:ℝ) * 5^6 + (1/100:ℝ) * 7^6 + (51/100:ℝ) * 8^6 + (1/50:ℝ) * 10^6) = ((621977/22503950:ℝ) * 0^6 + (1384513/11251975:ℝ) * 1^6 + (3182071/33755925:ℝ) * 2^6 + (214607/1285940:ℝ) * 3^6 + (269707/1800316:ℝ) * 7^6 + (16235623/45007900:ℝ) * 8^6 + (135549/1800316:ℝ) * 9^6 + (22471/9644550:ℝ) * 11^6) ∧
    ((1/25:ℝ) * 0^7 + (1/20:ℝ) * 1^7 + (13/50:ℝ) * 2^7 + (1/100:ℝ) * 3^7 + (1/10:ℝ) * 5^7 + (1/100:ℝ) * 7^7 + (51/100:ℝ) * 8^7 + (1/50:ℝ) * 10^7) < ((621977/22503950:ℝ) * 0^7 + (1384513/11251975:ℝ) * 1^7 + (3182071/33755925:ℝ) * 2^7 + (214607/1285940:ℝ) * 3^7 + (269707/1800316:ℝ) * 7^7 + (16235623/45007900:ℝ) * 8^7 + (135549/1800316:ℝ) * 9^7 + (22471/9644550:ℝ) * 11^7) := by
  norm_num

noncomputable def SX (t : ℝ) : ℝ := (1/25:ℝ) * pp (0 - t)^7 + (1/20:ℝ) * pp (1 - t)^7 + (13/50:ℝ) * pp (2 - t)^7 + (1/100:ℝ) * pp (3 - t)^7 + (1/10:ℝ) * pp (5 - t)^7 + (1/100:ℝ) * pp (7 - t)^7 + (51/100:ℝ) * pp (8 - t)^7 + (1/50:ℝ) * pp (10 - t)^7
noncomputable def SY (t : ℝ) : ℝ := (621977/22503950:ℝ) * pp (0 - t)^7 + (1384513/11251975:ℝ) * pp (1 - t)^7 + (3182071/33755925:ℝ) * pp (2 - t)^7 + (214607/1285940:ℝ) * pp (3 - t)^7 + (269707/1800316:ℝ) * pp (7 - t)^7 + (16235623/45007900:ℝ) * pp (8 - t)^7 + (135549/1800316:ℝ) * pp (9 - t)^7 + (22471/9644550:ℝ) * pp (11 - t)^7
noncomputable def AX (t : ℝ) : ℝ := (1/25:ℝ) * pp (0 - t)^6 + (1/20:ℝ) * pp (1 - t)^6 + (13/50:ℝ) * pp (2 - t)^6 + (1/100:ℝ) * pp (3 - t)^6 + (1/10:ℝ) * pp (5 - t)^6 + (1/100:ℝ) * pp (7 - t)^6 + (51/100:ℝ) * pp (8 - t)^6 + (1/50:ℝ) * pp (10 - t)^6

theorem orden_wcx (t : ℝ) : SX t ≤ SY t := by
  unfold SX SY
  rcases le_or_gt t 0 with h0 | h0
  · have hs : (0:ℝ) ≤ -t := by linarith
    rw [pp_of_ge (show (0:ℝ) ≤ 0 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 1 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3, pow_nonneg hs 4, pow_nonneg hs 5, pow_nonneg hs 6, pow_nonneg hs 7]
  rcases le_or_gt t 1 with h1 | h1
  · have ha : (0:ℝ) ≤ t := by linarith
    have hb : t ≤ (1:ℝ) := h1
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 1 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 2 with h2 | h2
  · have ha : (1:ℝ) ≤ t := by linarith
    have hb : t ≤ (2:ℝ) := h2
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 2 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 3 with h3 | h3
  · have ha : (2:ℝ) ≤ t := by linarith
    have hb : t ≤ (3:ℝ) := h3
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 3 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 4 with h4 | h4
  · have ha : (3:ℝ) ≤ t := by linarith
    have hb : t ≤ (4:ℝ) := h4
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 5 with h5 | h5
  · have ha : (4:ℝ) ≤ t := by linarith
    have hb : t ≤ (5:ℝ) := h5
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 5 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 6 with h6 | h6
  · have ha : (5:ℝ) ≤ t := by linarith
    have hb : t ≤ (6:ℝ) := h6
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (5:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 7 with h7 | h7
  · have ha : (6:ℝ) ≤ t := by linarith
    have hb : t ≤ (7:ℝ) := h7
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (5:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 7 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 8 with h8 | h8
  · have ha : (7:ℝ) ≤ t := by linarith
    have hb : t ≤ (8:ℝ) := h8
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (5:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (7:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 8 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 9 with h9 | h9
  · have ha : (8:ℝ) ≤ t := by linarith
    have hb : t ≤ (9:ℝ) := h9
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (5:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (7:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 9 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 10 with h10 | h10
  · have ha : (9:ℝ) ≤ t := by linarith
    have hb : t ≤ (10:ℝ) := h10
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (5:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (7:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (9:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 10 - t by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt t 11 with h11 | h11
  · have ha : (10:ℝ) ≤ t := by linarith
    have hb : t ≤ (11:ℝ) := h11
    rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (5:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (7:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (9:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (10:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ 11 - t by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  · rw [pp_of_le (show (0:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (1:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (2:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (3:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (5:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (7:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (8:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (9:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (10:ℝ) - t ≤ 0 by linarith)]
    rw [pp_of_le (show (11:ℝ) - t ≤ 0 by linarith)]
    simp

noncomputable def Psi (z : ℝ) : ℝ := (((((((((((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) + (-43181/3164:ℝ) * z^2) + (14508/1295:ℝ) * z^3) + (-10086/2213:ℝ) * z^4) + (8601/8984:ℝ) * z^5) + (-989/9943:ℝ) * z^6) + (36/8897:ℝ) * z^7) + (2515/3863:ℝ) * pp (z - (13/2:ℝ))^6) + (1946/6879:ℝ) * pp (z - (7:ℝ))^6) + (-313/4738:ℝ) * pp (z - (11/2:ℝ))^7

theorem psi_nopos (z : ℝ) : Psi z ≤ 0 := by
  unfold Psi
  rcases le_or_gt z (-1:ℝ) with h0 | h0
  · have hs : (0:ℝ) ≤ (-1:ℝ) - z := by linarith
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7:ℝ) ≤ 0 by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3, pow_nonneg hs 4, pow_nonneg hs 5, pow_nonneg hs 6, pow_nonneg hs 7]
  rcases le_or_gt z (-3/16:ℝ) with g0 | g0
  · have ha : (-1:ℝ) ≤ z := by linarith
    have hb : z ≤ (-3/16:ℝ) := g0
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (7/32:ℝ) with g1 | g1
  · have ha : (-3/16:ℝ) ≤ z := by linarith
    have hb : z ≤ (7/32:ℝ) := g1
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (5/8:ℝ) with g2 | g2
  · have ha : (7/32:ℝ) ≤ z := by linarith
    have hb : z ≤ (5/8:ℝ) := g2
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (9/4:ℝ) with g3 | g3
  · have ha : (5/8:ℝ) ≤ z := by linarith
    have hb : z ≤ (9/4:ℝ) := g3
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (31/8:ℝ) with g4 | g4
  · have ha : (9/4:ℝ) ≤ z := by linarith
    have hb : z ≤ (31/8:ℝ) := g4
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (11/2:ℝ) with g5 | g5
  · have ha : (31/8:ℝ) ≤ z := by linarith
    have hb : z ≤ (11/2:ℝ) := g5
    rw [pp_of_le (show z - (11/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (13/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (6:ℝ) with g6 | g6
  · have ha : (11/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (6:ℝ) := g6
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_le (show z - (13/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (13/2:ℝ) with g7 | g7
  · have ha : (6:ℝ) ≤ z := by linarith
    have hb : z ≤ (13/2:ℝ) := g7
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_le (show z - (13/2:ℝ) ≤ 0 by linarith)]
    rw [pp_of_le (show z - (7:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (7:ℝ) with g8 | g8
  · have ha : (13/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (7:ℝ) := g8
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/2:ℝ) by linarith)]
    rw [pp_of_le (show z - (7:ℝ) ≤ 0 by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (8:ℝ) with g9 | g9
  · have ha : (7:ℝ) ≤ z := by linarith
    have hb : z ≤ (8:ℝ) := g9
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (9:ℝ) with g10 | g10
  · have ha : (8:ℝ) ≤ z := by linarith
    have hb : z ≤ (9:ℝ) := g10
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (10:ℝ) with g11 | g11
  · have ha : (9:ℝ) ≤ z := by linarith
    have hb : z ≤ (10:ℝ) := g11
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (21/2:ℝ) with g12 | g12
  · have ha : (10:ℝ) ≤ z := by linarith
    have hb : z ≤ (21/2:ℝ) := g12
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  rcases le_or_gt z (11:ℝ) with g13 | g13
  · have ha : (21/2:ℝ) ≤ z := by linarith
    have hb : z ≤ (11:ℝ) := g13
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7:ℝ) by linarith)]
    linarith [(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 hb) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 hb)), (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.2 ha) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha)) (sub_nonneg.2 ha))]
  · have hs : (0:ℝ) ≤ z - (11:ℝ) := by linarith
    rw [pp_of_ge (show (0:ℝ) ≤ z - (11/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (13/2:ℝ) by linarith)]
    rw [pp_of_ge (show (0:ℝ) ≤ z - (7:ℝ) by linarith)]
    linarith [pow_nonneg hs 1, pow_nonneg hs 2, pow_nonneg hs 3, pow_nonneg hs 4, pow_nonneg hs 5, pow_nonneg hs 6, pow_nonneg hs 7]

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
theorem no_existe_Z (hd : Integrable (fun z : ℝ => |z|^7) μ)
    (hm1 : ∫ z, z^1 ∂μ = (109/20:ℝ))
    (hm2 : ∫ z, z^2 ∂μ = (3881/100:ℝ))
    (hm3 : ∫ z, z^3 ∂μ = (5989/20:ℝ))
    (hm4 : ∫ z, z^4 ∂μ = (238049/100:ℝ))
    (hm5 : ∫ z, z^5 ∂μ = (384061/20:ℝ))
    (hm6 : ∫ z, z^6 ∂μ = (15645641/100:ℝ))
    (hm7 : ∫ z, z^7 ∂μ = (1653431716093/1285940:ℝ))
    (hlow : ∀ t : ℝ, AX t ≤ ∫ z, pp (z - t)^6 ∂μ)
    (hup : ∀ t : ℝ, ∫ z, pp (z - t)^7 ∂μ ≤ SY t) : False := by
  have hm0 : ∫ z, z^0 ∂μ = 1 := by simp
  have j1 : Integrable (fun z : ℝ => (-175171443/129054980:ℝ) * z^0) μ := (int_pow μ hd (by norm_num : 0 ≤ 7)).const_mul _
  have j2 : Integrable (fun z : ℝ => ((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) μ := j1.add ((int_pow μ hd (by norm_num : 1 ≤ 7)).const_mul _)
  have j3 : Integrable (fun z : ℝ => (((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) + (-43181/3164:ℝ) * z^2) μ := j2.add ((int_pow μ hd (by norm_num : 2 ≤ 7)).const_mul _)
  have j4 : Integrable (fun z : ℝ => ((((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) + (-43181/3164:ℝ) * z^2) + (14508/1295:ℝ) * z^3) μ := j3.add ((int_pow μ hd (by norm_num : 3 ≤ 7)).const_mul _)
  have j5 : Integrable (fun z : ℝ => (((((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) + (-43181/3164:ℝ) * z^2) + (14508/1295:ℝ) * z^3) + (-10086/2213:ℝ) * z^4) μ := j4.add ((int_pow μ hd (by norm_num : 4 ≤ 7)).const_mul _)
  have j6 : Integrable (fun z : ℝ => ((((((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) + (-43181/3164:ℝ) * z^2) + (14508/1295:ℝ) * z^3) + (-10086/2213:ℝ) * z^4) + (8601/8984:ℝ) * z^5) μ := j5.add ((int_pow μ hd (by norm_num : 5 ≤ 7)).const_mul _)
  have j7 : Integrable (fun z : ℝ => (((((((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) + (-43181/3164:ℝ) * z^2) + (14508/1295:ℝ) * z^3) + (-10086/2213:ℝ) * z^4) + (8601/8984:ℝ) * z^5) + (-989/9943:ℝ) * z^6) μ := j6.add ((int_pow μ hd (by norm_num : 6 ≤ 7)).const_mul _)
  have j8 : Integrable (fun z : ℝ => ((((((((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) + (-43181/3164:ℝ) * z^2) + (14508/1295:ℝ) * z^3) + (-10086/2213:ℝ) * z^4) + (8601/8984:ℝ) * z^5) + (-989/9943:ℝ) * z^6) + (36/8897:ℝ) * z^7) μ := j7.add ((int_pow μ hd (by norm_num : 7 ≤ 7)).const_mul _)
  have j9 : Integrable (fun z : ℝ => (((((((((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) + (-43181/3164:ℝ) * z^2) + (14508/1295:ℝ) * z^3) + (-10086/2213:ℝ) * z^4) + (8601/8984:ℝ) * z^5) + (-989/9943:ℝ) * z^6) + (36/8897:ℝ) * z^7) + (2515/3863:ℝ) * pp (z - (13/2:ℝ))^6) μ := j8.add ((int_pp μ hd (by norm_num : 6 ≤ 7) (13/2:ℝ)).const_mul _)
  have j10 : Integrable (fun z : ℝ => ((((((((((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) + (-43181/3164:ℝ) * z^2) + (14508/1295:ℝ) * z^3) + (-10086/2213:ℝ) * z^4) + (8601/8984:ℝ) * z^5) + (-989/9943:ℝ) * z^6) + (36/8897:ℝ) * z^7) + (2515/3863:ℝ) * pp (z - (13/2:ℝ))^6) + (1946/6879:ℝ) * pp (z - (7:ℝ))^6) μ := j9.add ((int_pp μ hd (by norm_num : 6 ≤ 7) (7:ℝ)).const_mul _)
  have j11 : Integrable (fun z : ℝ => (((((((((((-175171443/129054980:ℝ) * z^0) + (61384/8575:ℝ) * z^1) + (-43181/3164:ℝ) * z^2) + (14508/1295:ℝ) * z^3) + (-10086/2213:ℝ) * z^4) + (8601/8984:ℝ) * z^5) + (-989/9943:ℝ) * z^6) + (36/8897:ℝ) * z^7) + (2515/3863:ℝ) * pp (z - (13/2:ℝ))^6) + (1946/6879:ℝ) * pp (z - (7:ℝ))^6) + (-313/4738:ℝ) * pp (z - (11/2:ℝ))^7) μ := j10.add ((int_pp μ hd le_rfl (11/2:ℝ)).const_mul _)
  have key : ∫ z, Psi z ∂μ ≤ 0 := integral_nonpos psi_nopos
  unfold Psi at key
  rw [integral_add j10 ((int_pp μ hd le_rfl (11/2:ℝ)).const_mul _), integral_add j9 ((int_pp μ hd (by norm_num : 6 ≤ 7) (7:ℝ)).const_mul _), integral_add j8 ((int_pp μ hd (by norm_num : 6 ≤ 7) (13/2:ℝ)).const_mul _), integral_add j7 ((int_pow μ hd (by norm_num : 7 ≤ 7)).const_mul _), integral_add j6 ((int_pow μ hd (by norm_num : 6 ≤ 7)).const_mul _), integral_add j5 ((int_pow μ hd (by norm_num : 5 ≤ 7)).const_mul _), integral_add j4 ((int_pow μ hd (by norm_num : 4 ≤ 7)).const_mul _), integral_add j3 ((int_pow μ hd (by norm_num : 3 ≤ 7)).const_mul _), integral_add j2 ((int_pow μ hd (by norm_num : 2 ≤ 7)).const_mul _), integral_add j1 ((int_pow μ hd (by norm_num : 1 ≤ 7)).const_mul _)] at key
  simp only [integral_const_mul] at key
  have a_17 := hlow (13/2:ℝ)
  rw [show AX (13/2:ℝ) = (136239/3200:ℝ) by unfold AX pp; norm_num [max_def]] at a_17
  have a_19 := hlow (7:ℝ)
  rw [show AX (7:ℝ) = (1509/100:ℝ) by unfold AX pp; norm_num [max_def]] at a_19
  have b_21 := hup (11/2:ℝ)
  rw [show SY (11/2:ℝ) = (18352292162899/17283033600:ℝ) by unfold SY pp; norm_num [max_def]] at b_21
  rw [hm0, hm1, hm2, hm3, hm4, hm5, hm6, hm7] at key
  linarith

#print axioms no_existe_Z

end SepNConvexo.ContraejemploN8
