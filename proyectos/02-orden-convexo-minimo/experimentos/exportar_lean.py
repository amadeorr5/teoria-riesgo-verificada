"""Exporta a Lean un certificado de no existencia (certificado.py) escalado a enteros.

Genera una sección `namespace OrdenConvexo.<Nombre>` con los datos (vectores `![...]` de enteros) y el
teorema `no_existe_minimo`, que aplica `OrdenConvexo.no_existe_minimo_de_enteros` y cierra cada
hipótesis finita con `decide +kernel` (sin `native_decide`). Todo se re-chequea antes en Python.

Uso: ../../../.venv/Scripts/python exportar_lean.py   (escribe los ejemplos definidos abajo)
"""
from fractions import Fraction as Fr
from math import lcm
from certificado import certificar, verificar


def den_comun(qs):
    d = 1
    for q in qs:
        d = lcm(d, Fr(q).denominator)
    return d


def vec(xs):
    return "![" + ", ".join(str(x) for x in xs) + "]"


def exportar(nombre, pesos_enteros, doc, archivo):
    margs = [[Fr(w, sum(ws)) for w in ws] for ws in pesos_enteros]
    n = len(margs[0])
    assert all(len(m) == n for m in margs)
    c = certificar(margs)
    assert c["valido"]
    verificar(margs, c)
    ks = sorted(c["w"])
    assert 1 <= len(ks) <= 2, f"el teorema Lean admite 2 pesos; hay {ks}"
    if len(ks) == 1:
        ks = ks + [ks[0]]
        c["w"][ks[0]] = c["w"][ks[0]]
        c["pis"][ks[0]] = c["pis"][ks[0]]
        w2 = Fr(0)
    else:
        w2 = c["w"][ks[1]]
    w1 = c["w"][ks[0]]
    # escalas
    D = den_comun([v for m in margs for v in m])
    F = [[int(v * D) for v in m] for m in margs]
    pis = [c["pis"][ks[0]], c["pis"][ks[1]]]
    Dpi = den_comun([v for p in pis for v in p.values()])
    P = [[[[int(p.get((a, b, cc), 0) * Dpi) for cc in range(n)] for b in range(n)] for a in range(n)] for p in pis]
    E = den_comun([v for u in c["u"] for v in u])
    U = [[int(v * E) for v in u] for u in c["u"]]
    H = den_comun([w1, w2])
    W1, W2 = int(w1 * H), int(w2 * H)
    k1, k2 = ks
    # re-chequeo entero (lo mismo que verificará Lean)
    pp = lambda s, k: max(s - k, 0)
    rng = range(n)
    for Pk in P:
        assert all(Pk[a][b][cc] >= 0 for a in rng for b in rng for cc in rng)
        assert all(D * sum(Pk[a][b][cc] for b in rng for cc in rng) == Dpi * F[0][a] for a in rng)
        assert all(D * sum(Pk[a][b][cc] for a in rng for cc in rng) == Dpi * F[1][b] for b in rng)
        assert all(D * sum(Pk[a][b][cc] for a in rng for b in rng) == Dpi * F[2][cc] for cc in rng)
    assert all(H * (U[0][a] + U[1][b] + U[2][cc]) <= E * (W1 * pp(a + b + cc, k1) + W2 * pp(a + b + cc, k2))
               for a in rng for b in rng for cc in rng)
    A1 = sum(P[0][a][b][cc] * pp(a + b + cc, k1) for a in rng for b in rng for cc in rng)
    A2 = sum(P[1][a][b][cc] * pp(a + b + cc, k2) for a in rng for b in rng for cc in rng)
    B = sum(F[i][v] * U[i][v] for i in range(3) for v in rng)
    lhs, rhs = D * E * (W1 * A1 + W2 * A2), H * Dpi * B
    assert lhs < rhs
    margen = Fr(rhs - lhs, D * E * H * Dpi)
    # unimodalidad (débil) de los pesos
    def modas(ws):
        return [m for m in range(n) if all(ws[i] <= ws[i + 1] for i in range(m)) and all(ws[i] >= ws[i + 1] for i in range(m, n - 1))]
    md = [modas(ws)[0] for ws in pesos_enteros]

    def matriz(Pk):
        return "![" + ",\n    ".join("![" + ", ".join(vec(Pk[a][b]) for b in rng) + "]" for a in rng) + "]"

    L = []
    L.append(f"/-! ### {nombre}\n\n{doc}\n\nCertificado: pesos en `k = {k1}` y `k = {k2}`; margen exacto `{margen}`. -/")
    L.append(f"namespace {nombre}\n")
    L.append(f"/-- Pesos enteros de las marginales: `fᵢ(v) = Fᵢ(v) / {D}`. -/")
    for i in range(3):
        L.append(f"def F{i+1} : Fin {n} → ℤ := {vec(F[i])}")
    L.append(f"\n/-- Las tres marginales, como funciones reales. -/")
    for i in range(3):
        L.append(f"noncomputable def f{i+1} : Fin {n} → ℝ := fun v => (F{i+1} v : ℝ) / {D}")
    L.append("")
    for j, Pk in enumerate(P):
        L.append(f"/-- Acoplamiento que alcanza el mínimo de `E(S - {ks[j]})₊` (escalado por {Dpi}). -/")
        L.append(f"def P{j+1} : Fin {n} → Fin {n} → Fin {n} → ℤ :=\n  {matriz(Pk)}\n")
    for i in range(3):
        L.append(f"def U{i+1} : Fin {n} → ℤ := {vec(U[i])}")
    L.append("""
theorem f_eq : f1 = (fun v => (F1 v : ℝ) / ((%(D)s : ℤ) : ℝ)) ∧
    f2 = (fun v => (F2 v : ℝ) / ((%(D)s : ℤ) : ℝ)) ∧ f3 = (fun v => (F3 v : ℝ) / ((%(D)s : ℤ) : ℝ)) := by
  refine ⟨?_, ?_, ?_⟩ <;> funext v <;> simp [f1, f2, f3]

/-- Las marginales son leyes de probabilidad. -/
theorem f_pmf : (∀ v, 0 ≤ f1 v ∧ 0 ≤ f2 v ∧ 0 ≤ f3 v) ∧
    ∑ v, f1 v = 1 ∧ ∑ v, f2 v = 1 ∧ ∑ v, f3 v = 1 := by
  have h0 : ∀ v, 0 ≤ F1 v ∧ 0 ≤ F2 v ∧ 0 ≤ F3 v := by decide +kernel
  have s1 : ∑ v, F1 v = %(D)s := by decide +kernel
  have s2 : ∑ v, F2 v = %(D)s := by decide +kernel
  have s3 : ∑ v, F3 v = %(D)s := by decide +kernel
  refine ⟨fun v => ⟨div_nonneg (by exact_mod_cast (h0 v).1) (by norm_num),
    div_nonneg (by exact_mod_cast (h0 v).2.1) (by norm_num),
    div_nonneg (by exact_mod_cast (h0 v).2.2) (by norm_num)⟩, ?_, ?_, ?_⟩
  · simp only [f1, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s1
  · simp only [f2, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s2
  · simp only [f3, ← Finset.sum_div]
    rw [div_eq_one_iff_eq (by norm_num)]
    exact_mod_cast s3

/-- Las tres marginales son unimodales (modas en %(m1)s, %(m2)s y %(m3)s). -/
theorem f_unimodal : EsUnimodal f1 ∧ EsUnimodal f2 ∧ EsUnimodal f3 := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  refine ⟨unimodal_de_enteros F1 %(D)s (by norm_num) %(m1)s (by decide +kernel),
    unimodal_de_enteros F2 %(D)s (by norm_num) %(m2)s (by decide +kernel),
    unimodal_de_enteros F3 %(D)s (by norm_num) %(m3)s (by decide +kernel)⟩

/-- Hay acoplamientos (el enunciado principal no es vacío). -/
theorem existe_acople : ∃ π, EsAcople f1 f2 f3 π := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  exact ⟨_, esAcople_de_enteros F1 F2 F3 %(D)s P1 %(Dpi)s (by norm_num) (by norm_num)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)⟩

/-- **No existe la suma mínima en orden convexo** para estas marginales unimodales. -/
theorem no_existe_minimo : ¬ ∃ π, EsMinimoConvexo f1 f2 f3 π := by
  obtain ⟨e1, e2, e3⟩ := f_eq
  rw [e1, e2, e3]
  exact no_existe_minimo_de_enteros F1 F2 F3 %(D)s P1 P2 %(Dpi)s U1 U2 U3 %(E)s %(k1)s %(k2)s %(W1)s %(W2)s %(H)s
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel)
""" % dict(D=D, Dpi=Dpi, E=E, k1=k1, k2=k2, W1=W1, W2=W2, H=H, m1=md[0], m2=md[1], m3=md[2]))
    L.append(f"end {nombre}\n")
    with open(archivo, "a", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    return {"D": D, "Dpi": Dpi, "E": E, "H": H, "k": ks, "W": (W1, W2), "margen": margen}


if __name__ == "__main__":
    import sys
    salida = sys.argv[1]
    open(salida, "w").close()
    print(exportar("PicoMeseta", [[1, 1, 1, 1, 1, 1, 20], [1, 50, 1, 1, 1, 1, 1], [1, 1, 1, 1, 50, 1, 1]],
                   "Marginales unimodales de tipo pico con meseta en `{0, …, 6}`: pesos\n"
                   "`(1,1,1,1,1,1,20)/26`, `(1,50,1,1,1,1,1)/56` y `(1,1,1,1,50,1,1)/56`.", salida))
    print(exportar("Estricta", [[50, 51, 52, 53, 54, 55, 1000], [55, 2500, 55, 54, 53, 52, 51], [52, 53, 54, 55, 2500, 55, 54]],
                   "Marginales **estrictamente** unimodales en `{0, …, 6}`: pesos\n"
                   "`(50,51,52,53,54,55,1000)/1315`, `(55,2500,55,54,53,52,51)/2820` y\n"
                   "`(52,53,54,55,2500,55,54)/2823`.", salida))
