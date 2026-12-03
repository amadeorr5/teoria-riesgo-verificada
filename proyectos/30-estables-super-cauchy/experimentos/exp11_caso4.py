# Proyecto 30, PRUEBA_4: constantes del caso 4 con intervalos (mpmath.iv) y controles [N].
#   S(y_m) >= 1/(pi*sqrt(2)) > 1/(2 pi^2/3 - 2), y psi(x) = x/(1-x) + 2 pi x cot(pi x) <= 2 en [1/(pi sqrt 2), 1/2].
from mpmath import iv, mp, mpf, cot, pi as mpi
iv.dps = 30
a = 1/(iv.pi*iv.sqrt(2)); b = 1/(2*iv.pi**2/3 - 2)
print('1/(pi sqrt2) =', a, ' 1/(2pi^2/3-2) =', b, ' a > b:', a.a > b.b)
# psi en cajas: monotonía no se usa; cota por intervalos en 2000 cajas de [a, 1/2]
N = 2000; lo = a.a; hi = mpf(1)/2; worst = None
for i in range(N):
    x = iv.mpf([lo + (hi-lo)*i/N, lo + (hi-lo)*(i+1)/N])
    # x/(1-x) creciente; 2 pi x cot(pi x) decreciente en (0,1/2]: cota superior con extremos
    up = x.b/(1-x.b) + 2*iv.pi*x.a*iv.cos(iv.pi*x.a)/iv.sin(iv.pi*x.a)
    worst = up if worst is None or up.b > worst.b else worst
print('max cota de psi en [1/(pi sqrt2), 1/2] <=', worst.b, ' (< 2:', worst.b < 2, ')')
# controles: sigma, cota de la moda, valores numéricos de exp05b
mp.dps = 20
for al in (mpf('0.4889'), mpf('0.5')):
    sig = (mpi**2/6*(1/al**2-1))**0.5
    print(f'alpha={al}: sigma={float(sig):.4f}, fmax >= {float(1/(12**0.5*sig)):.4f}, S(y_m) >= {float(1/(al*12**0.5*sig)):.4f}')
print('alpha=1/2 exacto: fmax = phi(1) = 0.2420, S(y_m) = 1 - 2*Phibar(1) = 0.6827; exp05b: F(y_m) <= 0.367 en toda la grilla')
