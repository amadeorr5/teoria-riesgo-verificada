"""exp03: teorema de la envolvente. m(x,k) = min_t tasa(t; x, k) con t = phi(x).
dm/dx = d tasa/dx |_{t=phi}, dm/dk = d tasa/dk |_{t=phi}. Se factorizan los numeradores y se
miran los signos de los coeficientes (todas las variables positivas)."""
import sympy as sp
d0, di, k, x, t = sp.symbols('delta0 delta_i k x t', positive=True)
D = d0*t + d0*x + 2*t*x
pi = d0*x/D; pj = d0*t/D
rate = -di*(t*pi**2 - k*x*pj**2) + sp.Rational(1, 2)*di**2*(pi - k*pj)**2   # (sigma = 1)
phi = ((d0 + 2*di)*x**2 + (1 + k)*d0*di*x) / (2*x**2 + ((1 + 2*k)*d0 + 2*k*di)*x + k*(1 + k)*d0*di)
def analiza(expr, nombre):
    e = sp.factor(sp.together(expr.subs(t, phi)))
    n, dd = sp.fraction(e)
    print('==', nombre)
    print('  denominador:', sp.factor(dd))
    nf = sp.factor_list(n)
    print('  numerador, factores:')
    for f, m in [(nf[0], 1)] + nf[1]:
        P = sp.Poly(f, d0, di, k, x) if f.free_symbols else None
        if P is None: print('    const', f); continue
        cs = P.coeffs()
        print('    grado', P.total_degree(), ' #coef', len(cs), ' signos:', '+' if all(c > 0 for c in cs) else ('-' if all(c < 0 for c in cs) else 'MIXTOS'), ' :', f if len(cs) < 12 else '')
    return e
mx = analiza(sp.diff(rate, x), 'dm/dx')
mk = analiza(sp.diff(rate, k), 'dm/dk')
mval = analiza(rate, 'm (valor)')
print('\nExpresiones completas:')
print('m   =', mval)
print('m_x =', mx)
print('m_k =', mk)
# control: derivar m cerrada directamente
print('m_x coincide con d/dx de m cerrada:', sp.simplify(sp.diff(mval, x) - mx) == 0)
print('m_k coincide con d/dk de m cerrada:', sp.simplify(sp.diff(mval, k) - mk) == 0)
