"""Exporta a Lean un certificado de EXISTENCIA (certificado_existencia.py) escalado a enteros.

Genera `namespace OrdenConvexo.<Nombre>` con F1..F3, el acoplamiento P, los potenciales U1..U3
(uno por k < n1+n2+n3) y el teorema `existe_minimo`, que aplica `es_minimo_de_enteros` y cierra cada
hipótesis finita con `decide +kernel`. Todo se re-chequea antes en Python.

Uso: ../../../.venv/Scripts/python exportar_existencia.py <salida.lean>
"""
import sys
from fractions import Fraction as Fr
from math import lcm
from certificado_existencia import certificar_existencia
from lp_comun import binom_pmf_frac


def den(qs):
    d = 1
    for q in qs:
        d = lcm(d, Fr(q).denominator)
    return d


def vec(xs):
    return "![" + ", ".join(str(x) for x in xs) + "]"


def exportar(nombre, margs, doc, archivo):
    margs, pi, pots, ley = certificar_existencia(margs)
    sizes = [len(m) for m in margs]
    N = sum(sizes)
    zero = [[Fr(0)] * s for s in sizes]
    potsN = [pots.get(k, zero) for k in range(N)]
    D = den([v for m in margs for v in m])
    F = [[int(v * D) for v in m] for m in margs]
    Dpi = den(pi.values())
    P = [[[int(pi.get((a, b, c), 0) * Dpi) for c in range(sizes[2])] for b in range(sizes[1])] for a in range(sizes[0])]
    E = den([v for U in potsN for u in U for v in u])
    U = [[[int(v * E) for v in potsN[k][i]] for k in range(N)] for i in range(3)]
    pp = lambda s, k: max(s - k, 0)
    R = [range(s) for s in sizes]
    # re-chequeo entero
    assert all(P[a][b][c] >= 0 for a in R[0] for b in R[1] for c in R[2])
    assert all(D * sum(P[a][b][c] for b in R[1] for c in R[2]) == Dpi * F[0][a] for a in R[0])
    assert all(D * sum(P[a][b][c] for a in R[0] for c in R[2]) == Dpi * F[1][b] for b in R[1])
    assert all(D * sum(P[a][b][c] for a in R[0] for b in R[1]) == Dpi * F[2][c] for c in R[2])
    for k in range(N):
        assert all(U[0][k][a] + U[1][k][b] + U[2][k][c] <= E * pp(a + b + c, k)
                   for a in R[0] for b in R[1] for c in R[2])
        A = sum(P[a][b][c] * pp(a + b + c, k) for a in R[0] for b in R[1] for c in R[2])
        B = sum(F[i][v] * U[i][k][v] for i in range(3) for v in R[i])
        assert D * E * A <= Dpi * B, k
    mat = lambda M: "![" + ",\n    ".join("![" + ", ".join(vec(r) for r in fila) + "]" for fila in M) + "]"
    mat2 = lambda M: "![" + ",\n    ".join(vec(r) for r in M) + "]"
    leytxt = ", ".join(f"P(S={s}) = {v}" for s, v in ley.items())
    n1, n2, n3 = sizes
    L = [f"/-! ### {nombre}\n\n{doc}\n\nLa suma mínima tiene ley {leytxt}. -/", f"namespace {nombre}\n"]
    for i in range(3):
        L.append(f"def F{i+1} : Fin {sizes[i]} → ℤ := {vec(F[i])}")
    for i in range(3):
        L.append(f"noncomputable def f{i+1} : Fin {sizes[i]} → ℝ := fun v => (F{i+1} v : ℝ) / {D}")
    L.append(f"\n/-- Acoplamiento minimal (escalado por {Dpi}). -/")
    L.append(f"def P : Fin {n1} → Fin {n2} → Fin {n3} → ℤ :=\n  {mat(P)}\n")
    L.append(f"/-- Potenciales de Kantorovich, uno por cada `k < {N}` (escalados por {E}). -/")
    for i in range(3):
        L.append(f"def U{i+1} : Fin {N} → Fin {sizes[i]} → ℤ :=\n  {mat2(U[i])}\n")
    L.append("""theorem f_eq : f1 = (fun v => (F1 v : ℝ) / ((%(D)s : ℤ) : ℝ)) ∧
    f2 = (fun v => (F2 v : ℝ) / ((%(D)s : ℤ) : ℝ)) ∧ f3 = (fun v => (F3 v : ℝ) / ((%(D)s : ℤ) : ℝ)) := by
  refine ⟨?_, ?_, ?_⟩ <;> funext v <;> simp [f1, f2, f3]

/-- Las marginales suman uno. -/
theorem f_masa : ∑ v, F1 v = %(D)s ∧ ∑ v, F2 v = %(D)s ∧ ∑ v, F3 v = %(D)s := by
  refine ⟨?_, ?_, ?_⟩ <;> decide +kernel

/-- **Existe la suma mínima en orden convexo**, y la da el acoplamiento `P / %(Dpi)s`. -/
theorem existe_minimo :
    EsMinimoConvexo f1 f2 f3 (fun a b c => (P a b c : ℝ) / ((%(Dpi)s : ℤ) : ℝ)) := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  exact es_minimo_de_enteros F1 F2 F3 %(D)s P %(Dpi)s U1 U2 U3 %(E)s
    (by norm_num) (by norm_num) (by norm_num)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel)
""" % dict(D=D, Dpi=Dpi, E=E))
    L.append(f"end {nombre}\n")
    with open(archivo, "a", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    return dict(D=D, Dpi=Dpi, E=E, ley={s: str(v) for s, v in ley.items()})


if __name__ == "__main__":
    salida = sys.argv[1]
    open(salida, "w").close()
    margs = [binom_pmf_frac(m, Fr(p)) for m, p in [(2, "3/10"), (3, "1/2"), (4, "1/5")]]
    print(exportar("Binomiales", margs,
                   "Marginales `Bin(2, 3/10)`, `Bin(3, 1/2)` y `Bin(4, 1/5)` (todas log-cóncavas).", salida))
