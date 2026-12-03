# Revisión independiente: Teorema $\mathcal D_L$ (`DL.md`)

**Fecha:** 2026-12-03. **Autor del trabajo revisado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La revisión es asistida por IA, a pedido de Amadeo; el revisor es un agente de IA independiente del que escribió la prueba.

**Objeto:** `DL.md` y `experimentos/exp88_DL_vertices.py` (commit `01f835f`), con las salidas `exp88_L2..L5.txt` y `exp88_L4_control_umbral3.txt`.

**Código propio:** `experimentos/revision_DL.py`, escrito de cero; no importa nada del autor. **Salida:** `experimentos/revision_DL_salida.txt` (157 s, un proceso).

## Veredicto

**$\mathcal D_L$ queda probado para $L=2,3,4,5$.** La reducción en papel (Lemas 1–3) es correcta, y la verificación finita es exacta y completa: la rehíce con código propio y da los mismos conteos y 0 fallas.

Para $L=3$ es una segunda prueba de la parte $\mu\ge3$ del Teorema L3. Es mucho más corta e independiente de las búsquedas por niveles y del Teorema R.

| Paso | Veredicto |
|---|---|
| (1) Convexidad de $D(c)$ | Correcto |
| (2) Lema de vértices | Correcto; además, verificado por enumeración exacta de bases |
| (3) Vértices en $D(c)$ ⇒ $P_c\subseteq D(c)$ ⇒ $\mathcal D_L$ | Correcto, incluidos los bordes enteros |
| (4) Quitar pares (Lema 3) e inducción | Correcto; conviene escribir explícitamente el enunciado de la inducción |
| (5) Lista de irreducibles | Igual: 8+3, 24+36, 64+207, 148+894; finitud confirmada con una cota mayor |
| (6) Chequeo exacto | Todas las familias irreducibles de $L\le5$, no una muestra: 1384/1384 |
| (7) Numérica independiente | 220 familias al azar, 0 fallas; control negativo OK |
| (8) Consecuencias para $L=3$ y $L=4$ | Correctas |

## (1) Convexidad de $D(c)$

Fijemos $n$ y $c$. Sean $\pi$ y $\pi'$ acoplamientos de $(p_i)$ y $(p'_i)$ con $S\in\{c,c+1\}$. Entonces $\lambda\pi+(1-\lambda)\pi'$ es una ley en el mismo producto, con marginales $\lambda p_i+(1-\lambda)p'_i$, y su soporte está en la unión de los soportes, donde $S\in\{c,c+1\}$. Así, $D(c)$ es convexo en la tupla. El peso es el mismo para todas las componentes, y eso es exactamente lo que da la convexidad en $\mathcal C^n$. **Correcto.**

## (2) El lema de vértices

**$\mathcal C$ es un símplex con vértices $U_0..U_L$.** Se cumple $p=\sum_k(k+1)(p(k)-p(k+1))U_k$, con $p(L+1)=0$. Los coeficientes son $\ge0$ exactamente cuando $p$ es no creciente, y suman $\sum_kp(k)=1$. La matriz de los $U_k$ es triangular con diagonal no nula, así que los $U_k$ son afínmente independientes. Comprobado de forma exacta en 3000 pmf al azar con $L\le7$ (parte S).

**Aristas de un producto de símplices.** Las caras de un producto de politopos son los productos de caras. Las de dimensión 1 son "arista de un factor × vértices de los demás". En un símplex, todo par de vértices es una arista. Así se obtiene la forma (A2): una componente $\lambda U_a+(1-\lambda)U_b$ y las demás uniformes. **Correcto.**

**Vértices de un politopo cortado por dos hiperplanos paralelos.** Sea $v$ un vértice de $P_c$ y $F$ la cara minimal de $\mathcal C^n$ que lo contiene, de modo que $v\in\operatorname{relint}F$.
- Si ninguna desigualdad de la franja es activa, un entorno de $v$ en $F$ está dentro de $P_c$. Para que $v$ sea vértice hace falta $\dim F=0$.
- Si una es activa, digamos $\mu=c$, entonces $\operatorname{aff}F\cap\{\mu=c\}$ tiene dimensión $\ge\dim F-1$ y pasa por $v\in\operatorname{relint}F$. Si $\dim F\ge2$, contiene un segmento por $v$ dentro de $P_c$, y $v$ no es vértice. Luego $\dim F\le1$.
- Las dos no pueden ser activas a la vez, porque $c<c+1$.

**Correcto.**

**Verificación independiente (parte V).** Enumeré exactamente, en Fraction, todas las bases de restricciones activas: $n(L+1)$ restricciones linealmente independientes, contando las igualdades $\sum_kw_{ik}=1$, las $w_{ik}\ge0$ y las dos de la franja. Lo hice para $(n,L)=(2,2..4),(3,2..4),(4,2)$ y todo $c\in[L,nL/2]$.
- En cada caso, el conjunto de vértices obtenido es **igual** a la lista teórica (A1)+(A2).
- En total hay 390 vértices: 140 (A1) y 250 (A2), y ninguno de otro tipo.

Esto confirma las dos inclusiones: todo vértice es de la lista, y todo punto de la lista es vértice.

## (3) De los vértices a $\mathcal D_L$

$P_c$ es acotado, así que es la envolvente convexa de sus vértices. Si los vértices están en $D(c)$, entonces $P_c\subseteq D(c)$ por (1).

Sea ahora una tupla con $\mu\ge L$ y $c=\lfloor\mu\rfloor\ge L$. Está en $P_c$, así que admite $S\in\{c,c+1\}=\{\lfloor\mu\rfloor,\lfloor\mu\rfloor+1\}$.

**Bordes enteros.**
- Si $\mu=c$, entonces $S\in\{c,c+1\}$ con media $c$ obliga a $S\equiv c$.
- Un vértice de $P_c$ con $\mu=c+1$ necesita $S\in\{c,c+1\}$ con media $c+1$, es decir $S\equiv c+1$. Es lo que piden (A1) con $m$ entero y (A2).
- Una tupla con $\mu=c+1$ se trata como de $P_{c+1}$, porque $\lfloor\mu\rfloor=c+1$. Necesita $\{c+1,c+2\}$ con media $c+1$, de nuevo $S\equiv c+1$.

No hay discrepancia entre $\{c,c+1\}$ y $\{\lfloor\mu\rfloor,\lfloor\mu\rfloor+1\}$. **Correcto.**

Todos los vértices de $P_c$ con $c\ge L$ tienen media $\ge L$. Por eso basta probar (A1) y (A2) con media $\ge L$.

## (4) Quitar pares iguales; la inducción

**El par.** Si $X\sim U_v$, también $X'=v-X\sim U_v$, y $X+X'\equiv v$. Correcto.

**Enunciado de la inducción**, que conviene escribir así en `DL.md`. $Q(F)$: "si $F$ es una familia de tipo (A1) con media $m\ge L$, admite $S\in\{\lfloor m\rfloor,\lceil m\rceil\}$; si es de tipo (A2) con media entera $M\ge L$, admite $S\equiv M$". Se prueba por inducción en el número de componentes.
- Si $F$ tiene un $v$ repetido entre sus **uniformes** con media$-v\ge L$, la familia $F'$ sin el par sigue siendo del mismo tipo: en (A2) la componente mixta no se toca. Su media es media$-v\ge L$, que es entera si la original lo era. Tiene menos componentes, así que $Q(F')$ vale por hipótesis inductiva.
- Se acopla $F'$ con $S'$ y el par aparte. La suma es $S=S'+v$, y como $v$ es entero, $\{\lfloor m-v\rfloor,\lceil m-v\rceil\}+v=\{\lfloor m\rfloor,\lceil m\rceil\}$.
- Si no hay tal $v$, $F$ es irreducible y está en la lista verificada.

La inducción está bien fundada, porque cada paso baja $n$ en 2.

**Otros detalles.**
- Las componentes $U_0\equiv0$ se pueden quitar sin cambiar nada. Por eso la enumeración usa sólo $\{1..L\}$.
- En (A2), la mixta puede tener $a=0$, y la enumeración lo incluye.
- La familia reducida no tiene que ser vértice de ningún $P_{c'}$, y no hace falta: $Q$ habla de familias de tipo (A1)/(A2) con media $\ge L$, sean o no vértices.

**Correcto.**

**Control de punta a punta (parte R).** Tomé 188 familias de tipo vértice al azar, con pares repetidos y $L\le4$. Las acoplé con la construcción literal del Lema 3: saco pares, acoplo exactamente la irreducible y vuelvo a pegar los pares contramonótonos. Verifiqué el resultado en Fraction contra las marginales originales: 0 fallas.

**Observación de redacción.** El Lema 3 de `DL.md` dice "Si para ella vale (A1) o (A2)". Conviene escribir el enunciado $Q$ de arriba y decir explícitamente que la inducción es en $n$, sobre familias de tipo (A1)/(A2) con media $\ge L$, no sobre vértices.

## (5) La lista de irreducibles

**Enumeración propia (parte E).**
- (A1): multiconjuntos $k\subseteq\{1..L\}$ con $m=\sum k/2\ge L$ e irreducibles, es decir $m-v<L$ para todo $v$ repetido.
- (A2): un multiconjunto, una arista $0\le a<b\le L$ y un $M\ge L$ entero con $m+a/2<M<m+b/2$, lo que da $\lambda\in(0,1)$, e irreducible respecto de $M$.

| $L$ | (A1) | (A2) | autor |
|---|---|---|---|
| 2 | 8 | 3 | 8 + 3 |
| 3 | 24 | 36 | 24 + 36 |
| 4 | 64 | 207 | 64 + 207 |
| 5 | 148 | 894 | 148 + 894 |

**Finitud.** El argumento de la cota es correcto:
- con algún repetido $v$, la media es $<L+v\le2L$, y entonces $\sum k<4L$;
- sin repetidos, $\sum k\le L(L+1)/2$.

Lo comprobé además empíricamente: repetí la enumeración con la cota agrandada en $2L+4$ y los conteos no cambian.

## (6) El chequeo exacto

Revisé **todas** las familias irreducibles de $L=2,3,4,5$, no una muestra de $L=5$: 1042 en $L=5$ y 1384 en total. Para cada una:
- un LP en flotante (HiGHS) sólo propone un soporte;
- los pesos se calculan por eliminación gaussiana exacta propia sobre ese soporte;
- se verifican en Fraction las marginales, la no negatividad, la masa total 1 y que todo punto del soporte tenga suma admitida.

Resultado: 1384/1384 verificados y 0 fallas. Para $L=5$ tardó 12 s.

## (7) Numérica independiente

Tomé familias al azar de pmf no crecientes con $L=4,5$, $n=3..6$ y $\mu\ge L$; con $n=2$, $\mu\ge L$ sólo pasa con $U_L,U_L$. En total fueron 220 familias. Un LP sobre los puntos con $S\in\{\lfloor\mu\rfloor,\lfloor\mu\rfloor+1\}$ fue factible en todas: 0 fallas.

**Control negativo**, con $L=4$ y $\mu\in[3,4)$: 53 de 150 familias no admiten dos puntos. El LP detecta las fallas, y el umbral $\mu\ge L$ importa.

## (8) Consecuencias

**$L=3$.** $\mathcal D_3$ dice que para todo $n$ y $\mu\ge3$ hay un acoplamiento con $S\in\{\lfloor\mu\rfloor,\lfloor\mu\rfloor+1\}$. Por el lema de los dos enteros consecutivos, esa ley es la mínima. Esto es exactamente el caso (3) del Teorema L3. Con el caso $T\le1$ (caso 1) y K3 ($T>1$, $\mu<3$; caso 2), queda todo L3.

$\mathcal D_3$ **reemplaza** a $\mathcal N_3,\dots,\mathcal N_7$ y al Teorema R; no los necesita. Es una prueba independiente:
- no usa $\bar\pi$, ni Σ-CM, ni tipos, ni certificados de Farkas;
- sólo usa convexidad, vértices, pares y 60 acoplamientos exactos.

**$L=4$.** Con $\mu\ge4$, la suma mínima existe y es de dos puntos. Es nuevo respecto de lo que había en el proyecto. Para C3 con $L=4$ faltan sólo $\mu<4$ y $T>1$ (K4, conjetura); el caso $T\le1$ ya está, porque su argumento no depende del soporte. Las pmf con soporte menor también son pmf no crecientes en $\{0..4\}$.

**Umbral.** $U_{L-2}+U_L$ tiene $\mu=L-1$, y en $\{X_L=0\}$, de probabilidad $1/(L+1)$, vale $S\le L-2$. Por lo tanto el umbral $L$ no se puede bajar a $L-1$ **para la afirmación de dos puntos**. Esto no dice nada sobre la existencia de la mínima con $\mu<L$.

## Observaciones (no bloquean)

1. `DL.md:5` dice "en curso para $L\ge5$", pero la tabla da $L=5$ completo, y `exp88_L6.txt` da 317 + 3153 con 0 fallas. La fila $L=6$ de la tabla todavía tiene marcadores ("L6A1 L6A2 L6F"). `exp88_L7.txt` está vacío. Hay que actualizar el estado. $L=6$ no lo revisé.
2. Escribir el enunciado $Q$ de la inducción (§4).
3. Dejar explícito que el método no depende de $\bar\pi$ ni de los niveles, y que para $L=3$ es una prueba alternativa completa de la parte $\mu\ge3$. Conviene presentarla así en `teorema_L3.md` y en la nota, junto a la prueba por niveles y no en lugar de ella, salvo que el autor decida simplificar.

## Correcciones requeridas

Ninguna de fondo. Las tres observaciones son de redacción y de estado.
