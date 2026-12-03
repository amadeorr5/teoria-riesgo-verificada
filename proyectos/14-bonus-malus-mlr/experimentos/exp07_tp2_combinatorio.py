"""Exp07 (R26, h = 1): b_{j,n} = n! a_{j,n} (enteros exactos, n <= 26) via
b_n(z) = z sum_k C(n,k)(1+...+z^{k-1}) b_{n-k}(z). Chequea TP2 en (j,n) y variantes."""
from math import comb
NM=26
# b_n(z) = z sum_{k=1}^n C(n,k)(1+...+z^{k-1}) b_{n-k}(z)
b=[[1]]
for n in range(1,NM+1):
    p=[0]*(n+1)
    for k in range(1,n+1):
        q=b[n-k]
        for s in range(k):
            for j,v in enumerate(q):
                if v: p[j+1+s]+=comb(n,k)*v
    b.append(p)
def B(j,n): return b[n][j] if 0<=j<=n<=NM else 0
g=lambda j,e: B(j,j+e)
bad={'TP2 b (j,n)':0,'TP2 g (j,e)':0,'logconc g en e':0,'logconc g en j':0,'logconc b en j':0,'logconc b en n':0}
for j in range(1,NM):
    for e in range(0,NM-j-1):
        if g(j,e)*g(j+1,e+1)<g(j+1,e)*g(j,e+1): bad['TP2 g (j,e)']+=1
        if e>=1 and g(j,e)**2<g(j,e-1)*g(j,e+1): bad['logconc g en e']+=1
        if j>=2 and g(j,e)**2<g(j-1,e)*g(j+1,e): bad['logconc g en j']+=1
for n in range(1,NM):
    for j in range(1,n):
        if B(j,n)*B(j+1,n+1)<B(j+1,n)*B(j,n+1): bad['TP2 b (j,n)']+=1
        if j>=2 and B(j,n)**2<B(j-1,n)*B(j+1,n): bad['logconc b en j']+=1
    for j in range(1,n-1):
        if n>=2 and B(j,n)**2<B(j,n-1)*B(j,n+1): bad['logconc b en n']+=1
print(bad)
