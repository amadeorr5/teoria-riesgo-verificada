# Proyecto 28, PRUEBA_2 §1: umbral exacto sqrt(3). Construcción por el calibre del hexágono: dado I = i, la media condicional
# del factor angular es +-(2/(sqrt3 lam)) cos psi, psi ~ U[0, pi/6]. Se chequea (a lam = sqrt3) que +-(2/3) cos psi <=_cx cos U:
# L(k) = E((2/3)cos psi - k)_+  <=  H(k) = E(|cos U| - k)_+ = (2/pi)(sqrt(1-k^2) - k arccos k), k en [0,1] (leyes simétricas).
# También D(k) = [sqrt(1-k^2) - k arccos k] - [2 sqrt(1-9k^2/4) - 3k arccos(3k/2)] en [1/sqrt3, 2/3] (forma cerrada de H - L, x pi/2).
import mpmath as mp
mp.mp.dps = 30
H = lambda k: 2/mp.pi*(mp.sqrt(1-k*k) - k*mp.acos(k))
def L(k):
    f = lambda s: max(mp.mpf(2)/3*mp.cos(s) - k, 0)
    return 6/mp.pi*mp.quad(f, [0, mp.acos(min(mp.mpf(1), 3*k/2)) if k < mp.mpf(2)/3 else 0, mp.pi/6]) if k < mp.mpf(2)/3 else mp.mpf(0)
m = min((H(mp.mpf(j)/400) - L(mp.mpf(j)/400), j/400) for j in range(0, 400))
print('min_k [H(k) - L(k)] en grilla k = j/400:', mp.nstr(m[0], 10), 'en k =', m[1], '(igualdad sólo en k = 0)')
D = lambda k: (mp.sqrt(1-k*k) - k*mp.acos(k)) - (2*mp.sqrt(1-9*k*k/4) - 3*k*mp.acos(3*k/2))
print('D(1/sqrt3) =', mp.nstr(D(1/mp.sqrt(3)), 10), ' D(2/3) =', mp.nstr(D(mp.mpf(2)/3), 10))
print('cierre (2/pi) D(k) = H - L en k = 0.6:', mp.nstr(2/mp.pi*D(mp.mpf('0.6')) - (H(mp.mpf('0.6')) - L(mp.mpf('0.6'))), 5))
# Monte Carlo de la regla de elección: P(I=i), ley de la media condicional dado I, y E[(media) w | Theta] = e(Theta)/lam
import numpy as np
rng = np.random.default_rng(2); n = 10**6; lam = np.sqrt(3)
th = rng.uniform(0, 2*np.pi, n); k = np.floor(th/(np.pi/3)).astype(int) % 6; phi = th - k*np.pi/3
cA = 2*np.sin(np.pi/3-phi)/np.sqrt(3); cB = 2*np.sin(phi)/np.sqrt(3)   # e = cA w_k + cB w_{k+1}
gauge = cA + cB; pick = rng.random(n) < cA/gauge
kk = np.where(pick, k, (k+1) % 6); I = kk % 3; S = np.where(kk < 3, 1, -1)
mean = S*gauge/lam
print('P(I=i):', np.bincount(I)/n)
for i in range(3):
    mi = np.abs(mean[I == i])
    print(f'I={i}: E|m| = {mi.mean():.5f} (2/pi = {2/np.pi:.5f}), signo + {np.mean(S[I==i] > 0):.4f}, rango [{mi.min():.4f}, {mi.max():.4f}]')
