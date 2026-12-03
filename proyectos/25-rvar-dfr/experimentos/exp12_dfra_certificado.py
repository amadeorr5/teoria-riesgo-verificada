# exp12 (2026-12-03): certificado KKT para DFRA con media 1 y E X^2 = m2 (Teorema 5 candidato).
#  psi(c) = S(c) - lam (1+c)e^{-c} -/+ 2 eta E[k_c g*],  E[k_c g*] = th0 T(c) + th1 T(max(c, c1)),  T(m) = (m^2+2m+2) e^{-m}.
#  psi' = c e^{-c} [ -1_{(ya,yb)}/(b-a) + lam +/- 2 eta g*(c) ] => psi cuasi-convexa (sup) / cuasi-concava (inf) por tramos,
#  asi que basta chequear psi en {0, y_a, y_b} (y el limite 0 en infinito).
#  sup: soporte {0, y_a}; inf: soporte {0, y_b}. Contactos en los dos puntos del soporte => (lam, eta); chequeos: eta >= 0 y signo en el tercer punto.
import numpy as np
def yq(u): return -np.log1p(-u)
def T(m): return (m * m + 2 * m + 2) * np.exp(-m)
def caso(a, b, m2, sentido):
    ya, yb = yq(a), yq(b)
    k = ((1 - a) * (1 + ya) - (1 - b) * (1 + yb)) / (b - a)
    def S(c):
        c = np.asarray(c, dtype=float)
        mid = ((1 + c) * np.exp(-c) - (1 - b) * (1 + yb)) / (b - a)
        return np.where(c <= ya, k, np.where(c < yb, mid, 0.0))
    c1 = ya if sentido == 'sup' else yb
    Ek = (1 + c1) * np.exp(-c1)
    A = T(c1) / Ek; B = T(c1) / Ek**2          # E[Y k~], E[k~^2] con k~ = k_{c1}/E k_{c1}
    p2, p1 = 2 - 2 * A + B, 2 * A - 4
    u = (-p1 + np.sqrt(p1 * p1 + 4 * p2 * (m2 - 2))) / (2 * p2)
    if u >= 1: return None                        # cota no activa (sup: Teorema 4; inf: W = 0)
    th0, th1 = 1 - u, u / Ek
    sg = 1 if sentido == 'sup' else -1           # psi = S - lam Ek(c) - sg 2eta Ekg(c)
    Ekg = lambda c: th0 * T(c) + th1 * T(np.maximum(c, c1))
    Ekc = lambda c: (1 + c) * np.exp(-c)
    # psi(0) = 0 y psi(c1) = 0:  S(c) = lam Ekc(c) + sg*e2 Ekg(c)
    M = np.array([[Ekc(0.0), sg * Ekg(0.0)], [Ekc(c1), sg * Ekg(c1)]])
    lam, e2 = np.linalg.solve(M, [float(S(0.0)), float(S(c1))])
    psi = lambda c: S(c) - lam * Ekc(c) - sg * e2 * Ekg(c)
    tercero = yb if sentido == 'sup' else ya
    val = (1 - u) * k + u * float(S(c1)) / Ek
    # chequeo fino de psi en una grilla (control de la reduccion a tres puntos)
    cs = np.linspace(0, yb + 15, 20001); ps = psi(cs)
    ext = ps.max() if sentido == 'sup' else -ps.min()
    return val, u, e2 / 2, float(sg * psi(tercero)), ext
if __name__ == '__main__':
    malos = {'sup': 0, 'inf': 0}; n = {'sup': 0, 'inf': 0}; peor = {'sup': -np.inf, 'inf': -np.inf}
    for a in np.linspace(0.02, 0.98, 25):
        for b in np.linspace(a + 0.01, 0.999, 15):
            if b >= 0.9995: continue
            for m2 in [2.01, 2.2, 2.5, 3, 4, 6, 10, 20, 50, 200]:
                for sen in ['sup', 'inf']:
                    r = caso(a, b, m2, sen)
                    if r is None: continue
                    val, u, eta, t3, ext = r
                    n[sen] += 1; peor[sen] = max(peor[sen], ext)
                    if eta < -1e-12 or t3 > 1e-12 or ext > 1e-9:
                        malos[sen] += 1
                        if malos[sen] <= 5: print(f"falla {sen}: a={a:.3f} b={b:.3f} m2={m2}: eta={eta:.3e} psi(3er)={t3:.3e} ext={ext:.2e}")
    print(f"casos con cota activa: {n}; fallas: {malos}; max violacion en grilla fina: {peor}")
    print("ejemplos:", [ (s, caso(0.9, 0.99, 4.0, s)[:3]) for s in ['sup','inf'] ])
