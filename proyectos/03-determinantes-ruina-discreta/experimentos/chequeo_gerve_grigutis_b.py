# Independent check: GG (13)/(11) rows vs s^kappa * R(pi;s) and R(pi;1) from the GP note's formulas.
import random
from fractions import Fraction as Fr
random.seed(7)
def conv(a,b):
    r=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def G(law,s): return sum(p*s**k for k,p in enumerate(law))
def F(law,t): return sum(law[:t+1]) if t>=0 else Fr(0)
bad=0
for trial in range(40):
    N=random.randint(1,4); kap=random.randint(1,3)
    X=[]
    for j in range(N):
        w=[Fr(random.randint(1,5)) for _ in range(random.randint(1,kap+3))]
        tot=sum(w); X.append([x/tot for x in w])
    Xc=lambda j: X[(j-1)%N]   # X_j, 1-based cyclic, X_0 = X_N
    for s in [Fr(1,3),Fr(-2,5),Fr(3,7),Fr(5,4)]:
        # GG row (13)
        for b in range(1,N+1):
            if b==1: pref=Fr(1); law=Xc(N)
            else:
                acc=Xc(N)
                for k in range(1,b-1): acc=conv(acc,Xc(k))
                pref=G(acc,s)/s**((b-1)*kap); law=Xc(b-1)
            for i in range(kap):
                gg=pref*sum(s**jp*F(law,jp-i) for jp in range(i,kap))
                # GP: X^GP_j = X_j - kap, m_j=-kap; coefficient of pi^{(b)}_i is from T_{b-1} (T_N for b=1)
                jj = N if b==1 else b-1
                Tc = s**(-kap)*sum(s**(r+i)*F(Xc(jj),r) for r in range(0,kap-i))  # F_{X^GP}(-kap+r)=F_X(r)
                if jj==N: prefGP=Fr(1)
                else:
                    acc=Xc(N)
                    for k in range(1,jj): acc=conv(acc,Xc(k))
                    prefGP=G(acc,s)*s**(-jj*kap)   # G of sum of jj shifted variables
                if gg != s**kap*prefGP*Tc: bad+=1
    # last row
    for b in range(1,N+1):
        law=Xc(N) if b==1 else Xc(b-1)
        for i in range(kap):
            gg=sum(law[j]*(kap-i-j) for j in range(0,min(len(law),kap-i)))
            gp=sum(F(law,r) for r in range(0,kap-i))
            if gg!=gp: bad+=1
print("discrepancias:", bad)
