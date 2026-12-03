"""exp06: H = G/(m b) = c s + λ² − λ x s/r, con x = k−1 fijo y λ ∈ (0, x].
Derivada exacta (ODE a' = −m, b' = m, m' = m(x−λ)/λ):
  H' = −2λ s − c(1 + s δ) + 2λ − x s/r + λ x (r+s)/r²,   δ = (x−λ)/λ.
(1) chequeo de la fórmula contra diferencias finitas; (2) signo de H' en una grilla densa
(x ≤ 300, 600 valores de λ por x); (3) extremo λ = x = n: 1/4 > m²(1−θ_n)(1−θ_n+2n) y θ_n."""
from mpmath import mp, mpf, gammainc, exp, log, loggamma, diff, pi, sqrt
mp.dps = 40

def rs(l, x):
    m = exp(-l + x * log(l) - loggamma(x + 1))
    a = gammainc(x + 1, l, mp.inf, regularized=True); b = gammainc(x + 1, 0, l, regularized=True)
    return b / m, a / m, a, b, m

def H(l, x):
    r, s, *_ = rs(l, x); c = x * (x + 1) - l * l
    return c * s + l * l - l * x * s / r

def Hp(l, x):
    r, s, *_ = rs(l, x); c = x * (x + 1) - l * l; d = (x - l) / l
    return -2 * l * s - c * (1 + s * d) + 2 * l - x * s / r + l * x * (r + s) / r ** 2

def _main():
  pass
if __name__ == "__main__":
  err = max(abs(Hp(mpf(l), x) - diff(lambda u: H(u, x), mpf(l))) / abs(Hp(mpf(l), x)) for x in [1, 3, 10, 40] for l in [x * 0.3, x * 0.7, x * 0.99])
  print("error relativo fórmula de H' vs diferencias finitas:", mp.nstr(err, 3))
  peor = (mpf(-10) ** 9, None); malos = 0; n = 0
  for x in list(range(1, 60)) + list(range(60, 301, 7)):
      for i in range(1, 601):
          l = mpf(x) * i / 600
          v = Hp(l, x); n += 1
          if v >= 0: malos += 1
          q = v / (l * H(l, x) if H(l, x) != 0 else 1)
          if q > peor[0]: peor = (q, (x, float(l)))
  print(f"H' >= 0 en {malos} de {n} puntos; máximo de H'/(λH) = {mp.nstr(peor[0], 5)} en (x, λ) = {peor[1]}")
  # extremo
  for n_ in [1, 2, 3, 5, 10, 100, 1000]:
      r, s, a, b, m = rs(mpf(n_), n_)
      th = 1 - (a - mpf(1) / 2) / m
      print(f"n={n_}: θ_n={mp.nstr(th, 8)}; 1/4 − m²(1−θ)(1−θ+2n) = {mp.nstr(mpf(1)/4 - m**2*(1-th)*(1-th+2*n_), 6)}; cota Stirling m²≤1/(2πn): {m**2 <= 1/(2*pi*n_)}")
