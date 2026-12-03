"""exp04 — Refuta [N] la conjetura de las tres patas (exp03) para θ = -1. Fase 1: patas (a,a,b) con u en [0,s]. Bloque restante
(cuantiles [s, 1-s/2] en cada coordenada): LP con n2 celdas de cuantil y átomo = media de Q en la celda. Acoplando las celdas
de forma independiente adentro de cada celda, el valor del LP es EXACTAMENTE E[XYZ] de un plan continuo válido, así que
cada total es una cota inferior de M_3 (salvo error de punto flotante del LP)."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog
Q=lambda u: 1-2*np.sqrt(1-u)
def total(s,n2):
    # fase 1: patas (a,a,b) con u en [0,s]; masa 3s/2
    v1=1.5*quad(lambda u: Q(u)**2*Q(1-u/2),0,s)[0]
    lo,hi=s,1-s/2; m2=hi-lo  # masa por coordenada del bloque
    # átomos: valores medios de Q en n2 celdas de cuantil
    e=np.linspace(lo,hi,n2+1); a=np.array([quad(Q,e[i],e[i+1])[0]/(e[i+1]-e[i]) for i in range(n2)])
    c=np.einsum('i,j,k->ijk',a,a,a).ravel(); A=[]
    for ax in range(3):
        for i in range(n2):
            m=np.zeros((n2,)*3); idx=[slice(None)]*3; idx[ax]=i; m[tuple(idx)]=1; A.append(m.ravel())
    r=linprog(-c,A_eq=np.array(A),b_eq=np.full(3*n2,m2/n2),bounds=(0,None),method='highs')
    return v1,-r.fun,r.x.reshape((n2,)*3),a
for s in [0.45,0.48,0.5,0.52]:
    v1,v2,_,_=total(s,40); print("s=%.2f fase1=%.6f bloque=%.6f total=%.6f"%(s,v1,v2,v1+v2))
