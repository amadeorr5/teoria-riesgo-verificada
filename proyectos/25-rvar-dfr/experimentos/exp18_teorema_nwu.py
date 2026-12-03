"""exp18: controles del Teorema 8 (§3.11): sup_NWU RVaR = alpha/(1-alpha) si y sólo si
beta - alpha <= alpha^2 (1-alpha)/(2-alpha).

(1) H(x) >= H_F(x) y H_F >= 0 en (0, b-a] cuando vale la condición (mpmath, red fina), y min H < 0 cuando no.
(2) Certificado dual: C(t) = V e^{-t} - W(t) + Phi(t), calculado directamente desde la medida de tuplas
    (suma sobre k, probabilidades de Z truncada), en una red de t en (0, 6a]: C >= 0 y C = 0 en t >= 2a.
(3) Perturbación: g_t = k + min(y - ka, kt) en el bloque k; RVaR - alpha/(1-alpha) ~ (t^2/2) Delta / ((q-r) M0),
    Delta = (q-r)(1+q)/(1-q)^2 - q, contra el cociente exacto (integración por tramos) para t chico.
"""
import mpmath as mp
mp.mp.dps = 40

def umbral(al):
    return al + al ** 2 * (1 - al) / (2 - al)

def H(x, q, r, a):
    s = mp.mpf(0); k = 2
    while k * x < a:
        s += k * q ** (k - 1) * (mp.e ** (-k * x) - q); k += 1
    W = max(q * mp.e ** (-x) - r, 0) / (q - r)
    return (1 - q) * s - (1 - q) * q - W + (1 - q) * mp.e ** (-x)

def HF(x, q, r):
    u = mp.e ** (-x)
    return (1 - q) * u / (1 - q * u) ** 2 - q / (1 - q) - (q * u - r) / (q - r)

def C(t, q, r, a, b):
    V = (1 - q) / q
    W = (mp.e ** (-max(t, a)) - r) / (q - r) if t < b else mp.mpf(0)
    Phi = mp.mpf(0); k = 2
    while True:
        w = (1 - q) ** 2 * q ** (k - 1)
        if w < mp.mpf(10) ** -35: break
        # P(s_k >= t), s_k = a + Z/k ;  P(k s_k >= t) = P(ka + Z >= t), Z ~ Exp(1) | Z < a
        Pz = lambda z: mp.mpf(1) if z <= 0 else (max(mp.e ** (-z) - q, 0) / (1 - q))
        Phi += w * (k * Pz(k * (t - a)) - Pz(t - k * a))
        k += 1
    return V * mp.e ** (-t) - W + Phi

def cociente_perturbado(q, r, a, b, t):
    # N y M exactos para g = k + min(y - ka, k t) en [ka, (k+1)a)
    N = q * ((1 - mp.e ** (-t)) - t * mp.e ** (-(b - a))) + (q - r)        # bloque 1, b <= 2a, t <= b-a
    M = mp.mpf(0); k = 1
    while q ** k > mp.mpf(10) ** -35:
        I = (1 - mp.e ** (-k * t)) - k * t * q if k * t <= a else 1 - (1 + a) * q
        M += q ** k * (k * (1 - q) + I)
        k += 1
    return N / ((q - r) * M)

if __name__ == "__main__":
  import sys
  if "solo3" not in sys.argv:
    print("(1)-(2) condicion, min H en (0,b-a], min H_F, min C en (0,6a]")
    for al, be in [(0.9, 0.95), (0.9, 0.97), (0.9, 0.9736), (0.9, 0.9737), (0.9, 0.98), (0.8, 0.9), (0.8, 0.9066), (0.8, 0.9067),
                   (0.95, 0.99), (0.99, 0.999), (0.75, 0.86), (0.75, 0.9), (0.5, 0.6), (0.5, 0.62)]:
        al, be = mp.mpf(al), mp.mpf(be)
        q, r = 1 - al, 1 - be
        a, b = -mp.log(q), -mp.log(r)
        cond = be <= umbral(al)
        xs = [(b - a) * mp.mpf(i) / 4000 for i in range(1, 4001)]
        hmin = min(H(x, q, r, a) for x in xs)
        hfmin = min(HF(x, q, r) for x in xs)
        dif = min(H(x, q, r, a) - HF(x, q, r) for x in xs[::40])
        ts = [6 * a * mp.mpf(i) / 1200 for i in range(1, 1201)]
        cmin = min(C(t, q, r, a, b) for t in ts)
        cmax2 = max(abs(C(t, q, r, a, b)) for t in ts if t >= 2 * a)
        print(f"  ({float(al)},{float(be)}) umbral={float(umbral(al)):.6f} cond={cond}  minH={mp.nstr(hmin, 5)}  minH_F={mp.nstr(hfmin, 5)}  min(H-H_F)={mp.nstr(dif, 3)}  minC={mp.nstr(cmin, 5)}  max|C| en t>=2a={mp.nstr(cmax2, 3)}")
  if True:
    print("(3) perturbacion, beta > umbral")
    for al, be in [(0.9, 0.98), (0.75, 0.9), (0.9, 0.975)]:
        al, be = mp.mpf(al), mp.mpf(be)
        q, r = 1 - al, 1 - be
        a, b = -mp.log(q), -mp.log(r)
        R0 = al / (1 - al); M0 = q / (1 - q)
        Delta = (q - r) * (1 + q) / (1 - q) ** 2 - q
        for t in (mp.mpf('0.01'), mp.mpf('0.001')):
            R = cociente_perturbado(q, r, a, b, t)
            print(f"  ({float(al)},{float(be)}) t={float(t)}: R-R0={mp.nstr(R - R0, 6)}  prediccion (t^2/2)Delta/((q-r)M0)={mp.nstr(t**2/2*Delta/((q-r)*M0), 6)}")
