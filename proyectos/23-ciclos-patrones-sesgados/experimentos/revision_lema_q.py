"""Revisión del Lema Q' (LEMA_Q.md), proyecto 23. Código propio: no importa exp07/exp08/exp10.
  N  Normalización: f(t) = P(W = t) por autómata KMP (cadena de Markov) contra la serie de x^L / D(x).
  C  Cota |c(w)| > 0,415 en |w| <= 10/19: constantes exactas (Fraction) y mínimo numérico sobre TODAS las
     clases (bordes) de L <= 20, enumeradas en forma vectorizada sobre los 2^L patrones.
  R  Rouché: para cada clase de L = 19, 20, raíces de D: exactamente una en |x| < R, real, en (1, 1+2/mu);
     y la desigualdad 0,415 2^L / L > e.
  K  Constantes en L = 19, 20 (todas las clases): K >= 0,0676 2^-L, F(r) <= L^2 2^-L, max_{|x|=R} |F| <= 6,56 L 2^-L,
     eps <= 264 L^5 4^-L < 2,4e-3; cocientes finales < 1,01.
  V  Numérica directa: L = 8..14, todas las clases. a_v = P(V = v) por suma directa de la ley de W (recurrencia IIR
     + convolución FFT), contra K zeta0^{v+1}; y error real |E_v|/K contra la cota de la cadena de (v) calculada con
     las cantidades reales de cada clase (R^L F(r)^2 max|F(1/z)| / K).
"""
import math
from fractions import Fraction as Fr
import numpy as np
from scipy.signal import lfilter, fftconvolve
import mpmath as mp

OK = True


def check(c, msg):
    global OK
    print(("OK    " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


def clases(L):
    """Conjuntos de bordes (incluido L) de todos los patrones binarios de largo L, vectorizado."""
    x = np.arange(2 ** L, dtype=np.int64)
    mask = np.zeros(2 ** L, dtype=np.int64)
    for b in range(1, L):
        pre = x >> (L - b)                 # prefijo de largo b (bits altos)
        suf = x & ((1 << b) - 1)           # sufijo de largo b
        mask |= ((pre == suf).astype(np.int64) << b)
    us, idx = np.unique(mask, return_index=True)
    out = []
    for m, i in zip(us, idx):
        B = tuple(sorted([b for b in range(1, L) if (m >> b) & 1] + [L]))
        out.append((B, int(x[i])))
    return out


def Dpoly(L, B):
    """Coeficientes (orden ascendente) de D(x) = x^L + (1 - x) Ĉ(x), Ĉ = sum 2^b x^{L-b}."""
    C = np.zeros(L + 1)
    for b in B: C[L - b] += 2.0 ** b
    D = np.zeros(L + 1)
    D[L] += 1; D[:L + 1] += C; D[1:] -= C[:L]
    assert abs(C[L]) == 0
    return C, D


# ================================================================ N
print("== N: normalización de la función generatriz ==")


def ley_kmp(pat, T):
    L = len(pat)
    # autómata: estado = largo del prefijo emparejado
    def sig(s, a):
        w = pat[:s] + (a,)
        for k in range(min(len(w), L), -1, -1):
            if w[len(w) - k:] == pat[:k]: return k
        return 0
    tr = [[sig(s, a) for a in (0, 1)] for s in range(L)]
    prob = np.zeros(L); prob[0] = 1; f = np.zeros(T)
    for t in range(1, T):
        nw = np.zeros(L)
        for s in range(L):
            for a in (0, 1):
                n = tr[s][a]
                if n == L: f[t] += prob[s] / 2
                else: nw[n] += prob[s] / 2
        prob = nw
    return f


err = 0
for pat in [(1, 1, 0, 1, 1), (1, 0, 1, 0, 1, 0), (1, 1, 1, 1, 1, 1, 1), (0, 1, 1, 0, 1, 0, 0, 1), (1, 0, 0, 1, 0, 0, 1, 0)]:
    L = len(pat)
    B = tuple(b for b in range(1, L + 1) if pat[:b] == pat[L - b:])
    C, D = Dpoly(L, B)
    T = 3000
    imp = np.zeros(T); imp[L] = 1
    f_gen = lfilter([1.0], D, imp)
    f_kmp = ley_kmp(pat, T)
    err = max(err, np.max(np.abs(f_gen - f_kmp)))
    mu = sum(2 ** b for b in B)
    err = max(err, abs(np.dot(np.arange(T), f_kmp) - mu) / mu if L <= 6 else 0)
check(err < 1e-10, f"P(W = t) del autómata = coeficientes de x^L / D(x) con Ĉ = Σ 2^b x^(L−b); E W = Σ 2^b (error {err:.1e})")

# ================================================================ C
print("== C: cota |c(w)| > 0,415 ==")
rho = Fr(10, 19)
check(rho ** 2 / (1 - rho) < Fr(585, 1000), f"ρ = R/2 = 10/19 (L = 19): ρ²/(1−ρ) = {float(rho**2/(1-rho)):.6f} < 0,585 (exacto)")
r5264 = Fr(5264, 10000)
print(f"      nota: con el redondeo ρ = 0,5264 del texto, ρ²/(1−ρ) = {float(r5264**2/(1-r5264)):.6f} > 0,585; hay que usar ρ = 10/19 exacto")
check((1 - rho ** 19) / (1 + rho) > Fr(65, 100), f"a^L: (1−ρ^L)/(1+ρ) = {float((1-rho**19)/(1+rho)):.4f} > 0,65")
ws = 10 / 19 * np.exp(2j * np.pi * np.arange(4096) / 4096)
peor = (9, None, None)
peor_ap = 9; peor_ap_chico = 9
for L in range(2, 21):
    for B, x in clases(L):
        ks = [L - b for b in B]
        cw = sum(ws ** k for k in ks)
        m = np.min(np.abs(cw))
        if 1 in ks:                                  # período 1: sólo a^L
            if L >= 19: peor_ap = min(peor_ap, m)
            else: peor_ap_chico = min(peor_ap_chico, m)
        elif m < peor[0]: peor = (m, L, B)
    if L == 20: pass
print(f"      mínimo de |c| en |w| = 10/19 sobre todas las clases con período mínimo >= 2, L <= 20: {peor[0]:.4f} (L={peor[1]}, B={peor[2]})")
print(f"      mínimo para a^L: {peor_ap:.4f} en L = 19, 20 (para L < 19 baja hasta {peor_ap_chico:.4f}, irrelevante: la cota se usa con L >= 19)")
check(peor[0] > 0.415 and peor_ap > 0.65, "las cotas analíticas valen y el mínimo real queda lejos (la cota es para toda 0/1-serie 1 + Σ_{k>=2})")
# período 1 <=> B = {1..L}
ok = all((1 in [L - b for b in B]) == (B == tuple(range(1, L + 1))) for L in range(2, 17) for B, x in clases(L))
check(ok, "tener exponente 1 (borde L−1) equivale a B = {1,…,L}, es decir a^L (L <= 16)")

# ================================================================ R y K
print("== R, K: Rouché y constantes en L = 19, 20 (todas las clases) ==")


def analisis(L, B):
    C, D = Dpoly(L, B)
    P = np.polynomial.Polynomial(D)
    R = 1 + 1 / L; r = 1 / R
    mu = sum(2.0 ** b for b in B)
    roots = P.roots()
    dentro = [z for z in roots if abs(z) < R]
    # raíz real en (1, 1+2/mu) con mpmath (precisión)
    Pm = lambda x: x ** L + (1 - x) * sum(mp.mpf(2) ** b * x ** (L - b) for b in B)
    z0 = mp.findroot(Pm, (mp.mpf(1), 1 + mp.mpf(2) / mu), solver="bisect") if Pm(1 + mp.mpf(2) / mu) < 0 else None
    z0 = float(z0)
    Dp = P.deriv()
    F = lambda x: x ** L / P(x)
    K = F(1 / z0) ** 2 * z0 ** (L - 2) / (-Dp(z0))
    th = np.exp(2j * np.pi * np.arange(8192) / 8192)
    maxF_R = np.max(np.abs(F(R * th)))
    Fr_ = F(r)
    minD = np.min(np.abs(P(R * th)))
    return dict(dentro=dentro, z0=z0, mu=mu, K=K, Fr=Fr_, maxF_R=maxF_R, minD=minD, R=R, P=P)


for L in (19, 20):
    cl = clases(L)
    ok1 = ok2 = ok3 = True
    peores = dict(K=9, Fr=0, FR=0, eps=0, ratio=0, epsreal=0)
    for B, x in cl:
        A = analisis(L, B)
        d = A["dentro"]
        ok1 = ok1 and len(d) == 1 and abs(d[0].imag) < 1e-9 and 1 < d[0].real < 1 + 2 / A["mu"] and abs(d[0].real - A["z0"]) < 1e-9
        ok2 = ok2 and A["minD"] > 0
        peores["K"] = min(peores["K"], A["K"] * 2 ** L)
        peores["Fr"] = max(peores["Fr"], A["Fr"] / (L * L * 2.0 ** -L))
        peores["FR"] = max(peores["FR"], A["maxF_R"] / (L * 2.0 ** -L))
        eps = A["R"] ** L * A["Fr"] ** 2 * A["maxF_R"] / A["K"]
        peores["epsreal"] = max(peores["epsreal"], eps)
        peores["ratio"] = max(peores["ratio"], A["z0"] ** L * (1 + eps) / (1 - eps))
    print(f"      L={L}: {len(cl)} clases; min K·2^L = {peores['K']:.4f}; max F(r)/(L²2^-L) = {peores['Fr']:.4f}; "
          f"max max|F|/(L 2^-L) en |x|=R = {peores['FR']:.4f}; eps de la cadena con valores reales <= {peores['epsreal']:.2e}; "
          f"cociente final <= {peores['ratio']:.6f}")
    check(ok1 and ok2, f"L={L}: D tiene exactamente una raíz en |x| < R, real, simple, en (1, 1+2/μ); D ≠ 0 en |x| = R")
    check(peores["K"] >= 0.0676 and peores["Fr"] <= 1 and peores["FR"] <= 6.56 and peores["epsreal"] < 264 * L ** 5 * 4.0 ** -L < 2.4e-3
          and peores["ratio"] < 1.01, f"L={L}: K >= 0,0676·2^-L, F(r) <= L²2^-L, |F| <= 6,56 L 2^-L en |x|=R, eps < 264 L^5 4^-L < 2,4e-3, cociente < 1,01")

# constantes de la cadena, recomputadas
print("== cadena de constantes ==")
L = 19
c1 = 0.415 * 2 ** L / L
check(c1 > math.e, f"0,415·2^19/19 = {c1:.1f} > e")
check(math.exp(L * 2.0 ** (1 - L)) < 1.0001, f"exp(L 2^(1−L)) = {math.exp(L*2.0**(1-L)):.8f} < 1,0001 en L = 19")
check(1.001 * L <= 0.0001 * 2 ** L, "1,0001 μ + 1,001 L <= 1,0002 μ (μ >= 2^L, L = 19)")
check(math.exp(-1.0001) ** 2 / 1.0002 > 0.1352, f"e^(−2,0002)/1,0002 = {math.exp(-2.0002)/1.0002:.5f} > 0,1352")
check(((L + 1) * L * math.log(2) + 2) <= L * L, f"(L+1)L ln2 + 2 = {(L+1)*L*math.log(2)+2:.1f} <= L² = {L*L} (y la razón decrece)")
v = math.e / (0.415 * 2 ** L / L - math.e) / (L * 2.0 ** -L)
check(v <= 6.56, f"e/(0,415·2^L/L − e) = {v:.4f}·L 2^-L <= 6,56 L 2^-L en L = 19 (decrece en L)")
check(math.e * 6.56 / 0.0676 < 264, f"e·6,56/0,0676 = {math.e*6.56/0.0676:.2f} < 264")
check(264 * 19 ** 5 * 4.0 ** -19 < 2.4e-3, f"264·19^5·4^-19 = {264*19**5*4.0**-19:.3e} < 2,4e-3")
dec = [(L, (1 + 1 / L) ** 5 / 4) for L in range(3, 8)]
print("      (1+1/L)^5/4 para L = 3..7: " + ", ".join(f"{a}: {b:.3f}" for a, b in dec) + "  -> L^5 4^-L decrece desde L = 4, no desde L = 3")
e = 2.4e-3
check(1.0001 * (1 + e) / (1 - e) < 1.01, f"1,0001·(1+ε)/(1−ε) = {1.0001*(1+e)/(1-e):.5f} < 1,01")

# ================================================================ V
print("== V: P(V = v) directa, L = 8..14 ==")
for L in range(8, 15):
    peor_rel = 0; peor_cota = np.inf; ncl = 0; cocmax = 0
    for B, x in clases(L):
        A = analisis(L, B)
        C, D = Dpoly(L, B)
        mu = A["mu"]
        N = int(45 * mu) + 50 * L
        imp = np.zeros(N); imp[L] = 1
        f = lfilter([1.0], D, imp)
        tail = 1 - f.sum()
        u = fftconvolve(f, f)
        a = np.array([np.dot(f[:N], u[v:v + N]) for v in range(L + 1)])
        z0, K = A["z0"], A["K"]
        main = K * z0 ** (np.arange(L + 1) + 1)
        rel = np.max(np.abs(a / main - 1))
        cota = A["R"] ** L * A["Fr"] ** 2 * A["maxF_R"] / K
        peor_rel = max(peor_rel, rel)
        peor_cota = min(peor_cota, cota / max(rel, 1e-300))
        cocmax = max(cocmax, a.max() / a.min())
        ncl += 1
        assert abs(tail) < 1e-12
    print(f"      L={L}: {ncl} clases; max_v |a_v/(Kζ0^(v+1)) − 1| = {peor_rel:.2e}; cota de la cadena con valores reales / error real >= {peor_cota:.1f}; "
          f"264 L^5 4^-L = {264*L**5*4.0**-L:.2e}; max/min a_v = {cocmax:.6f}")
    check(peor_cota >= 1, f"L={L}: el error real queda dentro de la cota (v) evaluada en cada clase")
print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
