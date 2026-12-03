"""exp00: busqueda de parametros racionales (sigma=(1,2), a=1, S en 3 atomos, S~ en 2 con los mismos extremos)."""
from fractions import Fraction as F
from math import isqrt
import sympy as sp
def issq(fr):
    if fr<0: return None
    n,d=fr.numerator,fr.denominator
    a,b=isqrt(n),isqrt(d)
    return F(a,b) if a*a==n and b*b==d else None
seen=set(); res=[]
# a=1: s=u^2+u (h2 = u, h1 = u^2)
for um in [F(k,1) for k in range(1,6)]:
  m=um*um+um
  for uM in [F(k,1) for k in range(int(um)+2,16)]:
    M=uM*uM+uM
    for den in range(1,40):
      for num in range(int(um*den)+1, int(m*den)):
        vm=F(num,den)
        at=vm*vm/(m-vm)
        if at>=3: continue
        sq=issq(at*at+4*at*M)
        if sq is None: continue
        vM=(-at+sq)/2
        key=(m,M,at)
        if key in seen: continue
        seen.add(key)
        # y: integer u between
        for uy in range(int(um)+1,int(uM)):
          uy=F(uy); y=uy*uy+uy
          # unknowns pm,py,pM ; q=(mu-m)/(M-m), mu = pm m+py y+pM M
          pm,py,pM=sp.symbols('pm py pM')
          mu=pm*m+py*y+pM*M; q=(mu-m)/(M-m)
          eqs=[pm+py+pM-1, pm*um+py*uy+pM*uM-((1-q)*vm+q*vM)]
          sol=sp.solve(eqs,[pm,pM],dict=True)[0]
          # free py in (0,1): find range positive
          for pyv in [F(k,20) for k in range(1,20)]:
            vals=[sp.Rational(sol[pm].subs(py,pyv)), sp.Rational(pyv), sp.Rational(sol[pM].subs(py,pyv))]
            if all(v>0 for v in vals):
              res.append((str(m),str(y),str(M),str(at),[str(v) for v in vals],str(vm),str(vM)))
              break
for r in res[:30]: print(r)
print(len(res))
