"""exp12 — Certificado por intervalos (Krawczyk) del camino de patas generales del Teorema 5.1,
ejemplo θ = (-0,99; -0,98; -0,97). Para cada caja de ρ en [ρ_T^+, 1]:
  (a) Krawczyk: existe una única solución l(ρ) del sistema G(l,ρ) = 0 dentro de una caja L, para todo ρ de la caja;
  (b) por el teorema de la función implícita, dl/dρ = -J^{-1} G_ρ en L × caja (regla de Cramer por intervalos) y se certifica
      dl_i/dρ < 0, dr_i/dρ > 0 (r_i = -ρ l_i) y dP/dρ > 0 (P = -ρ l1 l2 l3);
  (c) corchete de ρ_T: E(ρ) = Σ_i ∫_{l_i}^{r_i} log(-x) f_i / m - log κ cambia de signo;
  (d) g(1,1,1) = I_1 + I_2 > 0 con I_i = ∫φ_i', acotado por abajo con las cajas (sólo los tramos donde φ_i' < 0 restan).
Uso: python exp12_krawczyk_ej2.py"""
import numpy as np, warnings
from scipy.optimize import fsolve
from mpmath import iv, mpf
import mpmath as mp
warnings.filterwarnings("ignore"); iv.dps = 30
TH = [iv.mpf('-0.99'), iv.mpf('-0.98'), iv.mpf('-0.97')]; THf = [-0.99, -0.98, -0.97]
Fi = lambda i, x: (x + 1) / 2 + TH[i] * (x * x - 1) / 4
fi = lambda i, x: (1 + TH[i] * x) / 2
def G(l, r): return [Fi(i, l[i]) + sum(Fi(j, -r * l[j]) for j in range(3) if j != i) - 2 for i in range(3)]
def J(l, r): return [[fi(i, l[i]) if i == j else -r * fi(j, -r * l[j]) for j in range(3)] for i in range(3)]
def Gr(l, r): return [sum(fi(j, -r * l[j]) * (-l[j]) for j in range(3) if j != i) for i in range(3)]
def solf(r, l0):
    Ff = lambda x, i: (x + 1) / 2 + THf[i] * (x * x - 1) / 4
    return fsolve(lambda l: [Ff(l[i], i) + sum(Ff(-r * l[j], j) for j in range(3) if j != i) - 2 for i in range(3)], l0, xtol=1e-15)
def det3(A): return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
                     + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))
def cramer(A, b):
    d = det3(A); out = []
    for k in range(3):
        Ak = [[b[i] if j == k else A[i][j] for j in range(3)] for i in range(3)]; out.append(det3(Ak) / d)
    return out
def sub(a, b): return a.a > b.a and a.b < b.b
# camino aproximado
RT_APROX = -0.14910059717849095
def caja(ra, rb, la, lb):
    """certifica la caja ρ ∈ [ra, rb] (ra < rb); la, lb soluciones flotantes en ra, rb"""
    R = iv.mpf([ra, rb]); rm = (ra + rb) / 2; m = solf(rm, (np.array(la) + np.array(lb)) / 2)
    d = np.abs(np.array(la) - np.array(lb)) + 1e-10
    Jm = np.array([[float(1 + THf[i] * m[i]) / 2 if i == j else -rm * (1 - THf[j] * rm * m[j]) / 2 for j in range(3)] for i in range(3)])
    Y = np.linalg.inv(Jm)
    Grf = np.array([sum((1 - THf[j] * rm * m[j]) / 2 * (-m[j]) for j in range(3) if j != i) for i in range(3)])
    rad = 3 * (d + (rb - ra) * np.abs(Y @ Grf)) + 1e-12
    L = [iv.mpf([m[i] - rad[i], m[i] + rad[i]]) for i in range(3)]
    mi = [iv.mpf(x) for x in m]; RM = iv.mpf(rm)
    # forma centrada (valor medio) en ρ para evitar la dependencia: G(m,R) ⊂ G(m,ρm) + G_ρ(m,R)(R - ρm)
    Gm = [a_ + b_ * (R - RM) for a_, b_ in zip(G(mi, RM), Gr(mi, R))]; JL = J(L, R)
    K = []
    for i in range(3):
        v = iv.mpf(m[i]) - sum(iv.mpf(Y[i][k]) * Gm[k] for k in range(3))
        for j in range(3):
            c = (1 if i == j else 0) - sum(iv.mpf(Y[i][k]) * JL[k][j] for k in range(3))
            v += c * (L[j] - m[j])
        K.append(v)
    if not all(sub(K[i], L[i]) for i in range(3)): return None
    L = K  # caja más chica que contiene la solución
    dl = [-x for x in cramer(J(L, R), Gr(L, R))]
    dr = [-L[i] - R * dl[i] for i in range(3)]
    dP = -(L[0] * L[1] * L[2]) - R * (dl[0] * L[1] * L[2] + L[0] * dl[1] * L[2] + L[0] * L[1] * dl[2])
    ok = all(x.b < 0 for x in dl) and all(x.a > 0 for x in dr) and dP.a > 0
    return (L, dl, dP) if ok else None
cajas = []; r = 1.0; l_prev = np.array([-1.0, -1, -1]); w = 1e-3; rmin = RT_APROX - 2e-3
while r > rmin:
    r2 = max(r - w, rmin); l2 = solf(r2, l_prev)
    res = caja(r2, r, l2, l_prev)
    if res is None:
        w /= 2; assert w > 1e-9, ("no cierra en ρ =", r); continue
    cajas.append((r2, r, res)); r, l_prev = r2, l2; w = min(w * 1.5, 2e-3)
print("(a,b) camino certificado en ρ ∈ [%.6f, 1] con %d cajas: solución única, l_i ↓ en ρ, r_i ↑, P ↑" % (r, len(cajas)), flush=True)
# (a') pegado: en cada ρ compartido por dos cajas consecutivas, Krawczyk en la envolvente (inflada) de las dos cajas L.
#      Unicidad ahí => las soluciones de las dos cajas coinciden en ese ρ => el camino es continuo.
def krawczyk_punto(rho, L):
    R = iv.mpf(rho); m = [float(mp.mpf(x.mid)) for x in L]
    Jm = np.array([[float(1 + THf[i] * m[i]) / 2 if i == j else -rho * (1 - THf[j] * rho * m[j]) / 2 for j in range(3)] for i in range(3)])
    Y = np.linalg.inv(Jm); mi = [iv.mpf(x) for x in m]; Gm = G(mi, R); JL = J(L, R)
    for i in range(3):
        v = mi[i] - sum(iv.mpf(Y[i][k]) * Gm[k] for k in range(3))
        for j in range(3):
            v += ((1 if i == j else 0) - sum(iv.mpf(Y[i][k]) * JL[k][j] for k in range(3))) * (L[j] - mi[j])
        if not sub(v, L[i]): return False
    return True
peg = 0
for (ra1, rb1, (L1, _, _)), (ra2, rb2, (L2, _, _)) in zip(cajas, cajas[1:]):
    assert ra1 == rb2
    H = []
    for i in range(3):
        lo_, hi_ = min(L1[i].a, L2[i].a), max(L1[i].b, L2[i].b); e = (hi_ - lo_) * iv.mpf('1e-3') + iv.mpf('1e-25')
        H.append(iv.mpf([lo_ - e.b, hi_ + e.b]))
    assert krawczyk_punto(ra1, H), ("pegado falla en ρ =", ra1)
    peg += 1
print("(a') pegado: %d/%d uniones con solución única en la envolvente de las dos cajas => camino continuo" % (peg, len(cajas) - 1), flush=True)
# (c) corchete de ρ_T con las cajas que lo rodean
def Ip(i, v):  # primitiva en v = -x de log(v) f_i(-v) = log v (1 - θ v)/2
    return (v * iv.log(v) - v) / 2 - TH[i] * (v * v * iv.log(v) / 2 - v * v / 4) / 2
def Ecaja(R, L):
    rr = [-R * L[i] for i in range(3)]
    m = 1 - sum(1 - Fi(i, rr[i]) for i in range(3)) - sum(Fi(i, L[i]) for i in range(3)) + sum(Fi(i, L[i]) for i in range(3))
    m = sum(Fi(i, rr[i]) - Fi(i, L[i]) for i in range(3)) / 3
    I = sum(Ip(i, -L[i]) - Ip(i, -rr[i]) for i in range(3))
    kap = R * L[0] * L[1] * L[2]
    return I / m - iv.log(kap)
def E_en(rho):
    """encierro de l(ρ) en un ρ puntual por Krawczyk (caja degenerada en ρ) y evaluación de E"""
    lf = solf(rho, [-0.3, -0.3, -0.3]); res = caja(rho, rho, lf, lf)
    assert res is not None
    return Ecaja(iv.mpf(rho), res[0])
lo, hi = RT_APROX + 1e-3, RT_APROX - 1e-3
e1, e2 = E_en(lo), E_en(hi)
print("(c) E(ρ=%.6f) = %s ; E(ρ=%.6f) = %s" % (lo, e1, hi, e2))
assert (e1.b < 0 and e2.a > 0) or (e1.a > 0 and e2.b < 0)
print("    => ρ_T ∈ [%.6f, %.6f] ⊂ (-1, 0)" % (hi, lo))
# (d) g(1,1,1) = I_1 + I_2, porque g(-1,-1,1) = 0 (normalización). I_i = ∫_{-1}^{1} φ_i'. Partes:
#     tramo bajo con ρ ∈ [0,1] (x = l_i(ρ), P > 0, φ' < 0):  ∫_0^1 (P/l_i)(-dl_i/dρ) dρ  (negativo);
#     tramo alto con ρ ∈ [0,1] (x = r_i(ρ) ∈ [0,1], φ' > 0): ∫_0^1 (P/r_i)(dr_i/dρ) dρ   (positivo);
#     (la caja que cruza ρ = 0 entra con su parte ρ ∈ [0, ρ_b]; revisión 3, T.4)
#     el resto (bajo con ρ < 0, bloque, alto con ρ < 0) tiene φ' > 0 y se descarta (cota inferior).
cota = 0
for i in (0, 1):
    tot = iv.mpf(0)
    for (ra, rb, (L, dl, dP)) in cajas:
        if rb > 0:  # incluye la caja que cruza ρ = 0, restringida a [0, rb] (L y dl la encierran)
            ra = max(ra, 0.0); R = iv.mpf([ra, rb]); Pb = -R * L[0] * L[1] * L[2]; ri = -R * L[i]; dri = -L[i] - R * dl[i]
            tot += Pb / L[i] * (-dl[i]) * (rb - ra)
            # P/r_i = l_j l_k (evita dividir por r_i cerca de 0)
            j, k = [t for t in range(3) if t != i]
            tot += (L[j] * L[k]) * dri * (rb - ra)
    cota += tot.a
print("(d) g(1,1,1) >= %s > 0" % cota); assert cota > 0
