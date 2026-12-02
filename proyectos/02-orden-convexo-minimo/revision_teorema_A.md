# Revisión independiente del Teorema A (`teorema_L2.md`)

**Fecha:** 2026-12-02. **Objeto:** `teorema_L2.md` tal como está en el commit `6c5630e`.
**Script propio:** `experimentos/revision_A.py` (escrito antes de leer `verifica_lema_P*.py`), semilla 20261202, unos 4 minutos.

## Veredicto

**Correcto, con huecos de redacción que se arreglan fácil.** No encontré contraejemplos ni errores lógicos. Los huecos son pasos que el texto afirma sin justificar. Todos se cierran en pocas líneas y se listan abajo.

## 1. Lectura línea por línea

**§0, línea 23 (dos puntos ⇒ mínimo cx).** Está bien. $E(V-k)_+=(\mu-k)_+$ vale para $k$ entero cuando $V\in\{c,c+1\}$, y Jensen da la cota inferior. Para variables enteras con la misma media, las primas stop-loss en enteros determinan el orden convexo, porque $E(Z-x)_+$ es lineal entre enteros. La ley de dos puntos en $\{c,c+1\}$ con media $\mu$ es única, así que el mínimo es un elemento mínimo de verdad.

**Línea 24 ($T\le1$).** Está bien. $(x-k)_+$ con $k\ge0$ es convexa y vale 0 en 0, así que es superaditiva en $\mathbb R_+$. Este caso no usa la monotonía.

**Línea 25 (μ entero).** Está bien. $(1-\varepsilon)f+\varepsilon\delta_0$ sube $r$ y escala $p,q$, así que la pmf sigue siendo no creciente. Para $\varepsilon$ chico, $T^\varepsilon>1$ y $\mu^\varepsilon\in(\mu-1,\mu)$. Los acoplamientos viven en el símplex de $\{0,1,2\}^n$, que es compacto. Tanto las marginales como el soporte en $\{S\in\{\mu-1,\mu\}\}$ son condiciones cerradas, y $ES=\mu$ obliga a $S=\mu$. Hay una alternativa igual de corta: la factibilidad de un LP con lado derecho continuo es una condición cerrada.

**Hechos F1–F5 (líneas 29–35).** Los verifiqué todos. (F4) usa $Q\le P$, que es (F2). (F5) está bien en los dos casos.

**Paso 1 (línea 39).** Es el resultado clásico de arcos consecutivos y necesita $q_i\le1$. Si $Q$ es entero, $|\beta|=G$ c.s. Está bien.

**Paso 2 y la ley conjunta (líneas 41–50).** Pregunté específicamente si la ley conjunta está bien definida. Lo está: $\beta$ toma finitos valores, y dado $\beta=b$ se sortea $\pi$ de una mezcla de vértices del politopo $\{x\in[0,1]^N: x_i=0\ (i\in b),\ K_b-1\le\sum x\le K_b\}$. Ese politopo es entero porque la matriz es de intervalos, y $\rho(b)$ pertenece a él. La ley conjunta es $P(\beta=b)\cdot w_b(\pi)$. Las marginales salen $P(i\in\pi)=\sum_b P(b)\rho_i(b)=p_i$, y la disjunción con $\beta$ es automática. Cuando $K_b=0$ el politopo es $\{0\}$, y eso es coherente con la demanda $(K_b-1)_+=0$.

**Hoffman (líneas 52–59).** Hice la cuenta que el texto omite, con la red $s\to i$ $[p_i,p_i]$, $i\to b$ $[0,P(b)]$ para $i\notin b$, $b\to t$ $[P(b)(K_b-1)_+,P(b)K_b]$ y $t\to s$ $[0,\infty)$. Por la condición de Hoffman (la cota inferior que entra a $X$ no supera la cota superior que sale):
- si $t\in X$ y $s\notin X$, el arco $t\to s$ tiene capacidad ∞ y la condición es trivial;
- si $s\in X$ y $t\notin X$, todo lo que entra tiene cota inferior 0 y la condición es trivial;
- si $s,t\notin X$, con $J=I\cap X$ y $B$ los estados en $X$, la condición es $p(J)\le u(B)+\mathrm{cap}(J,B^c)$; minimizando en $B$ sale exactamente **(U)**;
- si $s,t\in X$, la condición es $l(B^c)\le p(J^c)+\mathrm{cap}(J,B^c)$; renombrando $J\leftrightarrow J^c$ y minimizando sale exactamente **(L)**, con $(K-1)_+$ en lugar de $K-1$. Coinciden porque si $K=0$ los dos términos dan 0.

Así que "todos los cortes se reducen a dos tipos" es cierto. En la parte [3] del script, (U)+(L) exactos y el LP del flujo coinciden en 600 de 600 casos.

**Átomos (líneas 64–74).** Verifiqué cada esperanza a mano:
- $E[A]=\sum_J(1-q_i)/2$, $E[A_2]=\sum_J(2/3-q_i)$ y $E[B]=c+1-2Q-Q_{J^c}>P-Q_{J^c}\ge P_J$;
- $E[L_1]=Q_J$; $E[L_2]$ y $E[L_3]$ usan $P\ge c-2Q$; $E[L_4]$ usa $P_J=T-Q-P_{J^c}$; $E[L_6]$ y $E[L_7]$ usan $P\ge Q$;
- $E[\mathrm{Ph}]=(c+1-3G)/3-\varphi>0$ por (F4).

Todas dependen sólo de $Es$, $Et$, $Eb$ y $Eh$, que son lineales en $q$. Por eso valen para **cualquier** $\beta$ con esas marginales y ese soporte de tamaños, como afirma el Lema P. La parte [1b] las chequea en exacto en ejemplos concretos y da 0 violaciones.

**Superconjunto de estados (líneas 80–82).** Agranda el conjunto de estados (no impone $t\le m'$ en (U) ni $s\le m$ en (L)), así que es válido, porque sólo pide más.

**Partición en casos (líneas 86–115).** Rehíce la cuenta de huecos:
- en (U), (U1)∪(U2) deja sin cubrir $2c-4G-1\le m\le c-G$, que es no vacío sólo si $c\le3G+1$;
- en (L), (La)∪(Lb) deja sin cubrir $2c-4G-3\le m'\le c-G-1$, que es no vacío sólo si $c\le3G+2$.

Con $c\ge\max(3G,2G+1)$ los casos listados cubren exactamente esos huecos, incluidos los sueltos para $G$ chico. En la parte [1] no queda ningún $(G,c,m)$ sin caso. Hay 23,9 millones de desigualdades puntuales en aritmética exacta para $G\le60$, $c\le3G+12$ y $m,m'\le2c+7$, y 0 fallas. Las familias generales (U1), (U2), (La) y (Lb) las verifiqué también a mano para todo $c$; el peor estado es el que dice el texto.

## 2. Huecos a arreglar (ninguno fatal)

1. **Línea 57.** "todos los cortes se reducen a dos tipos" se afirma sin prueba. Conviene escribir la red con $t\to s$ y los cuatro casos de $X$ de arriba (5 líneas).
2. **Línea 59.** "$c<\mu\le n$" usa $\mu\le n$, que no está justificado. Sale de $p_i+2q_i\le p_i+q_i+r_i=1$, porque $q_i\le r_i$. Conviene agregarlo como (F0).
3. **Línea 50.** Conviene decir explícitamente que la ley conjunta es $P(\beta=b)\,w_b(\pi)$ y que hay que fijar $x_i=0$ para $i\in b$ en el politopo, para lo cual basta restringir a las coordenadas de $b^c$. Dicho así, queda claro que no hay problema de compatibilidad entre capas: $\pi$ se construye condicional a $\beta$.
4. **Línea 87.** "Si $m<G$, vale (U1)" es correcto pero innecesario: con $c\ge3G$, $m\ge c+1-G$ ya implica $m\ge 2G+1>G$. En cambio, el caso $m<G$ de (La) **sí** hace falta y no se menciona. Es cierto que $m'\ge c-G\ge 2G$ implica $m'\ge G$, así que $t=G$ es alcanzable, pero conviene decirlo.
5. **Líneas 89–92 y 101–115.** Los casos sueltos y los de $G$ chico, como (U) con $G\le2$ y (L) con $G\le3$, que quedan debajo de los $G_0$ de las familias, se apoyan sólo en la verificación por computadora. Son finitos, así que es legítimo, pero el texto debería decir "verificado en aritmética exacta por enumeración de estados" y no "se chequea".
6. **Línea 4.** "755 casos al azar" con LP: lo que respalda la prueba son los certificados, no el LP. Está bien como control, pero no habría que presentarlo como parte de la prueba.

## 3. Verificación independiente (parte [2]: LP sobre la ley conjunta)

LP de factibilidad sobre la ley de $(X_1,\dots,X_n)$ en $\{0,1,2\}^n$, restringida a $S\in\{\lfloor\mu\rfloor,\lceil\mu\rceil\}$ (o a $S=\mu$ si $\mu$ es entero), con $n\le6$ y pmf racionales. Las instancias adversariales son:
- $T=1+10^{-3}$, $1+10^{-6}$ o $1+10^{-9}$;
- $\mu=k\pm10^{-3}$, $k\pm10^{-6}$ o $k\pm10^{-9}$;
- $\mu$ entero;
- $\mu=k+\tfrac12$;
- vértices del conjunto de pmf no crecientes: $(1,0,0)$, $(\tfrac12,\tfrac12,0)$ y $(\tfrac13,\tfrac13,\tfrac13)$.

| Resultado | Instancias |
|---|---|
| Factibles, solución reconstruida y verificada en aritmética **exacta** | 1498 |
| Factibles sólo en float (residuo < 1e-9; la reconstrucción exacta del soporte falló por degeneración, no por infactibilidad) | 2 |
| Infactibles | **0** |

El mínimo de $T-1$ fue $10^{-9}$, y hubo 172 casos con $|\mu-\text{entero}|<10^{-3}$.

**Lema P con β arbitraria (parte [3]).** En 600 casos la ley de $\beta$ es un vértice aleatorio del politopo de leyes con $P(i\in\beta)=q_i$ y $|\beta|\in\{G,G+1\}$, que en general no es la de arcos. (U) y (L) valen en exacto para todo $J$ en los 600 casos. La holgura mínima es 0, así que las desigualdades son ajustadas pero se cumplen.

**Control (parte [4]).** Sin $r\ge p$, el mismo LP declara infactibles 57 de 300 casos. El detector funciona, y esto coincide con lo que dice la línea 123: la monotonía hace falta.

## 4. Los scripts del autor

- **`verifica_lema_P.py`** reimplementa la misma partición y chequea en exacto la desigualdad puntual de cada certificado sobre el mismo superconjunto de estados. Además lanza una excepción si algún $(G,c,m)$ queda sin regla, así que también verifica la exhaustividad para $G\le40$, $c\le3G+12$ y $m\le c+G+5$. El rango alcanza: para $m\ge c+1-G$ siempre aplica (U2), y para $m'\ge c-G$ siempre aplica (La).
  - Chequea lo que la prueba necesita del lado combinatorio.
  - No chequea las esperanzas de los átomos, ni la reducción de Hoffman, ni la construcción en dos capas. Eso está en papel, y lo verifiqué arriba.
  - Lo corrí con $G\le15$ y pasa.
- **`verifica_lema_P_simbolico.py`** prueba las 9 familias paramétricas para todo $G\ge G_0$, tratándolas como polinomios en $G$ con coeficientes no negativos tras el corrimiento $G=G_0+y$.
  - La reducción a los extremos de $s$ y $t$ es válida: en (U) el lado derecho menos la cota es cóncavo en $s$, y en (L) $W$ menos la cota es convexo en $t$.
  - Usa una condición más fuerte que la necesaria: pide que el certificado quede debajo de cada rama del $\min$ y encima de cada rama del $\max$. Eso es suficiente.
  - `minpol` falla con ruido si el orden de $m$ y $b$ no queda determinado, así que no puede dar un falso OK.
  - Los $G<G_0$ quedan a cargo de `verifica_lema_P.py`.
  - Las familias generales (U1), (U2), (La) y (Lb) **no** se chequean simbólicamente, y el mismo script lo dice. Las hice a mano y son correctas.
  - Corre y da OK.

**Conclusión sobre los scripts:** juntos, y con las familias generales hechas a mano, cubren todos los casos del Lema P. No verifican la parte analítica (Hoffman, átomos, construcción, límite); esa revisión está en la §1 de este documento.
