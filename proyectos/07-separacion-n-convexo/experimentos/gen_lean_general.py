"""Genera un archivo Lean que certifica un contraejemplo a la Conj. 5.1 (n general) a partir de un certificado de exp09.
Uso: python gen_lean_general.py cert.json indice Nombre  ->  ../lean/Nombre.lean
Teoremas: `momentos` (1..n-2 iguales, n-1 distinto), `orden_wcx` (para todo t), `psi_nopos` (para todo z),
`no_existe_Z` (toda medida de probabilidad en ℝ con |z|^{n-1} integrable, momentos 1..n-1 de Y, que domina a X en
colas de orden n-2 y queda debajo de Y en colas de orden n-1, lleva a False)."""
import json, sys
from fractions import Fraction as F
from math import comb
arch, idx, nombre = sys.argv[1], int(sys.argv[2]), sys.argv[3]
c = json.load(open(arch))[idx]
n = c["n"]; d = n - 1
X = [F(v) for v in c["X"]]; Y = [F(v) for v in c["Y"]]; N = len(X) - 1
lam = [F(v) for v in c["lam"]]
mu = {F(k): F(v) for k, v in c["mu"].items()}; nu = {F(k): F(v) for k, v in c["nu"].items()}
def q(x):
    x = F(x)
    return f"({x.numerator}/{x.denominator}:ℝ)" if x.denominator != 1 else f"({x.numerator}:ℝ)"
def mom(R, k): return sum(R[i] * F(i) ** k for i in range(N + 1))
# ---------- verificación exacta con registro de subintervalos ----------
def coefs(a, h):
    out = [F(0)] * (d + 1)
    for k in range(d + 1):
        for i in range(k + 1): out[i] += lam[k] * comb(k, i) * a ** (k - i) * h ** i
    if h > 0:
        for t, m in mu.items():
            if t <= a:
                for i in range(d): out[i] += m * comb(d - 1, i) * (a - t) ** (d - 1 - i) * h ** i
        for t, v in nu.items():
            if t <= a:
                for i in range(d + 1): out[i] -= v * comb(d, i) * (a - t) ** (d - i) * h ** i
    return out
def bern(a, b, dep=0):
    cc = coefs(a, b - a); bb = [sum(F(comb(k, i), comb(d, i)) * cc[i] for i in range(k + 1)) for k in range(d + 1)]
    if all(x <= 0 for x in bb): return [(a, b)]
    assert dep < 30 and bb[0] <= 0 and bb[d] <= 0
    m = (a + b) / 2
    return bern(a, m, dep + 1) + bern(m, b, dep + 1)
knots = sorted(set(mu) | set(nu) | {F(-N if n % 2 else -1), F(N)})
subs = []
for a, b in zip(knots, knots[1:]): subs += bern(a, b)
assert all(x <= 0 for x in coefs(knots[0], F(-1))) and all(x <= 0 for x in coefs(knots[-1], F(1)))
val = sum(lam[k] * mom(Y, k) for k in range(d + 1)) \
    + sum(m * sum(X[x] * max(F(x) - t, 0) ** (d - 1) for x in range(N + 1)) for t, m in mu.items()) \
    - sum(v * sum(Y[x] * max(F(x) - t, 0) ** d for x in range(N + 1)) for t, v in nu.items())
assert val > 0
print("verificado: subintervalos", len(subs), "val", float(val))
# ---------- Lean ----------
L = []
L.append(f"""/-
Proyecto 07 — Contraejemplo a la Conjetura 5.1 de Su–Guan–Zou–Hu con n = {n} (generado por
`experimentos/gen_lean_general.py` desde `{arch}`, índice {idx}).
X = {[str(v) for v in X]}
Y = {[str(v) for v in Y]}   (sobre {{0,…,{N}}})
-/
import Mathlib
open MeasureTheory

namespace SepNConvexo.{nombre}
{"set_option maxHeartbeats 4000000" if d >= 8 else ""}

noncomputable def pp (x : ℝ) : ℝ := max x 0
lemma pp_nonneg (x : ℝ) : 0 ≤ pp x := le_max_right _ _
lemma pp_of_le {{x : ℝ}} (h : x ≤ 0) : pp x = 0 := max_eq_right h
lemma pp_of_ge {{x : ℝ}} (h : 0 ≤ x) : pp x = x := max_eq_left h
lemma cont_pp : Continuous pp := continuous_id.max continuous_const
""")
X_ = lambda k: " + ".join(f"{q(X[i])} * {i}^{k}" for i in range(N + 1) if X[i] != 0)
Y_ = lambda k: " + ".join(f"{q(Y[i])} * {i}^{k}" for i in range(N + 1) if Y[i] != 0)
L.append("theorem momentos :\n    " + " ∧\n    ".join([f"({X_(k)}) = ({Y_(k)})" for k in range(1, d)] + [f"({X_(d)}) < ({Y_(d)})"]) + " := by\n  norm_num\n")
SX = " + ".join(f"{q(X[i])} * pp ({i} - t)^{d}" for i in range(N + 1) if X[i] != 0)
SY = " + ".join(f"{q(Y[i])} * pp ({i} - t)^{d}" for i in range(N + 1) if Y[i] != 0)
AX = " + ".join(f"{q(X[i])} * pp ({i} - t)^{d-1}" for i in range(N + 1) if X[i] != 0)
L.append(f"noncomputable def SX (t : ℝ) : ℝ := {SX}\nnoncomputable def SY (t : ℝ) : ℝ := {SY}\nnoncomputable def AX (t : ℝ) : ℝ := {AX}\n")
pts = [i for i in range(N + 1) if X[i] != 0 or Y[i] != 0]
def hints(v, a, b, deg):
    ha, hb = "(sub_nonneg.2 ha)", "(sub_nonneg.2 hb)"
    hs = []
    for k in range(deg + 1):
        fs = [ha] * k + [hb] * (deg - k)
        e = fs[0]
        for f in fs[1:]: e = f"(mul_nonneg {e} {f})"
        hs.append(e)
    return "linarith [" + ", ".join(hs) + "]"
pr = ["theorem orden_wcx (t : ℝ) : SX t ≤ SY t := by", "  unfold SX SY", "  rcases le_or_gt t 0 with h0 | h0", "  · have hs : (0:ℝ) ≤ -t := by linarith"]
pr += [f"    rw [pp_of_ge (show (0:ℝ) ≤ {i} - t by linarith)]" for i in pts]
pr.append("    linarith [" + ", ".join(f"pow_nonneg hs {k}" for k in range(1, d + 1)) + "]")
for j in range(N):
    pr.append(f"  rcases le_or_gt t {j+1} with h{j+1} | h{j+1}")
    pr.append(f"  · have ha : ({j}:ℝ) ≤ t := by linarith")
    pr.append(f"    have hb : t ≤ ({j+1}:ℝ) := h{j+1}")
    for i in pts:
        if i >= j + 1: pr.append(f"    rw [pp_of_ge (show (0:ℝ) ≤ {i} - t by linarith)]")
        else: pr.append(f"    rw [pp_of_le (show ({i}:ℝ) - t ≤ 0 by linarith)]")
    pr.append("    " + hints("t", j, j + 1, d))
pr.append("  · " + "\n    ".join(f"rw [pp_of_le (show ({i}:ℝ) - t ≤ 0 by linarith)]" for i in pts))
pr.append("    simp")
L.append("\n".join(pr) + "\n")
# Psi como suma izquierda de términos c * f
terms = [(lam[k], f"z^{k}", ("mom", k)) for k in range(d + 1)]
terms += [(m, f"pp (z - {q(t)})^{d-1}", ("mu", t)) for t, m in sorted(mu.items())]
terms += [(-v, f"pp (z - {q(t)})^{d}", ("nu", t)) for t, v in sorted(nu.items())]
def prefix(j): # suma de los primeros j términos, asociada a izquierda
    e = f"{q(terms[0][0])} * {terms[0][1]}"
    for cc, f, _ in terms[1:j]: e = f"({e}) + {q(cc)} * {f}"
    return e
L.append(f"noncomputable def Psi (z : ℝ) : ℝ := {prefix(len(terms))}\n")
pr = ["theorem psi_nopos (z : ℝ) : Psi z ≤ 0 := by", "  unfold Psi"]
tks = sorted(set(mu) | set(nu))
def rw_z(a, b):
    out = []
    for t in tks:
        if t <= a: out.append(f"    rw [pp_of_ge (show (0:ℝ) ≤ z - {q(t)} by linarith)]")
        elif t >= b: out.append(f"    rw [pp_of_le (show z - {q(t)} ≤ 0 by linarith)]")
    return out
a0 = subs[0][0]
pr.append(f"  rcases le_or_gt z {q(a0)} with h0 | h0")
pr.append(f"  · have hs : (0:ℝ) ≤ {q(a0)} - z := by linarith")
pr += rw_z(a0 - 1, a0)
pr.append("    linarith [" + ", ".join(f"pow_nonneg hs {k}" for k in range(1, d + 1)) + "]")
for i_, (a, b) in enumerate(subs):
    pr.append(f"  rcases le_or_gt z {q(b)} with g{i_} | g{i_}")
    pr.append(f"  · have ha : {q(a)} ≤ z := by linarith")
    pr.append(f"    have hb : z ≤ {q(b)} := g{i_}")
    pr += rw_z(a, b)
    pr.append("    " + hints("z", a, b, d))
bN = subs[-1][1]
pr.append(f"  · have hs : (0:ℝ) ≤ z - {q(bN)} := by linarith")
pr += rw_z(bN, bN + 1)
pr.append("    linarith [" + ", ".join(f"pow_nonneg hs {k}" for k in range(1, d + 1)) + "]")
L.append("\n".join(pr) + "\n")
# parte de medida
L.append(f"""lemma abs_pow_le (z : ℝ) {{k m : ℕ}} (h : k ≤ m) : |z|^k ≤ 1 + |z|^m := by
  rcases le_total |z| 1 with h1 | h1
  · have := pow_le_one₀ (abs_nonneg z) h1 (n := k); have := pow_nonneg (abs_nonneg z) m; linarith
  · have := pow_le_pow_right₀ h1 h; linarith

variable (μ : Measure ℝ) [IsProbabilityMeasure μ]

lemma int_abs_pow {{k m : ℕ}} (hm : Integrable (fun z : ℝ => |z|^m) μ) (h : k ≤ m) :
    Integrable (fun z : ℝ => |z|^k) μ :=
  ((integrable_const (1:ℝ)).add hm).mono' (continuous_abs.pow k).aestronglyMeasurable
    (Filter.Eventually.of_forall (fun z => by
      rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg (abs_nonneg _) _)]; exact abs_pow_le z h))

lemma int_pow {{k m : ℕ}} (hm : Integrable (fun z : ℝ => |z|^m) μ) (h : k ≤ m) :
    Integrable (fun z : ℝ => z^k) μ :=
  (int_abs_pow μ hm h).mono' (continuous_pow k).aestronglyMeasurable
    (Filter.Eventually.of_forall (fun z => by rw [Real.norm_eq_abs, abs_pow]))

lemma int_pp {{k m : ℕ}} (hm : Integrable (fun z : ℝ => |z|^m) μ) (h : k ≤ m) (t : ℝ) :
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
""")
def intproof(kind):
    if kind[0] == "mom": return f"(int_pow μ hd (by norm_num : {kind[1]} ≤ {d}))"
    if kind[0] == "mu": return f"(int_pp μ hd (by norm_num : {d-1} ≤ {d}) {q(kind[1])})"
    return f"(int_pp μ hd le_rfl {q(kind[1])})"
hyps = "\n".join(f"    (hm{k} : ∫ z, z^{k} ∂μ = {q(mom(Y, k))})" for k in range(1, d + 1))
th = [f"""/-- **No existe Z.** -/
theorem no_existe_Z (hd : Integrable (fun z : ℝ => |z|^{d}) μ)
{hyps}
    (hlow : ∀ t : ℝ, AX t ≤ ∫ z, pp (z - t)^{d-1} ∂μ)
    (hup : ∀ t : ℝ, ∫ z, pp (z - t)^{d} ∂μ ≤ SY t) : False := by"""]
th.append("  have hm0 : ∫ z, z^0 ∂μ = 1 := by simp")
for j in range(1, len(terms) + 1):
    th.append(f"  have j{j} : Integrable (fun z : ℝ => {prefix(j)}) μ := " +
              (f"{intproof(terms[0][2])}.const_mul _" if j == 1 else f"j{j-1}.add ({intproof(terms[j-1][2])}.const_mul _)"))
th.append("  have key : ∫ z, Psi z ∂μ ≤ 0 := integral_nonpos psi_nopos")
th.append("  unfold Psi at key")
rws = [f"integral_add j{j-1} ({intproof(terms[j-1][2])}.const_mul _)" for j in range(len(terms), 1, -1)]
th.append("  rw [" + ", ".join(rws) + "] at key")
th.append("  simp only [integral_const_mul] at key")
for t, m in sorted(mu.items()):
    v = sum(X[x] * max(F(x) - t, 0) ** (d - 1) for x in range(N + 1))
    th.append(f"  have a_{len(th)} := hlow {q(t)}")
    th.append(f"  rw [show AX {q(t)} = {q(v)} by unfold AX pp; norm_num [max_def]] at a_{len(th)-1}")
for t, v_ in sorted(nu.items()):
    v = sum(Y[x] * max(F(x) - t, 0) ** d for x in range(N + 1))
    th.append(f"  have b_{len(th)} := hup {q(t)}")
    th.append(f"  rw [show SY {q(t)} = {q(v)} by unfold SY pp; norm_num [max_def]] at b_{len(th)-1}")
th.append("  rw [" + ", ".join(f"hm{k}" for k in range(d + 1)) + "] at key")
th.append("  linarith")
L.append("\n".join(th) + "\n")
L.append("#print axioms no_existe_Z\n")
L.append(f"end SepNConvexo.{nombre}\n")
open(f"../lean/{nombre}.lean", "w", encoding="utf-8").write("\n".join(L))
print("escrito ../lean/%s.lean" % nombre)
