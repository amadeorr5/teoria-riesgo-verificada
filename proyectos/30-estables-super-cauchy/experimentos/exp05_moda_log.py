# Proyecto 30: hipótesis (M) de la Proposición 3: F~(moda de log Z) <= 1/2, es decir G(s1) <= 1/2 con s1 = argmax s g(s),
# y densidad máxima de log Z (f~max = s1 g(s1)) contra la cota 1/sigma, sigma^2 = (pi^2/6)(1/alpha^2 - 1).  [N]
import mpmath as mp
mp.mp.dps = 30
def funcs(a):
    a = mp.mpf(a); k = a/(1-a)
    A = lambda u: (mp.sin(a*u)/mp.sin(u))**(1/(1-a))*mp.sin((1-a)*u)/mp.sin(a*u)
    PTS = [mp.pi*j/32 for j in range(33)]
    def Ggp(s):
        t = s**(-k)
        I0 = mp.quad(lambda u: mp.exp(-t*A(u)), PTS)/mp.pi
        I1 = mp.quad(lambda u: A(u)*mp.exp(-t*A(u)), PTS)/mp.pi
        I2 = mp.quad(lambda u: A(u)**2*mp.exp(-t*A(u)), PTS)/mp.pi
        g = k*t/s*I1
        return I0, g, -g/s-(k**2*t/s**2)*(I1-t*I2)
    return Ggp
print(' alpha   s1 (moda log Z)   G(s1)     f~max     1/sigma')
for a in ['0.05','0.1','0.15','0.2','0.25','0.3','0.35','0.4','0.45','0.5']:
    F = funcs(a)
    h = lambda y: (lambda G, g, gp: mp.e**y*(g + mp.e**y*gp))(*F(mp.e**y))   # d/dy [e^y g(e^y)] / e^y ... signo de (s g)'
    # buscar cambio de signo de (s g)' = g + s g' en y = log s
    ys = [mp.mpf(j)/4 for j in range(-60, 41)]
    prev = None; y1 = None
    for y in ys:
        v = h(y)
        if prev is not None and prev > 0 and v <= 0: y1 = mp.findroot(h, (y-mp.mpf(1)/4, y), solver='anderson'); break
        prev = v
    s1 = mp.e**y1; G, g, gp = F(s1)
    sig = mp.sqrt(mp.pi**2/6*(1/mp.mpf(a)**2-1))
    print(f' {a:>5}   {mp.nstr(s1,8):>14}   {mp.nstr(G,6):>8}   {mp.nstr(s1*g,6):>8}   {mp.nstr(1/sig,6):>8}', flush=True)
