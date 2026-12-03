# Reducción de C3 (soporte {0..3}) a finitos niveles

Estado: **Teorema R DEMOSTRADO en papel** (lemas 1–3, elementales; revisado en `revision_niveles.md`). Consecuencia: la conjetura C3 para $L=3$ queda **REDUCIDA** a $\mathcal N_4,\dots,\mathcal N_7$; **no está probada**, porque esos cuatro niveles siguen abiertos. Estado de las clases de la búsqueda al 03/12/2026: $c=4$: 46 de 47 cerradas (falta G20); $c=5$: 74 de 75 (falta B17, la misma forma); $c=6$: en curso (116 clases); $c=7$: sin correr (172 clases). K3 ($\mu<3$) y $c=3$ (`teorema_c3.md`) ya están probados con ayuda de computadora.

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y chequear numéricamente.

## Enunciado
Sea $\mathcal N_c$ la afirmación: *para toda familia finita de pmf no crecientes en $\{0,1,2,3\}$ con $\mu\in[c,c+1)$, existe un acoplamiento con $S\in\{c,c+1\}$ c.s.*

**Teorema R.** Si valen $\mathcal N_3,\mathcal N_4,\dots,\mathcal N_7$, entonces vale $\mathcal N_c$ para todo $c\ge3$. En ese caso, junto con K3 y el caso excluyente $T\le1$, la suma mínima en orden convexo existe para toda familia de pmf no crecientes en $\{0,..,3\}$.

($\mathcal N_3$ es el Teorema de `teorema_c3.md`. Falta $\mathcal N_4,\dots,\mathcal N_7$.)

## Lema 1 (pegado de dos leyes de dos puntos)
Sean $V_1\in\{a,a+1\}$ y $V_2\in\{b,b+1\}$, con $f_1=P(V_1=a+1)$ y $f_2=P(V_2=b+1)$. En el acoplamiento contramonótono:
- si $f_1+f_2\le1$, los eventos $\{V_1=a+1\}$ y $\{V_2=b+1\}$ son disjuntos, y $V_1+V_2\in\{a+b,\,a+b+1\}$;
- si $f_1+f_2>1$, sus complementos son disjuntos, y $V_1+V_2\in\{a+b+1,\,a+b+2\}$.

En los dos casos, la suma toma dos enteros consecutivos.

## Lema 2 (pegado de familias)
Sean $J_1$ y $J_2$ una partición de los índices, y $\pi_1,\pi_2$ acoplamientos de cada grupo con sumas $S_1\in\{a,a+1\}$ y $S_2\in\{b,b+1\}$. Se sortea $(V_1,V_2)$ como en el Lema 1. Después, independientemente, se sortea el vector del grupo $J_k$ según $\pi_k(\,\cdot\mid S_k=V_k)$. Las marginales son las de $\pi_1$ y $\pi_2$: como $V_k$ tiene la ley de $S_k$ bajo $\pi_k$ (Lema 1), el vector del grupo $J_k$ tiene ley $\sum_v P(V_k=v)\,\pi_k(\,\cdot\mid S_k=v)=\sum_v \pi_k(S_k=v)\,\pi_k(\,\cdot\mid S_k=v)=\pi_k$. Además $S=V_1+V_2$ toma dos enteros consecutivos. Como $ES=\mu$, esos enteros son $\lfloor\mu\rfloor$ y $\lfloor\mu\rfloor+1$ (si $\mu$ es entero, $S=\mu$ c.s.), y una ley entera en dos puntos consecutivos es la mínima en orden convexo entre las de media $\mu$.

*Observación ($T>1$ es automático).* Con $T=\sum_iP(X_i\ge1)$ vale $\mu\le3T$, con igualdad sólo si cada $X_i\in\{0,3\}$; pero una pmf no creciente con $p(1)=p(2)=0$ tiene $p(3)=0$, así que la igualdad sólo ocurre con $\mu=0$. Por lo tanto $\mu\ge3$ implica $3T>\mu\ge3$, es decir $T>1$: todas las familias del Teorema R están en el régimen $T>1$.

## Lema 3 (partición)
Para una pmf no creciente en $\{0..3\}$, $\mu_i=EX_i\le 3/2$ (la uniforme es la de media máxima). Si $\mu\ge 15/2$, hay un $J$ con $\mu_J\ge3$ y $\mu_{J^c}\ge3$.

*Prueba.* Se agregan índices a $J$ hasta que $\mu_J\ge3$. Como cada paso suma a lo sumo $3/2$, queda $\mu_J<9/2$, así que $\mu_{J^c}>\mu-9/2\ge3$. $\square$

## Prueba del Teorema R
Por inducción en la cantidad de componentes $n$, para familias con $\mu\ge3$:
- si $\mu<15/2$, se usa $\mathcal N_c$ con $c=\lfloor\mu\rfloor\in\{3,..,7\}$;
- si $\mu\ge15/2$, el Lema 3 parte la familia en dos subfamilias con $\mu\ge3$ y menos componentes. Por inducción, cada una tiene un acoplamiento con suma en dos enteros consecutivos, y el Lema 2 los pega. $\square$

## Por qué no alcanza con menos niveles (con este argumento)
- **Las partes tienen que tener $\mu\ge3$.** Con $\mu<3$ la mínima no es en general de dos puntos. Un LP en 547 familias al azar con $T>1$ y $\mu<3$ dio 99 sin ningún acoplamiento con $S\in\{\lfloor\mu\rfloor,\lfloor\mu\rfloor+1\}$: 72 con $n=2$, 21 con $n=3$ y 6 con $n=4$. K3 solo da soporte en $\{1,2,3\}$.
- **$\mu\in[6,7.5)$ no siempre se parte.** Por ejemplo, $\mu_i=(1.4,1.4,1.4,1.4,0.7)$, con $\mu=6.3$, no tiene ninguna subfamilia con $\mu_J\in[3,3.3]$. Y $\mu_i=1.45$ cinco veces, con $\mu=7.25$, tampoco tiene una con $\mu_J\in[3,4.25]$.
- **Partir por $T$ en vez de por $\mu$** (partes con $T_J>1$ y $\mu_J<5$) funcionaría con solo $\mathcal N_3,\mathcal N_4$. Una búsqueda exhaustiva en 4000 familias al azar no dejó ninguna sin partición. Pero las partes con $\mu_J<3$ no son de dos puntos, así que el pegado no se aplica: esa vía queda descartada.

## Uniformidad
Todos los niveles $c\ge8$ salen del Teorema R. El problema queda reducido a cinco niveles concretos, cada uno atacable con el motor de `exp67` y la regla R5 de `exp71` (ver el intento 51 para $c=4$).
