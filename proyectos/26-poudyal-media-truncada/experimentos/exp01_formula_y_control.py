# Proyecto 26 (R29). Conjetura 1 de Poudyal (Risks 12(3):45, 2024; arXiv:2401.14593, ec. (gTt1)).
# (1) La fórmula del paper (con A1,A2,B1,B2,u_l,v_i,z_r) coincide con la media de la mezcla de uniformes por trozos.
# (2) Monotonía en theta para Exp(theta) (la del paper) y otras familias MLR, en casos al azar y en los dos de la Figura 1.
# (3) Familia no MLR (lognormal con sigma variable, mu fijo): buscar ventanas donde g no es monótona.
import math, random
from bisect import bisect_left

def g_paper(F, c, t, T, th):
    # c = (c_0,...,c_m); c_{l-1} < t <= c_l <= c_r < T <= c_{r+1}
    l = bisect_left(c, t)            # c[l-1] < t <= c[l]
    r = bisect_left(c, T) - 1        # c[r] < T <= c[r+1]
    p = lambda i: F(c[i], th)
    P = lambda i: p(i) - p(i-1)
    A1 = (c[l]-t)/(c[l]-c[l-1]); B1 = (t-c[l-1])/(c[l]-c[l-1])
    A2 = (c[r+1]-T)/(c[r+1]-c[r]); B2 = (T-c[r])/(c[r+1]-c[r])
    ul = (c[l]**2-t**2)/(2*(c[l]-c[l-1])); zr = (T**2-c[r]**2)/(2*(c[r+1]-c[r]))
    N = ul*P(l) + sum((c[i]+c[i-1])/2*P(i) for i in range(l+1, r+1)) + zr*P(r+1)
    H = A2*p(r) + B2*p(r+1) - A1*p(l-1) - B1*p(l)
    return N/H

def g_mezcla(F, c, t, T, th):
    W = M = 0.0
    for i in range(1, len(c)):
        lo, hi = max(c[i-1], t), min(c[i], T)
        if hi <= lo: continue
        w = (hi-lo)/(c[i]-c[i-1])*(F(c[i], th)-F(c[i-1], th))
        W += w; M += w*(lo+hi)/2
    return M/W

Fexp = lambda x, th: 1-math.exp(-x/th) if x > 0 else 0.0
Fpar = lambda x, th: 1-x**(-1/th) if x > 1 else 0.0          # Pareto I, x0 = 1, alfa = 1/theta
Fwei = lambda x, th: 1-math.exp(-(x/th)**1.7) if x > 0 else 0.0  # Weibull de escala (MLR en escala? no en general) -> se reporta aparte
Fgam = None
def Phi(z): return 0.5*(1+math.erf(z/math.sqrt(2)))
Fnor = lambda x, th: Phi(x-th)                                   # normal de posición: MLR
Flgn = lambda x, th: Phi(math.log(x)/th) if x > 0 else 0.0       # lognormal mu=0, sigma=theta: NO MLR

random.seed(1)
maxdif = 0.0
for _ in range(2000):
    m = random.randint(2, 8); c = sorted([0.0] + [random.uniform(0.01, 10) for _ in range(m)])
    t = random.uniform(c[0]+1e-6, c[-1]); T = random.uniform(t, c[-1])
    if T - t < 1e-3: continue
    if any(c[i-1] <= t and T <= c[i] for i in range(1, len(c))): continue   # la fórmula del paper excluye ventanas en un solo grupo
    th = random.uniform(0.2, 8)
    try: maxdif = max(maxdif, abs(g_paper(Fexp, c, t, T, th) - g_mezcla(Fexp, c, t, T, th)))
    except ZeroDivisionError: pass
print('(1) max |g_paper - g_mezcla| (exponencial, ventanas en >= 2 grupos):', maxdif)

def control(nombre, F, lo, hi_th, n=4000, seed=2):
    random.seed(seed); tot = bad = 0; peor = 0.0
    for _ in range(n):
        m = random.randint(2, 8); c = sorted([lo] + [lo+random.uniform(0.01, 10) for _ in range(m)])
        t = random.uniform(c[0], c[-1]); T = random.uniform(t, c[-1])
        if T - t < 1e-3: continue
        if any(c[i-1] <= t and T <= c[i] for i in range(1, len(c))): continue   # un solo grupo: g constante
        a, b = sorted(random.uniform(hi_th[0], hi_th[1]) for _ in range(2))
        if b - a < 1e-3: continue
        try: g0, g1 = g_mezcla(F, c, t, T, a), g_mezcla(F, c, t, T, b)
        except ZeroDivisionError: continue
        if not (math.isfinite(g0) and math.isfinite(g1)): continue
        tot += 1
        if g1 <= g0: bad += 1; peor = min(peor, g1-g0)
    print(f'(2) {nombre}: casos {tot}, violaciones {bad}, peor g(b)-g(a) = {peor:.3g}')

control('Exp(theta)', Fexp, 0.0, (0.05, 8))
control('Pareto I, theta = 1/alfa', Fpar, 1.0, (0.05, 8))
control('Normal(theta,1)', Fnor, -5.0, (-5, 5))

for (th, t, T, c) in [(10, 2, 12, (0, 5, 10, 15, 20, 25)), (0.2, .05, .45, (0, .1, .2, .3, .4, .5))]:
    xs = [th*k/50 for k in range(1, 400)]
    gs = [g_paper(Fexp, list(c), t, T, x) for x in xs]
    print('(2) Figura 1, ventana', (t, T), 'monótona en la grilla:', all(gs[i] < gs[i+1] for i in range(len(gs)-1)),
          ' límites aprox.', round(gs[0], 4), round(gs[-1], 4), ' (t+T)/2 =', (t+T)/2)

# (3) familia no MLR: lognormal con sigma = theta
random.seed(3); ej = None; nv = 0
for _ in range(20000):
    m = random.randint(2, 5); c = sorted([0.0] + [random.uniform(0.05, 6) for _ in range(m)])
    t = random.uniform(c[0], c[-1]); T = random.uniform(t, c[-1])
    if any(c[i-1] <= t and T <= c[i] for i in range(1, len(c))): continue
    ths = [0.1*k for k in range(1, 61)]
    try: gs = [g_mezcla(Flgn, c, t, T, x) for x in ths]
    except ZeroDivisionError: continue
    d = [gs[i+1]-gs[i] for i in range(len(gs)-1)]
    if min(d) < -1e-6 and max(d) > 1e-6:
        nv += 1
        if ej is None: ej = (c, t, T, [round(gs[i], 4) for i in (0, 9, 19, 39, 59)])
print('(3) lognormal(0, theta): ventanas con g no monótona en theta en [0.1, 6]:', nv, 'de 20000; ejemplo:', ej)
