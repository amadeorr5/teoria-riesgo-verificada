# Teorema D_L: con μ ≥ L, la suma mínima es de dos puntos (pmf no crecientes en {0..L})

Estado:
- **Reducción: DEMOSTRADA en papel.** Para cada $L$, $\mathcal D_L$ se reduce a una verificación finita.
- **Verificación finita: hecha y exacta** para $L=2,3,4$, y en curso para $L\ge5$ (`experimentos/exp88_DL_vertices.py`).
- **Revisión independiente: PENDIENTE.**
- Para todo $L$ a la vez, $\mathcal D_L$ sigue siendo **conjetura**.

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, para escribir y correr la verificación y para buscar la reducción.

## Enunciado
**$\mathcal D_L$.** Sean $p_1,\dots,p_n$ pmf no crecientes en $\{0,..,L\}$ ($n$ arbitrario), con $\mu=\sum_i\sum_v v\,p_i(v)\ge L$. Entonces existe un acoplamiento con $S\in\{\lfloor\mu\rfloor,\lfloor\mu\rfloor+1\}$ c.s. En particular, $S$ es la suma mínima en orden convexo.

**Umbral óptimo (para $L\ge3$).** No se puede bajar de $L$ a $L-1$. Con $U_k$ = uniforme en $\{0,..,k\}$:
- $U_2+U_4$ tiene $\mu=3$, pero con probabilidad $1/5$ vale $X_2=0$ y entonces $S\le2$;
- en general, $U_{L-2}+U_L$ tiene $\mu=L-1$, y en $\{X_2=0\}$ vale $S\le L-2$.

## Reducción a una verificación finita
Fijamos $L$ y un entero $c\ge L$. Sean:
- $\mathcal C$ el conjunto de pmf no crecientes en $\{0..L\}$. Es el símplex con vértices $U_0,\dots,U_L$, porque $p=\sum_k (k+1)\big(p(k)-p(k+1)\big)\,U_k$, con coeficientes $\ge0$ que suman 1.
- $D(c)=\{(p_1,..,p_n)\in\mathcal C^n:$ hay un acoplamiento con $S\in\{c,c+1\}\}$.
- $P_c=\mathcal C^n\cap\{c\le\mu\le c+1\}$.

$\mathcal D_L$ equivale a "$P_c\subseteq D(c)$ para todo $c\ge L$ y todo $n$". El caso $\mu=c+1$ entero aparece en $P_c$ y en $P_{c+1}$, y en los dos pide $S\equiv\mu$.

**Lema 1 ($D(c)$ es convexo con pesos comunes).** Si $\pi$ acopla $(p_i)$ y $\pi'$ acopla $(p'_i)$, ambos con $S\in\{c,c+1\}$, entonces $\lambda\pi+(1-\lambda)\pi'$ acopla $(\lambda p_i+(1-\lambda)p'_i)_i$, también con $S\in\{c,c+1\}$. $\square$

**Lema 2 (vértices de $P_c$).** $P_c$ es un politopo, igual a la envolvente convexa de sus vértices. Todo vértice $v$ de $P_c$ es de uno de dos tipos:
- **(A1)** un vértice de $\mathcal C^n$, es decir una tupla de uniformes $(U_{k_1},..,U_{k_n})$, con $m=\sum k_i/2\in[c,c+1]$;
- **(A2)** un punto interior de una arista de $\mathcal C^n$ sobre el que vale $\mu=c$ o $\mu=c+1$: todas las componentes son uniformes salvo una, $\lambda U_a+(1-\lambda)U_b$ con $a<b$ y $\lambda\in(0,1)$.

*Prueba.* Sea $F$ la cara minimal de $\mathcal C^n$ que contiene a $v$. Si ninguna de las dos desigualdades de la franja es activa en $v$, $v$ es vértice de $F$, así que $F=\{v\}$. Si una es activa (no pueden serlo las dos), $v$ es vértice de $F\cap\{\mu=\text{const}\}$, así que $\dim F\le1$. Las aristas de un producto de símplices son "arista en un factor × vértices en los demás". $\square$

Por los Lemas 1 y 2, alcanza con probar que cada vértice está en $D(c)$, o sea:
- **(A1)** una tupla de uniformes con $m=\sum k_i/2\ge L$ admite $S\in\{\lfloor m\rfloor,\lceil m\rceil\}$, que es $\{c,c+1\}$ si $m=c+\tfrac12$ y $S\equiv m$ si $m$ es entero;
- **(A2)** una tupla de uniformes más una componente $\lambda U_a+(1-\lambda)U_b$, con media total entera $M\ge L$, admite $S\equiv M$.

**Lema 3 (quitar pares iguales).** Las componentes $U_0\equiv0$ no cuentan. Dos componentes iguales $U_v,U_v$ se acoplan de forma contramonótona, $X'=v-X$, con suma constante $v$. Supongamos que una familia de tipo (A1) o (A2) con media $m$ (o $M$) tiene un valor $v$ repetido entre sus uniformes, con $m-v\ge L$. Entonces la familia sin ese par es del mismo tipo y tiene media $m-v\ge L$. Si para ella vale (A1) o (A2), acoplando el par aparte (independiente) la familia original también cumple: $S=S'+v$. $\square$

Por inducción en el número de componentes, alcanza con verificar las familias **irreducibles**, las que cumplen $m-v<L$ para todo valor $v$ repetido entre sus uniformes. Son finitas para cada $L$:
- si hay algún repetido $v$, entonces $m<L+v\le2L$, y la suma de los $k_i$ es menor que $4L$ (en (A2), $m$ de las uniformes es menor que $M<2L$);
- si no hay repetidos, la suma de los $k_i$ es a lo sumo $L(L+1)/2$.

## Verificación finita (`experimentos/exp88_DL_vertices.py L`)
Se enumeran todos los multiconjuntos de $\{1..L\}$ con suma $\le\max(4L-1,\,L(L+1)/2)$, y se quedan los irreducibles de tipo (A1). Para (A2) se agrega cada arista $(a,b)$ y cada $M$ entero con $\lambda\in(0,1)$. Para cada familia, un LP (HiGHS) sobre los puntos con suma admitida da un soporte. Con ese soporte se resuelve el sistema de marginales en **Fraction** y se comprueban de forma exacta la no negatividad, las marginales y que todo punto del soporte tiene suma admitida. Es un certificado exacto del acoplamiento.

| $L$ | (A1) irreducibles | (A2) irreducibles | fallas | salida |
|---|---|---|---|---|
| 2 | 8 | 3 | 0 | `exp88_L2.txt` |
| 3 | 24 | 36 | 0 | `exp88_L3.txt` |
| 4 | 64 | 207 | 0 | `exp88_L4.txt` |
| 5 | 148 | 894 | 0 | `exp88_L5.txt` |
| 6 | L6A1 | L6A2 | L6F | `exp88_L6.txt` |

**Control negativo.** Con umbral $L-1=3$ para $L=4$ (`exp88_L4_control_umbral3.txt`) hay 31 fallas, entre ellas (A1) $(4,2)$, que es $U_2+U_4$, y (A1) $(4,1,1)$. La verificación detecta cuando el enunciado es falso.

## Consecuencias
- **$L=3$.** $\mathcal D_3$ da $\mathcal N_c$ para todo $c\ge3$ de una vez, sin el Teorema R ni las búsquedas por niveles. Es una segunda prueba, independiente y mucho más corta, de la parte $\mu\ge3$ del Teorema L3 (`teorema_L3.md`).
- **$L=4$.** $\mathcal D_4$ prueba que, con $\mu\ge4$, la suma mínima existe y es de dos puntos. Para C3 con $L=4$ falta sólo la parte $\mu<4$ con $T>1$, es decir la conjetura K4 (abajo); el caso $T\le1$ ya está.
- **Todo $L$.** La reducción vale para todo $L$. Lo que falta es probar a mano las familias irreducibles (A1) y (A2) para todo $L$.
  - (A1) con $m$ entero es mezclabilidad completa de uniformes discretas centradas bajo la "desigualdad del polígono" $\max k_i\le\sum_{j\ne i}k_j$, que es lo que da $m\ge L\ge\max k_i$.
  - Es el análogo discreto del caso continuo de Wang–Wang (densidades monótonas, condición de media).

## Conjetura K4
**Conjetura K4.** Si $p_1,..,p_n$ son pmf no crecientes en $\{0..4\}$, con $T=\sum_ip_i(\{1..4\})>1$ y $\mu<4$, entonces existe la suma mínima en orden convexo, con soporte en $\{1,2,3,4\}$.

**Evidencia** (intento 59, `exp85_forma*.txt`, `exp87_mezcla_n3.txt`): gap de existencia 0 en todas las familias probadas:
- 4969 mezclas de vértices con $T>1$ ($n\le3$);
- todas las familias de vértices puros con $n\le5$;
- 370 familias al azar adelgazadas hacia 0, con $n=2..5$.

El soporte observado de $S^*$ está siempre dentro de $\{1,..,4\}$, y dentro de $\{2,3,4\}$ cuando $\mu\in[3,4)$. Versión refinada, sin chequeo sistemático: $S^*\in\{\max(1,\lfloor\mu\rfloor-1),..,4\}$.
