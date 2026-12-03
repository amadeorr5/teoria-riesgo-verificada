# Proyecto 28 (R8). Control independiente del contraejemplo de Zenodo (doi:10.5281/zenodo.23284190, v1.1.0):
# X ~ N(0, diag(1/3,1/9)), Y ~ 3/4 N(0,S0) + 1/8 N(0,S1) + 1/8 N(0,S2) (rango uno), testigo phi(x,y) = max(|x|+|y|-1/24, 2|y|).
# (1) E phi(X) - E phi(Y) por cuadratura (mpmath) vs la cota 37/18432; (2) condición de proyecciones en una grilla de direcciones;
# (3) la condición de acoplamiento gaussiano (1.5) de Jourdain-Pagès: max tr(W R W^T) sobre correlaciones R (búsqueda aleatoria) vs tr(Sigma).
import mpmath as mp, random, math
mp.mp.dps = 25
t = mp.mpf(1)/24
phi = lambda x, y: max(abs(x)+abs(y)-t, 2*abs(y))
s1, s2 = 1/mp.sqrt(3), mp.mpf(1)/3
n = lambda z: mp.e**(-z*z/2)/mp.sqrt(2*mp.pi)
EX = 4*mp.quad(lambda a, b: phi(s1*a, s2*b)*n(a)*n(b), [0, 1, 3, 9], [0, 1, 3, 9])
EZ = 2*mp.quad(lambda z: n(z)*z, [0, mp.inf])        # E|Z| = sqrt(2/pi)
Eh = 2*mp.quad(lambda z: max(mp.mpf(4)/9*z - t, 0)*n(z), [0, t*9/4, mp.inf])
EY = mp.mpf(3)/4*Eh + mp.mpf(1)/4*mp.mpf(8)/3*EZ
print('(1) E phi(X) =', mp.nstr(EX, 12), ' E phi(Y) =', mp.nstr(EY, 12), ' brecha =', mp.nstr(EX-EY, 8), ' cota 37/18432 =', mp.nstr(mp.mpf(37)/18432, 8))
peor = 1e9
for k in range(20000):
    th = 2*math.pi*k/20000; a, b = math.cos(th), math.sin(th)
    lhs = math.sqrt(a*a/3 + b*b/9); rhs = 0.75*(4/9)*abs(a) + 0.125*(4/3)*abs(a+b) + 0.125*(4/3)*abs(a-b)
    peor = min(peor, rhs-lhs)
print('(2) min_u [sum p_i sd_i(u) - sd(u)] en grilla:', round(peor, 12), '(>= 0; 0 en las direcciones de contacto)')
W = [(1/3, 0.0), (1/6, 1/6), (1/6, -1/6)]
def best(trials=200000):
    random.seed(0); m = -1
    for _ in range(trials):
        r01, r02 = random.uniform(-1, 1), random.uniform(-1, 1)
        # R PSD: r12 libre dentro del rango factible; la traza no depende de r12 porque w1.w2 = 0
        tr = sum(W[i][0]**2 + W[i][1]**2 for i in range(3)) + 2*(r01*(W[0][0]*W[1][0]) + r02*(W[0][0]*W[2][0]))
        m = max(m, tr)
    return m
print('(3) sup tr(W R W^T) ~', round(best(), 6), ' vs tr(Sigma) = 4/9 =', round(4/9, 6), '(igualdad sólo con R = 1 1^T, y ahí W R W^T = diag(4/9,0), no domina a Sigma)')
