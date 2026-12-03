# Teorema D_L: con μ ≥ L, la suma mínima es de dos puntos (pmf no crecientes en {0..L})

Estado:
- **Reducción: DEMOSTRADA en papel.** Para cada $L$, $\mathcal D_L$ se reduce a una verificación finita.
- **$L=2,3,4,5$: DEMOSTRADO y revisado.** Verificación finita exacta, con chequeo independiente asistido por IA (`revision_DL.md`, commit 2af197a). El revisor confirmó el lema de vértices por enumeración exacta (390 vértices, todos de tipo (A1)/(A2)), obtuvo listas de irreducibles idénticas y re-verificó los 1384 acoplamientos exactos con código propio.
- **$L=6,7$: verificación finita exacta hecha, 0 fallas, sin revisión independiente.**
- **(A1) para todo $L$: DEMOSTRADO, sin cómputo** (2026-12-03). Se sigue del lema del triángulo (T) para uniformes discretas, con prueba propia en `triangulo_prueba.md`, aceptada en revisión independiente (`revision_triangulo_prueba.md`, commit de35131; chequeo independiente asistido por IA). El enunciado de (T) se acredita a Perchet, Rigollet y Le Gouic (Operations Research 72(5), 2024; arXiv:2202.07318, Prop. 15); su prueba de arXiv tiene un error de pesos reparable, por eso nos apoyamos en la prueba propia. La reducción de (A1) a (T) está en `triangulo_uniformes.md` §3 (fusionar las dos menores; caso impar).
- **Estado preciso para todo $L$:** $\mathcal D_L$ para todo $L$ $\Longleftarrow$ (A2-3). (A2) se reduce a las bases (A2-3) y (A2-4\*) en `triangulo_uniformes.md` §4 (Lema R, [D]), y (A2-4\*) se reduce a (A2-3) por el Lema de absorción (`a2_bases.md` §7, [D], revisado en `revision_absorcion.md`). (A2-3) está verificada con acoplamientos exactos en rangos amplios pero **sin prueba a mano**. Hasta tenerla, $\mathcal D_L$ para todo $L$ sigue siendo **conjetura**.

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

**Lema 3 (quitar pares iguales).** Fijemos $L$. Una familia **admisible** es de uno de estos dos tipos:
- **(A1)** una tupla de uniformes $(U_{k_1},..,U_{k_n})$, $k_i\in\{0..L\}$, con $m=\sum k_i/2\ge L$;
- **(A2)** una tupla de uniformes $(U_{k_1},..,U_{k_n})$ más una componente $\lambda U_a+(1-\lambda)U_b$, con $0\le a<b\le L$, $\lambda\in(0,1)$ y media total $M$ entera, $M\ge L$.

Una familia admisible **cumple** si tiene un acoplamiento con $S\in\{\lfloor m\rfloor,\lceil m\rceil\}$ en (A1), o con $S\equiv M$ en (A2).

El enunciado de la inducción es:

> **$Q(n)$:** toda familia admisible con $n$ componentes uniformes cumple.

*Paso inductivo.* Sea $\mathcal F$ admisible con $n$ uniformes.
1. Si alguna es $U_0\equiv0$, al sacarla queda una familia admisible con $n-1$ uniformes y la misma media. Cumple por $Q(n-1)$, y agregando la componente nula $\mathcal F$ también cumple.
2. Si hay un valor $v\ge1$ repetido tal que la media menos $v$ es $\ge L$, sacamos el par $U_v,U_v$. Queda una familia del mismo tipo, con $n-2$ uniformes y media $m-v$ (o $M-v$), que sigue siendo $\ge L$ y es entera (o semientera) junto con la original. Por $Q(n-2)$ tiene un acoplamiento con $S'\in\{\lfloor m-v\rfloor,\lceil m-v\rceil\}$ (o $S'\equiv M-v$). El par, acoplado de forma contramonótona ($X'=v-X$) e independiente del resto, suma $v$. Entonces $S=S'+v$, y $\mathcal F$ cumple.
3. Si no pasa ninguna de las dos cosas, $\mathcal F$ es **irreducible**: no tiene $U_0$, y $m-v<L$ (o $M-v<L$) para todo valor $v$ repetido. Ese caso se verifica directamente.

La base es $n=0$: (A1) vacía tiene $m=0<L$ y no es admisible; (A2) con sólo la componente mezcla es irreducible y entra en la verificación. $\square$

Las familias irreducibles son finitas para cada $L$:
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
| 6 | 317 | 3153 | 0 | `exp88_L6.txt` (sin revisión independiente) |
| 7 | 639 | 9696 | 0 | `exp88_L7.txt` (sin revisión independiente) |

**Control negativo.** Con umbral $L-1=3$ para $L=4$ (`exp88_L4_control_umbral3.txt`) hay 31 fallas, entre ellas (A1) $(4,2)$, que es $U_2+U_4$, y (A1) $(4,1,1)$. La verificación detecta cuando el enunciado es falso.

## Consecuencias
- **$L=3$.** $\mathcal D_3$ da $\mathcal N_c$ para todo $c\ge3$ de una vez, sin el Teorema R ni las búsquedas por niveles. Es una segunda prueba, independiente y mucho más corta, de la parte $\mu\ge3$ del Teorema L3 (`teorema_L3.md`).
- **$L=4$.** $\mathcal D_4$ prueba que, con $\mu\ge4$, la suma mínima existe y es de dos puntos. Para C3 con $L=4$ falta sólo la parte $\mu<4$ con $T>1$, es decir la conjetura K4 (abajo); el caso $T\le1$ ya está.
- **$L=5$.** $\mathcal D_5$: con $\mu\ge5$ la suma mínima existe y es de dos puntos. Para C3 con $L=5$ falta K5 ($T>1$, $\mu<5$).
- **Todo $L$.** La reducción vale para todo $L$. (A1) está probado para todo $L$ por (T) (`triangulo_prueba.md`, revisado en `revision_triangulo_prueba.md`). Falta (A2), que se reduce a las bases (A2-3) y (A2-4\*) de `triangulo_uniformes.md`, y (A2-4\*) a (A2-3) por el Lema de absorción (`a2_bases.md` §7, revisado en `revision_absorcion.md`): $\mathcal D_L$ para todo $L$ $\Longleftarrow$ (A2-3).
  - (A1) con $m$ entero es mezclabilidad completa de uniformes discretas centradas bajo la "desigualdad del polígono" $\max k_i\le\sum_{j\ne i}k_j$, que es lo que da $m\ge L\ge\max k_i$.
  - Es el análogo discreto del caso continuo de Wang–Wang (densidades monótonas, condición de media).

## Conjetura K4
**Conjetura K4.** Si $p_1,..,p_n$ son pmf no crecientes en $\{0..4\}$, con $T=\sum_ip_i(\{1..4\})>1$ y $\mu<4$, entonces existe la suma mínima en orden convexo, con soporte en $\{1,2,3,4\}$.

**Evidencia** (intento 59, `exp85_forma*.txt`, `exp87_mezcla_n3.txt`): gap de existencia 0 en todas las familias probadas:
- 4969 mezclas de vértices con $T>1$ ($n\le3$);
- todas las familias de vértices puros con $n\le5$;
- 370 familias al azar adelgazadas hacia 0, con $n=2..5$.

El soporte observado de $S^*$ está siempre dentro de $\{1,..,4\}$, y dentro de $\{2,3,4\}$ cuando $\mu\in[3,4)$. Versión refinada, sin chequeo sistemático: $S^*\in\{\max(1,\lfloor\mu\rfloor-1),..,4\}$.
