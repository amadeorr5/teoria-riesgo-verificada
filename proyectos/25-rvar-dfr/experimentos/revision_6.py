"""revision_6.py — revisión 6 del proyecto 25 (PRUEBA §3.10, commit 1e20e5a). Código propio.

X = g(Y), Y ~ Exp(1), a = y_alpha, b = y_beta. RVaR = (1/(beta-alpha)) int_a^b g e^{-y} dy, media = int_0^inf g e^{-y}.
Secciones: G (geométrica), P (familia rampa-meseta y generalizaciones), L (LP propios), X (forma del óptimo de exp14).
Un solo proceso.
"""
import math, random, sys
import numpy as np
import mpmath as mp
import sympy as sp
from scipy.optimize import linprog, minimize
from scipy.integrate import quad
from scipy.sparse import coo_matrix, vstack, csr_matrix

OK = []
def chk(nombre, cond, extra=""):
    OK.append(bool(cond)); print(f"[{'OK ' if cond else 'FALLA'}] {nombre} {extra}"); sys.stdout.flush()

def ya(al): return -math.log(1 - al)
def delta(al, be):
    a, b = ya(al), ya(be); return (1 - be) * (b - a) / (be - al)
def kappa(al, be): return 1 + ya(al) - delta(al, be)
def sup_dfra(al, be): return kappa(al, be) / ((1 - al) * (1 + ya(al)))
def sup_nwue(al, be): return 1 / (1 - al) - delta(al, be)

# ---------------------------------------------------------------- integrador exacto de g lineal a trozos
def integ_lineal(fun, pts, lo, hi, num=float):
    """int_lo^hi fun(y) e^{-y} dy, con fun lineal en cada tramo entre puntos consecutivos de pts.
    La recta de cada tramo se obtiene evaluando en dos puntos interiores (evita los saltos)."""
    E = mp.exp if num is mp.mpf else math.exp
    P = sorted(set([lo, hi] + [p for p in pts if lo < p < hi]))
    s = num(0)
    for u, v in zip(P[:-1], P[1:]):
        if v - u <= 0: continue
        if v - u < 1e-10:   # tramo degenerado (cruces casi coincidentes): punto medio
            s += fun((u + v) / 2) * (E(-u) - E(-v)); continue
        y1, y2 = u + (v - u) / 3, u + 2 * (v - u) / 3
        f1, f2 = fun(y1), fun(y2)
        q = (f2 - f1) / (y2 - y1); p = f1 - q * y1
        s += (E(-u) * (p + q * (u + 1)) - E(-v) * (p + q * (v + 1)))
    return s

# ---------------------------------------------------------------- familia general: psi cóncava lineal a trozos en [d, inf)
def hacer_g(d, rectas):
    """psi(y) = min_k (p_k + q_k (y - d)) para y >= d (cóncava); g(y) = max_{1<=j<=y/d} j psi(y/j), g = 0 en [0, d)."""
    def g(y):
        J = int(y / d * (1 + 1e-15)) if not isinstance(y, mp.mpf) else int(mp.floor(y / d))
        best = 0
        for j in range(1, J + 1):
            z = y / j
            v = j * min(p + q * (z - d) for p, q in rectas)
            if v > best: best = v
        return best
    return g

def quiebres(d, rectas, Y):
    J = int(Y / d) + 2
    # para cada j: rectas en y: j p + q (y - j d) = (j p - q j d) + q y ; válidas para y >= j d
    lines = []
    for j in range(1, J + 1):
        for p, q in rectas:
            lines.append((j * p - q * j * d, q))
    P = set([j * d for j in range(1, J + 1)])
    # quiebres de cada j psi(y/j): cruces de sus rectas
    for j in range(1, J + 1):
        for (p1, q1) in rectas:
            for (p2, q2) in rectas:
                if q1 != q2:
                    z = d + (p2 - p1) / (q1 - q2); P.add(j * z)
    # cruces entre todas las rectas de distintos j
    L = sorted(set(lines))
    for i in range(len(L)):
        for k in range(i + 1, len(L)):
            (A1, B1), (A2, B2) = L[i], L[k]
            if B1 != B2:
                P.add((A2 - A1) / (B1 - B2))
    return sorted(p for p in P if 0 < p < Y)

def evaluar(al, be, d, rectas, Y=60.0, num=float):
    a, b = ya(al), ya(be)
    if num is mp.mpf:
        a, b, d = mp.mpf(-mp.log(1 - mp.mpf(al))), mp.mpf(-mp.log(1 - mp.mpf(be))), mp.mpf(d)
        rectas = [(mp.mpf(p), mp.mpf(q)) for p, q in rectas]; Y = mp.mpf(Y)
    g = hacer_g(d, rectas)
    P = quiebres(d, rectas, Y)
    rv = integ_lineal(g, P, a, b, num)
    me = integ_lineal(g, P, num(0) if num is mp.mpf else 0.0, Y, num)
    # cola: g(y) <= (y/d) * max psi  (cada trozo vale <= sup psi); E[Y 1{Y>Y0}] = (Y0+1) e^{-Y0}
    pmax = max(p for p, q in rectas if q == 0) if any(q == 0 for p, q in rectas) else None
    cola = (pmax / d) * (Y + 1) * (mp.exp(-Y) if num is mp.mpf else math.exp(-Y)) if pmax is not None else 0
    be_al = (mp.mpf(be) - mp.mpf(al)) if num is mp.mpf else (be - al)
    return rv / be_al, me, cola, g


def evaluar_rapido(al, be, d, rectas, Y=32.0, n=40000):
    """Versión vectorizada para optimizar: g evaluada en una malla fina por tramos entre los saltos j*d,
    interpolación lineal y peso e^{-y} exacto en cada celda (error O(h^2) en los quiebres)."""
    a, b = ya(al), ya(be)
    J = int(Y / d) + 1
    cr = sorted(set([0.0, a, b, Y] + [j * d for j in range(1, J + 1) if j * d < Y]))
    cortes = [cr[0]]
    for x in cr[1:]:
        if x - cortes[-1] > 1e-9: cortes.append(x)
    ys_l, ys_r = [], []
    for u, v in zip(cortes[:-1], cortes[1:]):
        k = max(2, int(n * (v - u) / Y))
        z = np.linspace(u, v, k + 1)
        ys_l.append(z[:-1]); ys_r.append(z[1:])
    yl = np.concatenate(ys_l); yr = np.concatenate(ys_r)
    def G(y):
        out = np.zeros_like(y)
        for j in range(1, J + 1):
            z = y / j
            v = j * np.min(np.array([p + q * (z - d) for p, q in rectas]), axis=0)
            v = np.where(y >= j * d * (1 - 1e-14), v, 0.0)
            out = np.maximum(out, v)
        return out
    gl = G(yl); gr = G(yr - 1e-13 * (1 + yr))   # límite izquierdo en el extremo derecho de cada celda
    qd = (gr - gl) / (yr - yl); p = gl - qd * yl
    I = np.exp(-yl) * (p + qd * (yl + 1)) - np.exp(-yr) * (p + qd * (yr + 1))
    me = I.sum(); en = (yl >= a - 1e-12) & (yr <= b + 1e-12)
    return I[en].sum() / (be - al) / me

def rampa_meseta(a, c, t):
    """rectas de psi(y) = min(c + y - a, c + t) en [a, inf)."""
    return [(c, 1.0), (c + t, 0.0)]

print("=" * 78); print("G. Ley geométrica X = K(1-q)/q, P(K>=k) = q^k, q = 1-alpha; g(y) = s floor(y/a), s = alpha/(1-alpha)"); print("=" * 78)
# G1: g(y) = s*floor(y/a) reproduce la ley: P(floor(Y/a) >= k) = e^{-ka} = q^k
for al in [0.8, 0.9, 0.95, 0.99]:
    q = 1 - al; a = ya(al)
    chk(f"G1 alpha={al}: P(floor(Y/a)>=k)=q^k (k=1..5)", max(abs(math.exp(-k * a) - q ** k) for k in range(1, 6)) < 1e-14)
# G2: media exacta (sympy)
qs, ks = sp.symbols('q k', positive=True)
EK = sp.summation(qs ** ks, (ks, 1, sp.oo))
chk("G2 E K = q/(1-q) y E X = 1 (sympy)", sp.simplify(sp.Piecewise((qs/(1-qs), True)) - sp.simplify(EK.args[0][0] if isinstance(EK, sp.Piecewise) else EK)) == 0
    and sp.simplify((qs / (1 - qs)) * (1 - qs) / qs - 1) == 0)
# G3: NWU — floor superaditivo y F̄(x+y) >= F̄(x)F̄(y) en la escala de K
random.seed(1)
mn = min(math.floor(u + v) - math.floor(u) - math.floor(v) for u, v in ((random.uniform(0, 20), random.uniform(0, 20)) for _ in range(200000)))
chk("G3 floor(u+v) - floor(u) - floor(v) >= 0 (2e5 pares) => g superaditiva => NWU", mn >= 0, f"min={mn}")
for q in [0.2, 0.1, 0.05]:
    Fb = lambda x: q ** (math.floor(x) + 1) if x >= 0 else 1.0
    mn = min(Fb(u + v) - Fb(u) * Fb(v) for u, v in ((random.uniform(0, 8), random.uniform(0, 8)) for _ in range(50000)))
    chk(f"G3' q={q}: F̄(x+y) >= F̄(x)F̄(y) directo", mn >= -1e-18, f"min={mn:.2e}")
# G4: no DFRA. El motivo de PRUEBA:555 ('Λ(x)/x -> inf en 0+') NO distingue: la ley extrema DFRA también tiene átomo en 0.
al = 0.9; a = ya(al); s = al / (1 - al)
# extremo DFRA: alpha δ0 + (1-alpha) ley de (a+E)/((1-alpha)(1+a)); su Λ en 0+:
Lam0_dfra = -math.log(1 - al)
chk("G4a la ley extrema DFRA (Teorema 4) también tiene Λ(0+) = y_alpha > 0, así que Λ(x)/x -> inf en 0+ (no sirve como motivo)", Lam0_dfra > 0, f"Λ(0+)={Lam0_dfra:.4f}")
# motivo correcto: g(y)/y decrece en [a,2a) (Lema A), o Λ salta hacia arriba en x = s (de a a 2a)
gy = lambda y: s * math.floor(y / a)
chk("G4b motivo correcto: g(y)/y no es monótona (vale s/a en a y s/(2a-) en 2a-)", gy(a * 1.0000001) / (a * 1.0000001) > gy(2 * a * 0.9999999) / (2 * a * 0.9999999))
Fbar = lambda x: (1 - al) ** (math.floor(x / s) + 1)
chk("G4c Λ salta de a a 2a en x = s (salto hacia arriba, prohibido en DFRA según §3.7)", abs(-math.log(Fbar(s * 0.999999)) - a) < 1e-12 and abs(-math.log(Fbar(s)) - 2 * a) < 1e-12)
# G5: RVaR = s si b <= 2a ; tabla
print("\n(alpha,beta) | b/a | sup_DFRA | RVaR geom | sup_NWUE | delta | (1-a)(1+ya)")
tabla = {(0.8, 0.9): (3.6718, 4, 4.3069), (0.9, 0.95): (7.9012, 9, 9.3069), (0.95, 0.99): (17.9861, 19, 19.5976), (0.99, 0.999): (95.4356, 99, 99.7442)}
for (al, be), (dfra_t, geo_t, nwue_t) in tabla.items():
    a, b = ya(al), ya(be); s = al / (1 - al)
    rv = quad(lambda y: s * math.floor(y / a) * math.exp(-y), a, b, points=[2 * a] if 2 * a < b else None, epsabs=1e-13)[0] / (be - al)
    me = sum(s * k * (math.exp(-k * a) - math.exp(-(k + 1) * a)) for k in range(1, 4000))
    print(f"({al},{be}) | {b/a:.4f} | {sup_dfra(al,be):.4f} | {rv:.6f} | {sup_nwue(al,be):.4f} | {delta(al,be):.5f} | {(1-al)*(1+a):.5f}")
    chk(f"G5 ({al},{be}): b<=2a, media=1, RVaR=alpha/(1-alpha), cifras de la tabla",
        b <= 2 * a and abs(me - 1) < 1e-10 and abs(rv - s) < 1e-9 and abs(sup_dfra(al, be) - dfra_t) < 6e-5 and abs(sup_nwue(al, be) - nwue_t) < 6e-5 and geo_t == round(s))
    chk(f"G5' ({al},{be}): DFRA < geom <= NWUE y delta > (1-alpha)(1+y_alpha)", sup_dfra(al, be) < s <= sup_nwue(al, be) and delta(al, be) > (1 - al) * (1 + a))
# G6: equivalencia algebraica s > sup_DFRA <=> delta > (1-al)(1+a)
A, D = sp.symbols('A D', positive=True); al_ = sp.symbols('alpha', positive=True)
expr = sp.simplify(al_ / (1 - al_) - (1 + A - D) / ((1 - al_) * (1 + A)))
chk("G6 alpha/(1-alpha) - sup_DFRA = (D - (1-alpha)(1+A)) / ((1-alpha)(1+A)) (sympy)", sp.simplify(expr - (D - (1 - al_) * (1 + A)) / ((1 - al_) * (1 + A))) == 0)
# G7: geom <= NWUE siempre (delta < 1), y la condición delta > (1-al)(1+a) implica b < 2a (en b = 2a falla siempre)
viol = 0; impl = 0
for al in np.linspace(0.01, 0.995, 120):
    a = ya(al)
    bes = 1 - np.exp(-np.linspace(a * 1.0001, 6 * a + 3, 400))
    ds = np.array([delta(al, be) for be in bes])
    viol += np.sum(ds >= 1) + np.sum(np.diff(ds) > 1e-15)
    cond = ds > (1 - al) * (1 + a)
    impl += np.sum(cond & (-np.log(1 - bes) >= 2 * a))
chk("G7a delta < 1 y delta estrictamente decreciente en beta (120 x 400 puntos) => geom <= sup_NWUE", viol == 0)
chk("G7b delta > (1-alpha)(1+y_alpha) nunca ocurre con b >= 2a (la hipótesis b<=2a de C1 es redundante)", impl == 0)
x = sp.symbols('x', positive=True)  # en b = 2a: delta = (1-alpha) a / alpha; condición <=> a(1-alpha) > alpha <=> -ln q > (1-q)/q, falso
qq = sp.symbols('q', positive=True)
f = -sp.log(qq) - (1 - qq) / qq   # < 0 en (0,1): f(1) = 0, f' = -1/q + 1/q^2 > 0
chk("G7c en b=2a: delta - (1-alpha)(1+a) = (1-alpha)(a/alpha - 1 - a) < 0 (f(q)=-ln q-(1-q)/q <0, f(1)=0, f'>0)",
    sp.simplify(sp.diff(f, qq) - (1 - qq) / qq ** 2) == 0 and f.subs(qq, 1) == 0)
# G8: convención. Sin átomo en 0 (P(X>0)=1) y con densidad: g_eps = s floor(y/a) + eps y es superaditiva (suma de superaditiva y lineal), sin átomo en 0.
for al, be in [(0.9, 0.95), (0.8, 0.9)]:
    a, b = ya(al), ya(be); s = al / (1 - al)
    for eps in [1e-2, 1e-4]:
        rv = (quad(lambda y: (s * math.floor(y / a) + eps * y) * math.exp(-y), a, b, epsabs=1e-13)[0]) / (be - al)
        val = rv / (1 + eps)
        print(f"   ({al},{be}) eps={eps}: RVaR/media de s*floor(y/a)+eps*y = {val:.6f}")
    chk(f"G8 ({al},{be}): sin átomo en 0 el valor s se aproxima (eps->0)", abs(val - s) < 1e-3)
# con densidad: familia c=0 (continua) + eps y, t chico
for al, be in [(0.9, 0.95)]:
    a = ya(al); s = al / (1 - al)
    for t in [1e-2, 1e-3]:
        eps = 1e-6 * t   # eps chico relativo a la escala de g (media ~ t/9)
        rv, me, cola, g = evaluar(al, be, a, rampa_meseta(a, 0.0, t) , Y=60.0)
        # sumar eps*y: RVaR y media de eps*Y
        b = ya(be)
        rv_e = eps * (math.exp(-a) * (1 + a) - math.exp(-b) * (1 + b)) / (be - al)
        val = (rv + rv_e) / (me + eps)
        print(f"   densidad: c=0, t={t}, eps={eps}: g continua y estrictamente creciente, RVaR/media = {val:.6f}")
    chk("G8' con densidad (g continua, estrictamente creciente, pendiente >= eps) también se aproxima a 9", abs(val - s) < 1.5e-2)

print("\n" + "=" * 78); print("P. Familia rampa-meseta"); print("=" * 78)
# P1: superaditividad. Prueba: psi cóncava => j psi(y/j) = max sobre particiones en j trozos >= a (Jensen); unir particiones.
# chequeo numérico al azar con los parámetros reportados
al, be = 0.9, 0.99; a = ya(al)
c0, t0 = 1.06177103, 1.31986643
g = hacer_g(a, rampa_meseta(a, c0, t0))
random.seed(7)
mn = min(g(u + v) - g(u) - g(v) for u, v in ((random.uniform(0, 25), random.uniform(0, 25)) for _ in range(100000)))
chk("P1a superaditividad al azar (1e5 pares en [0,25]^2)", mn > -1e-12, f"min={mn:.2e}")
# chequeo de que j psi(y/j) = máx sobre particiones (Jensen): particiones al azar en j trozos >= a no superan j psi(y/j)
psi = lambda z: min(c0 + z - a, c0 + t0) if z >= a else 0.0
worst = -1
for _ in range(20000):
    j = random.randint(1, 5); y = random.uniform(j * a, j * a + 10)
    w = np.random.dirichlet(np.ones(j)); extra = y - j * a; parts = a + w * extra
    worst = max(worst, sum(psi(p) for p in parts) - j * psi(y / j))
chk("P1b Jensen: ninguna partición en j trozos >= a supera j psi(y/j)", worst < 1e-12, f"max exceso={worst:.2e}")
mon = min(g(y + 1e-3) - g(y) for y in np.linspace(0, 25, 20001))
chk("P1c g no decreciente (paso 1e-3)", mon >= -1e-12)
# P2: valor a los parámetros reportados, mpmath 40 dígitos, más control con quad y con una suma de Riemann fina
mp.mp.dps = 40
rv, me, cola, _ = evaluar(al, be, a, rampa_meseta(a, c0, t0), Y=80.0, num=mp.mpf)
val = rv / me; val_lo = rv / (me + cola)
print(f"   RVaR(g) = {mp.nstr(rv, 20)}  media = {mp.nstr(me, 20)}  cola <= {mp.nstr(cola, 5)}")
print(f"   RVaR/media = {mp.nstr(val, 20)}   (con la cota de cola: >= {mp.nstr(val_lo, 20)})   sup_DFRA = {sup_dfra(al, be):.10f}")
chk("P2a 9.264640 (6 decimales) y > sup_DFRA = 9.225326", abs(float(val) - 9.264640) < 5e-7 and float(val_lo) > sup_dfra(al, be) + 0.039)
gf = hacer_g(a, rampa_meseta(a, c0, t0)); b = ya(be)
Pf = quiebres(a, rampa_meseta(a, c0, t0), 60.0)
rvq = sum(quad(lambda y: gf(y) * math.exp(-y), u, v, epsabs=1e-14)[0] for u, v in zip([a] + [p for p in Pf if a < p < b], [p for p in Pf if a < p < b] + [b])) / (be - al)
meq = sum(quad(lambda y: gf(y) * math.exp(-y), u, v, epsabs=1e-14)[0] for u, v in zip([0.0] + Pf, Pf + [60.0]))
chk("P2b control con quad por tramos", abs(rvq / meq - float(val)) < 1e-8, f"{rvq/meq:.10f}")
yy = np.linspace(0, 40, 4_000_001); mid = (yy[:-1] + yy[1:]) / 2
gv = np.array([gf(y) for y in mid[::50]])  # submuestreo para evaluar g, luego Riemann grueso como control independiente del integrador
ym = mid[::50]; dy = 50 * (yy[1] - yy[0])
rvr = np.sum(gv * np.exp(-ym) * ((ym >= a) & (ym < b))) * dy / (be - al); mer = np.sum(gv * np.exp(-ym)) * dy
chk("P2c control Riemann (paso 5e-4)", abs(rvr / mer - float(val)) < 5e-3, f"{rvr/mer:.6f}")
vr = evaluar_rapido(al, be, a, rampa_meseta(a, c0, t0))
chk("P2d evaluador rápido (usado para optimizar) vs exacto", abs(vr - float(val)) < 1e-6, f"{vr:.9f}")
# P3: re-optimizar la familia en cada par de la tabla, y los límites
def val_fam(al, be, c, t, d=None):
    a = ya(al); d = a if d is None else d
    if c < 0 or t < 0 or d <= 0: return -1e9
    return evaluar_rapido(al, be, d, [(c, 1.0), (c + t, 0.0)])
tabla_f = {(0.9, 0.99): 9.264640, (0.8, 0.96): 4.244341, (0.7, 0.9): 2.512385, (0.5, 0.75): 1.181232, (0.5, 0.9): 1.524720, (0.3, 0.7): 0.759421, (0.9, 0.999): 9.859150}
print("\n(alpha,beta) | sup_DFRA | máx familia (propio) | (c/a, t/a) | reportado")
res_fam = {}
for (al, be), rep in tabla_f.items():
    a = ya(al); best = (-1, None)
    for c0_, t0_ in [(0.5 * a, 0.5 * a), (0.3 * a, 0.8 * a), (0.9 * a, 1.5 * a), (0.6 * a, 0.2 * a)]:
        r = minimize(lambda z: -val_fam(al, be, abs(z[0]), abs(z[1])), [c0_, t0_], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-12, maxiter=1500))
        if -r.fun > best[0]: best = (-r.fun, (abs(r.x[0]) / a, abs(r.x[1]) / a))
    # rayo DFRA: c = a, t grande
    ray = val_fam(al, be, a, 40.0)
    v = max(best[0], ray); res_fam[(al, be)] = v
    print(f"({al},{be}) | {sup_dfra(al,be):.6f} | {v:.6f} | ({best[1][0]:.4f}, {best[1][1]:.4f}) rayo={ray:.6f} | {rep}")
    chk(f"P3 ({al},{be}) máximo propio de la familia coincide con el reportado", abs(v - rep) < 2e-6)
for al, be in [(0.8, 0.9), (0.9, 0.95), (0.95, 0.99)]:
    a = ya(al); best = -1
    for c0_, t0_ in [(0.5 * a, 0.5 * a), (0.5 * a, 0.05 * a), (1.5 * a, 0.1 * a)]:
        r = minimize(lambda z: -val_fam(al, be, abs(z[0]), abs(z[1])), [c0_, t0_], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-13, maxiter=1500))
        best = max(best, -r.fun)
    chk(f"P3' ({al},{be}) el máximo de la familia es la geométrica alpha/(1-alpha) (apoyo de C1)", abs(best - al / (1 - al)) < 1e-6, f"{best:.8f}")
# P4: test de C2 — familia ampliada: arranque d libre y psi con 3 tramos (rampa, segunda pendiente, meseta)
print("\nP4. Familias ampliadas (test de C2: '¿el sup es el máximo de la familia rampa-meseta?')")
def val_gen(al, be, z):
    c, t1, s2, t2, d = z
    if c < 0 or t1 < 0 or t2 < 0 or not (0 <= s2 <= 1) or d <= 0.05: return -1e9
    rect = [(c, 1.0), (c + t1, s2), (c + t1 + s2 * t2, 0.0)]  # psi = min(...) cóncava (pendientes 1 >= s2 >= 0)
    rect = [(p - q * 0, q) for p, q in rect]
    # rectas en la forma p + q (y - d): segunda recta pasa por (d + t1, c + t1) con pendiente s2
    rect = [(c, 1.0), (c + t1 - s2 * t1, s2), (c + t1 + s2 * t2, 0.0)]
    return evaluar_rapido(al, be, d, rect)
gen = {}
for al, be in [(0.9, 0.99), (0.8, 0.96), (0.7, 0.9), (0.5, 0.9)]:
    a = ya(al); best = (-1, None)
    starts = [[0.46 * a, 0.57 * a, 0.5, 0.1 * a, a], [0.46 * a, 0.3 * a, 0.5, 0.4 * a, 0.95 * a], [0.4 * a, 0.6 * a, 0.2, 0.2 * a, 1.05 * a], [a, 2 * a, 0.9, 1.0, a]]
    for st in starts:
        r = minimize(lambda z: -val_gen(al, be, z), st, method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-11, maxiter=2500, maxfev=2500))
        if -r.fun > best[0]: best = (-r.fun, r.x)
    gen[(al, be)] = best[0]
    zz = best[1]
    print(f"   ({al},{be}): máx ampliada = {best[0]:.6f}  vs familia {res_fam[(al,be)]:.6f}  (c/a={zz[0]/a:.4f}, t1/a={zz[1]/a:.4f}, s2={zz[2]:.4f}, t2/a={zz[3]/a:.4f}, d/a={zz[4]/a:.4f})")
chk("P4 la familia ampliada (d libre, psi de 3 tramos) no supera a la rampa-meseta en 4 pares (apoyo de C2, no prueba)", all(gen[k] <= res_fam[k] + 1e-6 for k in gen))

print("\n" + "=" * 78); print("L. LP propios (formulación independiente) "); print("=" * 78)
def lp_pair(al, be, N, mult=5):
    a, b = ya(al), ya(be); h = a / N; K = int(round(mult * N))
    lo = np.arange(K + 1) * h
    m = np.exp(-lo[:K]) - np.exp(-lo[:K] - h)                 # masa de la celda i
    l2 = np.clip(lo[:K], a, b); h2 = np.clip(lo[:K] + h, a, b)
    w = (np.exp(-l2) - np.exp(-h2)) / (be - al)              # peso RVaR de la celda i
    # restricciones G_i + G_j <= G_{i+j}, 1<=i<=j, i+j<=K ; monotonía
    R, C, V = [], [], []; r = 0
    for i in range(1, K // 2 + 1):
        for j in range(i, K - i + 1):
            R += [r, r, r]; C += [i, j, i + j]; V += [1.0, 1.0, -1.0]; r += 1
    for i in range(K):
        R += [r, r]; C += [i, i + 1]; V += [1.0, -1.0]; r += 1
    A = coo_matrix((V, (R, C)), shape=(r, K + 1)).tocsr()   # duplicados (i=j) se suman
    bnd = [(0, 0)] + [(0, None)] * K
    # (U): objetivo sum w_i L_{i+1}; media >= sum m_i L_i + e^{-Kh} L_K  <= 1
    cU = np.zeros(K + 1); cU[1:] = -w
    mU = np.zeros(K + 1); mU[:K] = m; mU[K] += math.exp(-K * h)
    up = -linprog(cU, A_ub=vstack([A, csr_matrix(mU)]), b_ub=np.r_[np.zeros(r), 1], bounds=bnd, method="highs").fun
    # (F): escalonada G_i en [ih,(i+1)h); se resuelve hasta K y se extiende con la envolvente superaditiva mínima
    cF = np.zeros(K + 1); cF[:K] = -w
    mF = np.zeros(K + 1); mF[:K] = m
    G = linprog(cF, A_ub=vstack([A, csr_matrix(mF)]), b_ub=np.r_[np.zeros(r), 1], bounds=bnd, method="highs").x
    M = 4 * K; Gx = np.zeros(M + 1); Gx[:K + 1] = G
    for n in range(K + 1, M + 1):
        Gx[n] = max(Gx[i] + Gx[n - i] for i in range(1, n // 2 + 1))
    # chequeo de superaditividad de la G extendida (todo par con i+j<=M) y monotonía
    sup_ok = all(Gx[i] + Gx[j] <= Gx[i + j] + 1e-9 for i in range(1, M // 2 + 1) for j in range(i, M - i + 1, max(1, (M - 2 * i) // 60))) and np.all(np.diff(Gx) >= -1e-9)
    lo2 = np.arange(M) * h
    media = float(Gx[:M] @ (np.exp(-lo2) - np.exp(-lo2 - h)))
    s_ = max(Gx[n] / n for n in range(1, M + 1)); YM = M * h
    cola = s_ / h * (YM + 1) * math.exp(-YM)
    val = float(Gx[:K] @ w)
    return up, val / (media + cola), sup_ok, G, h, K
for al, be, Ns, rep in [(0.9, 0.99, [20, 40], [(9.2443, 10.421), (9.2544, 9.825)]), (0.9, 0.95, [20], [(9.0, 10.221)]), (0.5, 0.9, [10, 20], [(1.5150, 1.645), (1.5199, 1.584)])]:
    for N, (lo_r, up_r) in zip(Ns, rep):
        up, low, sok, G, h, K = lp_pair(al, be, N, mult=5 if al == 0.9 else 12 * 0.693147 / ya(al) / 1.0)
        print(f"   ({al},{be}) N={N} K={K}: inferior (F) = {low:.6f}  superior (U) = {up:.6f}   [reportado {lo_r} / {up_r}]")
        chk(f"L ({al},{be}) N={N}: cotas propias = reportadas (a 1e-3) y extensión superaditiva", abs(low - lo_r) < 1.5e-3 and abs(up - up_r) < 1.5e-3 and sok)
        chk(f"L' ({al},{be}) N={N}: inferior <= sup_familia/DFRA/geom <= superior", low <= max(res_fam.get((al, be), 0), sup_dfra(al, be), al / (1 - al) if ya(be) <= 2 * ya(al) else 0) + 1e-6 <= up + 1e-6)

print("\n" + "=" * 78); print("X. Forma del óptimo de (F) guardado por exp14 (N=60)"); print("=" * 78)
G = np.load("exp14_G_0.9_0.99_N60.npy"); N = 60; a = ya(0.9); h = a / N
nz = np.nonzero(G > 1e-9)[0]
print(f"   primer índice no nulo = {nz[0]} (a/h = {N});  G en i=N..2N+2 (normalizado por G_N):")
seg = G[N:2 * N + 3] / G[N]
print("   " + " ".join(f"{v:.3f}" for v in seg[::4]))
dif = np.diff(G[N:2 * N + 2])
ramp = dif[dif > 1e-9]
print(f"   incrementos positivos en [a, 2a]: n={len(ramp)}, min={ramp.min():.5f}, max={ramp.max():.5f} (h={h:.5f})")
print(f"   meseta: G constante en i={N + len(ramp)}..{N + len(ramp) + int(np.sum(np.abs(dif[len(ramp):]) < 1e-9))};  G_(2N+1)/G_(2N) = {G[2*N+1]/G[2*N]:.4f}")
chk("X la solución de (F) es 0 hasta a, rampa de pendiente casi constante y meseta (forma rampa-meseta)", nz[0] == N and ramp.max() / ramp.min() < 1.05)

print("\nRESUMEN:", sum(OK), "de", len(OK), "chequeos OK" + ("  — TODO OK" if all(OK) else "  — HAY FALLAS"))
