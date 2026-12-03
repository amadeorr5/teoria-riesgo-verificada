"""Genera lean/Contraejemplo.lean a partir de exp07_certificado.json (todas las cifras exactas)."""
import json
from fractions import Fraction as F
c = json.load(open("experimentos/exp07_certificado.json"))
X = [F(v) for v in c["X"]]; Y = [F(v) for v in c["Y"]]
l = [F(v) for v in c["l"]]; m1, m2 = F(c["m1"]), F(c["m2"]); t1, k1, k2 = F(c["t1"]), F(c["k1"]), F(c["k2"])
subs = [(F(a), F(b)) for a, b in c["subintervalos"]]
def q(x):  # literal Lean
    x = F(x)
    s = f"({x.numerator}/{x.denominator}:ℝ)" if x.denominator != 1 else f"({x.numerator}:ℝ)"
    return s
def sumexpr(P, var, k, sign="i - t"):
    terms = [f"{q(P[i])} * pp ({i} - {var})^{k}" for i in range(6) if P[i] != 0]
    return " + ".join(terms)
L = []
L.append("""/-
Proyecto 07 — Contraejemplo a la Conjetura 5.1 de Su–Guan–Zou–Hu (arXiv:2610.37025) con n = 4.

X y Y viven en {0,…,5}:
  X = (3/50, 0, 11/20, 1/100, 19/50, 0),   Y = (0, 111/400, 0, 119/200, 1/20, 31/400).
Se certifica:
 * `momentos`: E X = E Y, E X² = E Y², E X³ < E Y³.
 * `orden_4wcx`: E(X − t)₊³ ≤ E(Y − t)₊³ para todo t real (o sea, X ≤_{4-wcx} Y).
 * `psi_nopos`: la función de Farkas Ψ es ≤ 0 en todo ℝ.
 * `no_existe_Z`: no hay ninguna medida de probabilidad μ en ℝ (con momento absoluto de orden 3)
   con momentos 1–3 iguales a los de Y, E_μ(z − t)₊² ≥ E(X − t)₊² en t = 5/2, 3, y
   E_μ(z − t)₊³ ≤ E(Y − t)₊³ en t = 51/50, 5. Toda Z con X ≤_{3-cx} Z ≤_{4-cx} Y cumple eso.
Archivo generado por `experimentos/gen_lean.py` a partir de `experimentos/exp07_certificado.json`.
-/
import Mathlib

open MeasureTheory

namespace SepNConvexo

/-- parte positiva -/
noncomputable def pp (x : ℝ) : ℝ := max x 0

lemma pp_nonneg (x : ℝ) : 0 ≤ pp x := le_max_right _ _
lemma pp_of_le {x : ℝ} (h : x ≤ 0) : pp x = 0 := max_eq_right h
lemma pp_of_ge {x : ℝ} (h : 0 ≤ x) : pp x = x := max_eq_left h
""")
# momentos
def mom(P, k): return sum(P[i] * F(i) ** k for i in range(6))
L.append("theorem momentos :\n" + "    " + " ∧\n    ".join([
    f"({' + '.join(f'{q(X[i])} * {i}^{k}' for i in range(6))}) = ({' + '.join(f'{q(Y[i])} * {i}^{k}' for i in range(6))})"
    for k in range(3)] + [f"({' + '.join(f'{q(X[i])} * {i}^3' for i in range(6))}) < ({' + '.join(f'{q(Y[i])} * {i}^3' for i in range(6))})"])
    + " := by\n  norm_num\n")
# orden 4-wcx
def resolve(var, pts, a, b, tvar=True):
    """líneas que reescriben pp(i - var) o pp(var - i) según el intervalo [a,b]"""
    out = []
    return out
SX = " + ".join(f"{q(X[i])} * pp ({i} - t)^3" for i in range(6) if X[i] != 0)
SY = " + ".join(f"{q(Y[i])} * pp ({i} - t)^3" for i in range(6) if Y[i] != 0)
L.append(f"/-- E(X − t)₊³ -/\nnoncomputable def SX (t : ℝ) : ℝ := {SX}\n/-- E(Y − t)₊³ -/\nnoncomputable def SY (t : ℝ) : ℝ := {SY}\n")
pts_x = sorted(set(i for i in range(6) if X[i] != 0 or Y[i] != 0))
def rw_lines_t(a, b):
    lines = []
    for i in pts_x:
        if F(i) >= b: lines.append(f"    rw [pp_of_ge (show (0:ℝ) ≤ {i} - t by linarith)]")
        elif F(i) <= a: lines.append(f"    rw [pp_of_le (show ({i}:ℝ) - t ≤ 0 by linarith)]")
    return lines
def hints(var, a, b):
    A, B = f"({var} - {q(a)})", f"({q(b)} - {var})"
    ha, hb = f"(sub_nonneg.2 ha)", f"(sub_nonneg.2 hb)"
    return (f"nlinarith [mul_nonneg (mul_nonneg {ha} {ha}) {ha}, mul_nonneg (mul_nonneg {ha} {ha}) {hb}, "
            f"mul_nonneg (mul_nonneg {ha} {hb}) {hb}, mul_nonneg (mul_nonneg {hb} {hb}) {hb}]")
proof = ["theorem orden_4wcx (t : ℝ) : SX t ≤ SY t := by", "  unfold SX SY"]
proof.append("  rcases le_or_gt t 0 with h0 | h0")
proof.append("  · -- t ≤ 0: queda E Y³ − E X³ − (polinomio nulo) > 0")
proof += rw_lines_t(F(-1), F(0))
proof.append("    nlinarith [sq_nonneg t]")
for j in range(5):
    proof.append(f"  rcases le_or_gt t {j+1} with h{j+1} | h{j+1}")
    proof.append(f"  · have ha : ({j}:ℝ) ≤ t := by linarith")
    proof.append(f"    have hb : t ≤ ({j+1}:ℝ) := h{j+1}")
    proof += rw_lines_t(F(j), F(j + 1))
    proof.append("    " + hints("t", F(j), F(j + 1)))
proof.append("  · -- t > 5: todo se anula")
proof += [ln for ln in rw_lines_t(F(5), F(6))]
proof.append("    simp")
L.append("\n".join(proof) + "\n")
# Psi
Psi = (f"{q(l[0])} + {q(l[1])} * z + {q(l[2])} * z^2 + {q(l[3])} * z^3 + {q(m1)} * pp (z - 5/2)^2 + {q(m2)} * pp (z - 3)^2"
       f" - {q(k1)} * pp ({q(t1)} - z)^3 - {q(k2)} * pp (z - 5)^3")
L.append(f"/-- función de Farkas -/\nnoncomputable def Psi (z : ℝ) : ℝ :=\n  {Psi}\n")
knots_psi = [("z - 5/2", F(5, 2), +1), ("z - 3", F(3), +1), (f"{q(t1)} - z", t1, -1), ("z - 5", F(5), +1)]
def rw_lines_z(a, b):
    lines = []
    for expr, t0, sg in knots_psi:
        if sg == +1:
            if t0 <= a: lines.append(f"    rw [pp_of_ge (show (0:ℝ) ≤ {expr} by linarith)]")
            elif t0 >= b: lines.append(f"    rw [pp_of_le (show {expr} ≤ 0 by linarith)]")
        else:
            if t0 >= b: lines.append(f"    rw [pp_of_ge (show (0:ℝ) ≤ {expr} by linarith)]")
            elif t0 <= a: lines.append(f"    rw [pp_of_le (show {expr} ≤ 0 by linarith)]")
    return lines
pr = ["theorem psi_nopos (z : ℝ) : Psi z ≤ 0 := by", "  unfold Psi", "  rcases le_or_gt z 0 with h0 | h0",
      "  · have hs : (0:ℝ) ≤ -z := by linarith"]
pr += rw_lines_z(F(-10), F(0))
pr.append("    nlinarith [mul_nonneg hs hs, mul_nonneg (mul_nonneg hs hs) hs]")
cuts = [b for a, b in subs]
prev = F(0)
for idx, (a, b) in enumerate(subs):
    pr.append(f"  rcases le_or_gt z {q(b)} with g{idx} | g{idx}")
    pr.append(f"  · have ha : {q(a)} ≤ z := by linarith")
    pr.append(f"    have hb : z ≤ {q(b)} := g{idx}")
    pr += rw_lines_z(a, b)
    pr.append("    " + hints("z", a, b))
pr.append("  · have hs : (0:ℝ) ≤ z - 5 := by linarith")
pr += rw_lines_z(F(5), F(10))
pr.append("    nlinarith [mul_nonneg hs hs, mul_nonneg (mul_nonneg hs hs) hs]")
L.append("\n".join(pr) + "\n")
L.append(open("experimentos/lean_parte_medida.txt", encoding="utf-8").read())
L.append("#print axioms no_existe_Z\n")
open("lean/Contraejemplo.lean", "w", encoding="utf-8").write("\n".join(L) + "\nend SepNConvexo\n")
print("ok")
