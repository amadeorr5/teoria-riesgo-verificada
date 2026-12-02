"""exp09 — Perfil de la cola de D(x) = P(S_B >= x) - P(S_A >= x), A=(1/2,1/8^4), B=(1/4^3,1/8^2).
u = 8x (red entera). Para cada N se recorre u en (2^N, 2^{N+1}] y se miran D*u^2 y D*u^3. Exacto (enteros) y luego float."""
from fractions import Fraction as F
import sys; sys.path.insert(0,'.')
from diad import colas_ge
A=(F(1,2),)+(F(1,8),)*4; B=(F(1,4),)*3+(F(1,8),)*2
YM=2**15
Ca,Ea=colas_ge(A,YM,8); Cb,Eb=colas_ge(B,YM,8)
# u = 8*y integer; D(u) = P_B(8S>=u)-P_A(8S>=u)
def D(u): return Cb[u]/2**Eb - Ca[u]/2**Ea
for N in [10,12,14]:
    lo=2**N; 
    vals=[(D(u)*u**2, D(u)*u**3, u) for u in range(lo+1, 2*lo+1)]
    m2=min(vals); m3=min(vals,key=lambda t:t[1])
    print(N, "min D*u^2 =%.4f at u/2^N=%.4f"%(m2[0],m2[2]/lo), " min D*u^3/2^N... D*u^3=%.4f at u/2^N=%.5f"%(m3[1],m3[2]/lo))
    # profile on a coarse grid of phases
    print("   ", [round(D(int(lo*p))*(lo*p)**2,3) for p in [1.001,1.01,1.1,1.25,1.5,1.75,1.9,1.99,1.999,2]])
    print("   near top: ", [(u-2*lo, round(D(u)*u**2,4), round(D(u)*u**3,2)) for u in [2*lo-64,2*lo-16,2*lo-8,2*lo-4,2*lo-2,2*lo-1,2*lo]])
