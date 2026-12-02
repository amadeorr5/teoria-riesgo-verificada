"""exp14 — Núcleo: variación de G, G1, G2 dentro de bloques diádicos y G justo arriba de 2^j.
Hallazgos: min_{(2^{j-1},2^j]} G_k = G_k(2^j) (mínimo en el extremo derecho) para G, G1, G2 en j<=16;
G1(t)=0 para t<=6 y G2(1)=3; G(2^j+r) para r<=4 es de tercer orden (acoplamiento k=1/k=2 de banderas)."""
from fractions import Fraction as F
import sys; sys.path.insert(0,'.')
from diad import colas_ge
UMAX=2**16
def cola(ws):
    th=tuple(F(w,8) for w in ws); return colas_ge(th, UMAX//8+1, 8)
C={ws:cola(ws) for ws in [(2,2,1),(2,2,2),(1,1,1),(4,1,1),(2,1),(2,2),(1,1),(4,1),(2,),(1,),(4,),(4,1,1,1),(2,2,2,1)]}
def f(ws,u): A,E=C[ws]; return A[u]/2**E
def G(u): return f((2,2,2,1),u)-f((4,1,1,1),u)
def G1(u): return 6*f((2,2,1),u)+f((2,2,2),u)-4*f((1,1,1),u)-3*f((4,1,1),u)
def G2(u): return 12*f((2,1),u)+6*f((2,2),u)-12*f((1,1),u)-3*f((4,1),u)
for name,g in [("G1",G1),("G2",G2),("G",G)]:
    print(name)
    for j in range(6,17):
        top=g(2**j)
        blk=min(g(u)-top for u in range(2**(j-1)+1,2**j+1))
        low=min(g(u)-top for u in range(1,2**j+1))
        print("  j=%d  2^j*g(2^j)=%.4f  4^j*min_{blk}(g-g(2^j))=%.4f  4^j*min_{u<=2^j}(g-g(2^j))=%.4f"%(j,top*2**j,blk*4**j,low*4**j))
print("G near 2^j:")
for j in [10,12,14]:
    print(j, [(r, G(2**j+r)*4**j) for r in [0,1,2,3,4,8,16,64]], " G(2^j+2^(j-3))*4^j=", G(2**j+2**(j-3))*4**j)
print("G1 small t:", [(t, G1(t)) for t in range(1,20)])
