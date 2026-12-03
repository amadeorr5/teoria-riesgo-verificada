# Lema: acoplamientos Σ-contramonótonos óptimos y la cota S ≥ 1

**Autor:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, hacer experimentos numéricos y redactar.
**Fecha:** 2026-12-02. **Estado:** Lemas 1–4 y 6 demostrados en papel. El Lema 5 está demostrado por enumeración exhaustiva finita (exp55). La Afirmación Z es conjetura. Sin Lean.
**Para qué sirve:** reduce la conjetura K3 (C3 con $L\le3$ y $\mu<3$) a probar que $S\le3$ en un acoplamiento óptimo bien elegido. Ver INTENTOS 30–35.

## Notación
- $X_1,\dots,X_n$ con valores en $\{0,1,\dots\}$, soportes finitos y marginales fijas.
- Un **acoplamiento** es una ley $\pi$ en el producto de los soportes con esas marginales. Se escribe $S(x)=\sum_i x_i$ y $S_I(x)=\sum_{i\in I}x_i$.
- $f_k(s)=(s-k)_+$ y $m_k=\min_\pi E_\pi f_k(S)$.

**Definición (Puccetti–Wang 2015).** $\pi$ es **Σ-contramonótono** (Σ-CM) si para todo par $x,y$ del soporte de $\pi$ y todo $I\subseteq[n]$ vale
$$\big(S_I(y)-S_I(x)\big)\big(S_{I^c}(y)-S_{I^c}(x)\big)\le 0 .$$

## Lema 1 (intercambio)
Sean $x\neq y$ en el soporte de $\pi$ e $I\subseteq[n]$. Se definen $x'=(y_I,x_{I^c})$ e $y'=(x_I,y_{I^c})$, y $0<\varepsilon\le\min(\pi(x),\pi(y))$. Entonces
$$\pi'=\pi-\varepsilon(\delta_x+\delta_y)+\varepsilon(\delta_{x'}+\delta_{y'})$$
es un acoplamiento con las mismas marginales. Además $S(x')+S(y')=S(x)+S(y)$, y para toda $\phi$ convexa
$$E_{\pi'}\phi(S)-E_\pi\phi(S)=\varepsilon\,[\phi(S(x'))+\phi(S(y'))-\phi(S(x))-\phi(S(y))].$$

*Prueba.* En cada coordenada $i$, el multiconjunto $\{x'_i,y'_i\}$ es igual a $\{x_i,y_i\}$, así que las marginales no cambian. La identidad de las esperanzas es directa. $\square$

**Consecuencia.** Sean $d=S_I(y)-S_I(x)$ y $d'=S_{I^c}(y)-S_{I^c}(x)$. Si $d>0$ y $d'>0$, el par nuevo de sumas, $\{S(x)+d,\ S(x)+d'\}$, queda estrictamente adentro del intervalo $[S(x),S(x)+d+d']$. Entonces:
- para $\phi$ convexa, $\phi(S(x'))+\phi(S(y'))\le\phi(S(x))+\phi(S(y))$;
- para $\phi(s)=s^2$ la desigualdad es estricta.

## Lema 2 (existencia de π*)
Fijado $k$, el conjunto $\Pi_k=\{\pi: E_\pi f_k(S)=m_k\}$ es un poliedro compacto y no vacío. Por lo tanto existe $\pi^*\in\Pi_k$ que minimiza $E_\pi S^2$ en $\Pi_k$. **Todo $\pi^*$ así es Σ-CM.**

*Prueba.* Si no fuera Σ-CM, habría $x,y,I$ con $d,d'>0$. El intercambio del Lema 1 no sube $E f_k(S)$, porque $f_k$ es convexa, así que $\pi'\in\Pi_k$. Pero baja estrictamente $E S^2$, lo que contradice la minimalidad. $\square$

## Lema 3 (S ≥ 1)
Si $\pi$ es Σ-CM y $T:=\sum_i P(X_i\ge1)>1$, entonces $S\ge1$ $\pi$-c.s.

*Prueba.* Supongamos que el vector $0$ está en el soporte, y sea $y\ne0$ otro punto del soporte. Si $y$ tuviera dos coordenadas no nulas $i\ne j$, con $I=\{i\}$ se obtiene
$$\big(S_I(y)-0\big)\big(S_{I^c}(y)-0\big)=y_i\cdot(S(y)-y_i)\ge y_i\,y_j>0,$$
que contradice la Σ-CM. Entonces todo punto del soporte tiene a lo sumo una coordenada no nula. Los eventos $\{X_i\ge1\}$ son disjuntos dos a dos, y por lo tanto $T=\sum_iP(X_i\ge1)=P(\exists i:X_i\ge1)\le1$, absurdo. $\square$

Nótese que el Lema 3 no usa monotonía de las marginales ni cotas en el soporte.

## Lema 4 (prohibición de intercambio con d = 1, para k = 2)
Sea $\pi^*$ como en el Lema 2 con $k=2$, y supongamos que $T>1$. Sean $x,y$ en el soporte con $S(x)=1$ y $S(y)\ge3$. Entonces **no existe** $I$ con $S_I(y)-S_I(x)=1$.

*Prueba.* El intercambio lleva las sumas $\{1,S(y)\}$ a $\{2,S(y)-1\}$, con $S(y)-1\ge2$. Para $f_2$ el cambio es
$$[0+(S(y)-3)]-[0+(S(y)-2)]=-1<0 .$$
Eso contradice $\pi^*\in\Pi_2$. $\square$

Por el Lema 3, ningún punto del soporte tiene $S=0$, así que el caso $S(x)=0$ no hace falta.

## Uso: reducción de K3
Sean marginales no crecientes en $\{0,..,3\}$, con $T>1$ y $\mu<3$. Si el soporte de $\pi^*$ (con $k=2$) está contenido en $\{S\le3\}$, entonces, como también $S\ge1$ (Lema 3):
- $E f_1(S)=\mu-1=m_1$;
- $E f_k(S)=0=m_k$ para $k\ge3$;
- $E f_2(S)=m_2$ por construcción;
- para $k\le0$ todos los acoplamientos dan lo mismo.

Entonces $\pi^*$ es la suma mínima en orden convexo (`cx_de_stoploss`). **Falta probar $S\le3$ en el soporte de $\pi^*$.**

## Lema 5 (catálogo de pares; demostrado, enumeración exhaustiva en exp55)
Sean $x,y$ con valores en $\{0,..,3\}$, $S(x)\le2<4\le S(y)$, que cumplen la condición Σ-CM. Entonces toda coordenada con $\delta_j=y_j-x_j>0$ tiene $\delta_j\ge S(y)-S(x)$. Módulo permutación hay **9 clases**, escritas como pares $(x_j,y_j)$ sobre las coordenadas no nulas:
- $S(x)=1$: $y=x+3e_i$, es decir $\{(1,1),(0,3)\}$;
- $S(x)=2$, $S(y)=4$: $\{(1,1),(1,0),(0,3)\}$, $\{(1,1),(1,1),(0,2)\}$, $\{(1,3),(1,1)\}$, $\{(2,0),(0,2),(0,2)\}$, $\{(2,1),(0,3)\}$, $\{(2,2),(0,2)\}$;
- $S(x)=2$, $S(y)=5$: $\{(1,1),(1,1),(0,3)\}$, $\{(2,2),(0,3)\}$.

Además $S(x)=0$ es imposible: forzaría $y$ con una sola coordenada no nula, de valor $\ge4$.

Las clases se pueden derivar a mano. Las coordenadas con $\delta_j\le0$ están en el soporte de $x$, y las que tienen $\delta_j>0$ tienen $y_j\ge2$. Por eso a lo sumo hay 4 coordenadas vivas, y la enumeración con $n\le5$ es exhaustiva.

## Lema 6 (caso $S_{\min}\le1$; DEMOSTRADO)
Sean pmf no crecientes en $\{0,..,3\}$ y $\pi^*$ un minimizante lexicográfico ($E f_2$, y luego $E S^2$). Si $\pi^*$ tiene un punto $x$ con $S(x)\le1$, entonces $S\le3$ en todo el soporte de $\pi^*$.

*Prueba.* Supongamos que existe $y$ con $S(y)\ge4$.
- $S(x)=0$ es imposible (Lema 5), así que $S(x)=1$, $x=e_m$, y por el Lema 5 todo punto con $S\ge4$ es de la forma $e_m+3e_i$.
- **Intercambio neutro.** Si $\pi$ es lexicográficamente óptimo y un intercambio de bloque **permuta** las dos sumas, el $\pi'$ resultante también es óptimo: tiene las mismas $E f_2$ y $E S^2$. Se toma $0<\varepsilon<\min(\pi(x),\pi(y))$ (desigualdad estricta), de modo que $\pi'$ conserva **todos** los puntos del soporte de $\pi$, incluidos $x$ e $y$, y agrega $x'$, $y'$; por el Lema 2 es Σ-CM.

(a) **$\{X_m=0\}\subseteq\{3e_j:\ j\ne m\}$.** Sea $w$ en el soporte con $w_m=0$ y $s=S(w)$. Se intercambia la coordenada $m$ entre $y=3e_i+e_m$ y $w$: las sumas $\{4,s\}$ pasan a $\{3,s+1\}$.
- Si $s\in\{0,1\}$, $E f_2$ baja ($2\to1$). (El caso $s=0$ da la misma mejora; por eso el Lema 6 no necesita $T>1$.)
- Si $s=2$, $E f_2$ queda igual y $\sum S^2$ baja ($20\to18$).
- Si $s=3$, el intercambio es neutro. Aparece entonces el punto $w+e_m$, con suma 4, junto a $x=e_m$; por el Lema 5, $w+e_m=e_m+3e_j$, o sea $w=3e_j$.
- Si $s\ge4$, el Lema 5 frente a $x$ exige $w_m=1$, absurdo.

(b) Sea $j\ne m$ con $\pi(3e_j)>0$. Entonces:
- **$\{X_j=1\}=\{e_j+e_m\}$.** Si $z_j=1$ y $S(z)\ge3$, el intercambio de la coordenada $j$ entre $x$ y $z$ tiene $d=1$ y está prohibido (Lema 4). Así que $S(z)\le2$. Además $z\ne3e_k$, de modo que $z_m\ge1$ por (a), y entonces $z=e_j+e_m$.
- **$\{X_j=2\}=\{2e_j+e_m\}$.** Si $z_j=2$, por (a) $z_m\ge1$, así que $S(z)\ge3$. La Σ-CM frente a $x$ con $I=\{j\}$ exige $(2-0)\,\big((S(z)-2)-1\big)=2\,(S(z)-3)\le0$, luego $S(z)=3$ y $z=2e_j+e_m$.

(c) **Conteo.** Sea $a=\sum_{j\ne m}\pi(3e_j)\ge P(X_m=0)$ por (a). Los puntos $x$, $y$, $e_j+e_m$ y $2e_j+e_m$ son distintos y todos tienen $X_m=1$. Por monotonía de cada $X_j$, $P(X_j=1)\ge P(X_j=3)\ge\pi(3e_j)$ y $P(X_j=2)\ge\pi(3e_j)$. Entonces
$$P(X_m=1)\ \ge\ \pi(x)+\pi(y)+\sum_j\big(P(X_j=1)+P(X_j=2)\big)\ \ge\ \pi(x)+\pi(y)+2a\ >\ a\ \ge\ P(X_m=0),$$
lo que contradice $P(X_m=0)\ge P(X_m=1)$. $\square$

La prueba sólo usa tres desigualdades de monotonía: $p_m(0)\ge p_m(1)$, $p_j(1)\ge p_j(3)$ y $p_j(2)\ge p_j(3)$.

## Reducción de K3 (estado)
Con $T>1$ y $\mu<3$, $\pi^*$ tiene $S\ge1$ (Lema 3) y algún punto con $S\le2$ (porque $\mu<3$).
- Si algún punto tiene $S=1$, el Lema 6 da $S\le3$ y K3 queda probado.
- Si no, $S\ge2$ c.s., y entonces $E f_2=\mu-2=m_2$ para **todo** acoplamiento con $S\ge2$. En ese caso $\pi^*$ minimiza $E S^2$ entre los acoplamientos con $S\ge2$.

Como entre leyes enteras $\ge2$ con media $\mu\le3$ el mínimo de $E S^2$ se alcanza **sólo** con soporte en $\{2,3\}$, **K3 se sigue del Lema 6 y de la siguiente afirmación.** Aplicada a $\pi^*$, que tiene $S\ge2$, la afirmación da un acoplamiento con $S\in\{2,3\}$. Ese acoplamiento tiene el menor $E S^2$ posible, así que $\pi^*$ también tiene que estar soportado en $\{2,3\}$.

**Afirmación Z (CONJETURA).** Sean pmf no crecientes en $\{0,..,3\}$ con $\mu\le3$. Si existe un acoplamiento con $S\ge2$ c.s., existe uno con $S\in\{2,3\}$.
- Evidencia: exp58 da 1221/1221 casos, incluida la versión general con soporte $\{0..L\}$ y $c\ge L-1$.
- MILP sobre marginales libres (exp56 y exp57): ningún $\pi^*$ con puntos $S\le2$ y $S\ge4$ a la vez, para $n\le4$.

## Lema 7 (caso $S_{\min}=2$, sub-casos C2 y C7; DEMOSTRADO)
Hipótesis: pmf no crecientes en $\{0,..,3\}$; $\pi^*$ lexicográfico con $S\ge2$ c.s.; $x=e_m+e_l$ en el soporte; y en el soporte un $y=x+2e_i$ (clase C2) o un $y=x+3e_i$ (clase C7). Esa situación es imposible.

**Herramienta.** Sea $y$ con $y_m\ge1$ y $w$ con $w_m=0$. El intercambio de la coordenada $m$ lleva las sumas $\{S(y),s\}$ a $\{S(y)-y_m,\ s+y_m\}$. Es una mejora estricta si las sumas nuevas caen estrictamente adentro, y es neutro si las permuta. En el caso neutro, el punto nuevo $w+y_me_m$ tiene que cumplir el catálogo del Lema 5 frente a $x$.

*Prueba del caso C2* ($y=e_m+e_l+2e_i$). En los conjuntos que siguen, $j$ recorre las coordenadas fuera de $\{m,l\}$.
- (α) $\{X_m=0\}\subseteq\{3e_k\ (k\ne m),\ e_l+2e_j,\ e_l+3e_j\}$.
  - $s=2$ es una mejora: $\{4,2\}\to\{3,3\}$.
  - $s=3$ es neutro, y el punto $w+e_m$, de suma 4, tiene que estar en el catálogo frente a $x$. Las opciones son $e_m+3e_j$, $x+2e_j$ y $e_m+3e_l$, que dan $w=3e_j$, $e_l+2e_j$ o $3e_l$.
  - $s\ge4$ con $w_m=0$: el catálogo frente a $x$ sólo deja $e_l+3e_j$.
- (α′) Lo mismo con $m$ y $l$ intercambiados.
- (β) $\{X_m=2\}=\{2e_m+e_l\}$.
  - Si $z_m=2$, la Σ-CM frente a $x$ prohíbe $S(z)\ge4$, porque $\delta_m=1<S(z)-2$.
  - Por (α′), $z_l\ge1$.
- (γ) $\{X_m=3\}\subseteq\{3e_m,\ 3e_m+e_l\}$, por la Σ-CM frente a $x$.
- (δ) $\{X_j=1\}=\{e_j+e_m+e_l\}$.
  - Frente a $x$, $S(z)\le3$.
  - Por (α) y (α′), $z_m,z_l\ge1$.

*Conteo.* Notación:
- $a_k=\pi(3e_k)$;
- $b_j=\pi(e_l+2e_j)$, $b'_j=\pi(e_m+2e_j)$;
- $c_j=\pi(e_l+3e_j)$, $c'_j=\pi(e_m+3e_j)$;
- $u_j=\pi(e_j+e_m+e_l)=P(X_j=1)$.

Por (α) y (α′),
$$P(X_m=0)+P(X_l=0)\le a_m+a_l+\textstyle\sum_j(2a_j+b_j+b'_j+c_j+c'_j).$$

Contando los puntos con un 1 en $m$ o en $l$ (estos son: $x$, que cuenta dos veces; $2e_l+e_m$; $2e_m+e_l$; los $e_m+2e_j$ y $e_m+3e_j$; los $e_l+2e_j$ y $e_l+3e_j$; y los $e_j+e_m+e_l$, que cuentan dos veces):
$$P(X_m=1)+P(X_l=1)\ge2\pi(x)+\pi(2e_m+e_l)+\pi(2e_l+e_m)+\textstyle\sum_j(b_j+b'_j+c_j+c'_j+2u_j).$$

Por monotonía y (β), (γ):
- $\pi(2e_m+e_l)=P(X_m=2)\ge P(X_m=3)\ge a_m$, y lo simétrico para $l$;
- $u_j=P(X_j=1)\ge P(X_j=3)\ge a_j$.

Entonces $P(X_m=1)+P(X_l=1)\ge 2\pi(x)+P(X_m=0)+P(X_l=0)>P(X_m=0)+P(X_l=0)$, lo que contradice $p_m(0)\ge p_m(1)$ y $p_l(0)\ge p_l(1)$. $\square$

*Prueba del caso C7* ($y=x+3e_i$, suma 5). Con la coordenada $m$: si $s\le3$ hay mejora estricta ($\{5,s\}\to\{4,s+1\}$), y si $s=4$ el intercambio es neutro y $w+e_m$, de suma 5, tiene que ser $x+3e_j$. Además, el catálogo prohíbe puntos de suma 5 con $w_m=0$. Así que $\{X_m=0\}\subseteq\{e_l+3e_j\}$, y por simetría $\{X_l=0\}\subseteq\{e_m+3e_j\}$. Cada uno de esos puntos tiene un 1 en la otra coordenada, de modo que
$$P(X_m=1)+P(X_l=1)\ge2\pi(x)+2\pi(y)+P(X_m=0)+P(X_l=0),$$
lo que es absurdo. $\square$

**Falta** (para cerrar la Afirmación Z por esta vía): las clases C1, C3 (con $x=e_m+e_l$) y C4, C5, C6, C8 (con $x=2e_m$).
- Con $n=4$, C4 y C8 se cierran con conteo sobre el soporte posible (exp62), aunque para justificar ese soporte hacen falta ciclos de 3 puntos.
- C1, C3, C5 y C6 no se cierran sólo con pares (exp63): hacen falta ciclos de 3 o más puntos.

Para $n\le4$ la propiedad GAP(3,2), y con ella K3, está verificada por MILP sobre marginales libres (exp56, exp57), en aritmética de punto flotante.

## Lema 8 (caso $S_{\min}=2$, todas las clases; DEMOSTRADO con verificación mecánica finita)
**Enunciado.** Sean pmf no crecientes en $\{0,..,3\}$, con $n$ arbitrario, y $\pi^*$ lexicográfico con $S\ge2$ c.s. Entonces $\pi^*$ no puede tener a la vez un punto con $S=2$ y otro con $S\ge4$.

**Plantilla de la prueba.** Supongamos que $x$ (con $S(x)=2$) e $y$ (con $S(y)\ge4$) están en el soporte. Por el Lema 5, el par $(x,y)$ está en una de 8 clases. Todo punto del soporte cumple $2\le S\le5$: lo primero por hipótesis, lo segundo por el Lema 5 frente a $x$.

*Abstracción independiente de $n$.*
- Las coordenadas **especiales** son las de $x$, las de $y$ y las de los puntos que la búsqueda agrega.
- Las **genéricas** son todas las demás, en cualquier cantidad.
- Un **tipo** es un par (valores en las especiales, multiconjunto de valores no nulos en genéricas distintas). Como $S\le5$, hay finitos tipos.
- Llamamos **presentes** a los puntos concretos que se suponen en el soporte.

*Elección de $\bar\pi$ (corrección de la revisión, `revision_K3.md`).* El conjunto de acoplamientos lexicográficamente óptimos es una cara $F$ del politopo de acoplamientos (se minimiza un objetivo lineal, $E f_2$, y luego otro, $E S^2$, sobre la cara anterior). Se fija $\bar\pi$ en el **interior relativo** de $F$. Su soporte es la unión de los soportes de todos los óptimos: $\mathrm{supp}(\pi')\subseteq\mathrm{supp}(\bar\pi)$ para todo $\pi'\in F$. Todas las hipótesis de la búsqueda («$x$ es presente», «ningún punto es de tipo $t$») se refieren a **$\bar\pi$**. Como $\mathrm{supp}(\pi^*)\subseteq\mathrm{supp}(\bar\pi)$ para cualquier $\pi^*$ óptimo, si $\pi^*$ tiene a $x$ e $y$ en su soporte, también los tiene $\bar\pi$; y la conclusión del Lema 8 para $\bar\pi$ (no hay a la vez $S=2$ y $S\ge4$) pasa a todo $\pi^*$ por inclusión de soportes.

*Reglas.* Todas se aplican a $\bar\pi$.
- Por qué esto basta para R3 y R4: un intercambio neutro con $0<\varepsilon<\min$ lleva de $\bar\pi$ a otro óptimo $\pi'\in F$; los puntos nuevos de $\pi'$ están entonces en $\mathrm{supp}(\bar\pi)$, de modo que deben respetar **todas** las exclusiones, también las de rama, que son hipótesis sobre $\bar\pi$. Sin esta elección, las exclusiones de rama no se trasladan a $\pi'$ y 10 de las 29 hojas quedarían sin justificar (variante D′ de la revisión).
- **R1.** Un tipo que, con algún presente, admite un intercambio de bloque que mejora $(E f_2, E S^2)$ queda excluido (Lema 1).
- **R2.** Lo mismo con reordenamientos de un tipo y dos presentes (ciclos de 3 puntos).
- **R3.** Si un intercambio entre $t$ y un presente es neutro (con $0<\varepsilon<\min$), el $\pi'$ resultante es óptimo, así que sus dos puntos nuevos están en $\mathrm{supp}(\bar\pi)$. Si alguno de ellos está excluido (por R1–R3 o por una hipótesis de rama), $t$ también.
- **R4.** Los presentes se cierran por intercambios neutros entre ellos (con $0<\varepsilon<\min$; los puntos nuevos están en $\mathrm{supp}(\bar\pi)$). Una mejora entre presentes (pares, ciclos de 3 o de 4) cierra la rama.

*Hoja: certificado de Farkas.* Se buscan multiplicadores $\lambda\ge0$ para dos familias de desigualdades:
- en cada coordenada especial $c$: $p_c(v)\ge p_c(v+1)$, con $v=0,1,2$;
- en las genéricas, agregadas: $\sum_j[p_j(v)-p_j(v+1)]\ge0$, **sólo con $v=1,2$**. Con $v=0$ aparecería un término proporcional a la cantidad de genéricas.

La suma ponderada de esas desigualdades es $\sum_t\pi_t\,\mathrm{col}(t)\ge0$, donde $\mathrm{col}(t)$ depende sólo del tipo. Si $\mathrm{col}(t)\le0$ para todo tipo permitido y la suma de las columnas de los presentes es $\le-1$, se llega a $0\le\sum_t\pi_t\mathrm{col}(t)<0$, absurdo, porque los presentes tienen masa positiva. El certificado $\lambda$ se reconstruye y se verifica en aritmética **exacta** (racionales).

*Ramificación.* Si no hay certificado, se elige un tipo $t$ y se separa en dos ramas, que cubren todos los casos:
- (a) ningún punto del soporte es de tipo $t$;
- (b) un punto de tipo $t$ está presente, y sus coordenadas genéricas pasan a ser especiales nuevas: basta con nombrarlas, porque cada coordenada tiene una pmf arbitraria no creciente y las reglas no distinguen coordenadas.

**Verificación** (`experimentos/exp65_prueba_ciclos.py`; registro de hojas en `exp65_registro.txt`). Las 8 clases cierran, con 50 nodos y 29 hojas en total, todas por certificado exacto. El registro se regeneró el 2026-12-02 con la versión actual del motor (mismos 50 nodos y 29 hojas; cada $\lambda$ trae ahora $3K+4$ entradas: las dos últimas son los multiplicadores de media, nulos en K3). Las hojas usan exclusiones de rama dentro de R3, lo que es válido por la elección de $\bar\pi$.

| Clase | Nodos | Hojas |
|---|---|---|
| C2, C7, C4, C8 | 1 cada una | 1 cada una |
| C5 | 5 | 3 |
| C6 | 11 | 6 |
| C1 | 15 | 8 |
| C3 | 15 | 8 |

**Controles** (exp66):
- *Solidez de R1–R3:* en $\pi^*$ reales de instancias al azar con $n\le5$, ningún punto del soporte queda excluido. Se tomaron como presentes dos puntos del soporte, como especiales sus coordenadas y como genéricas las demás.
- *Control negativo:* con monotonía débil (sólo $p(0)\ge p(1)$), donde GAP es falsa (exp56), el motor deja C6 y C4 abiertas, como debe.

## Teorema K3 (DEMOSTRADO; prueba asistida por computadora en el Lema 8)
Sean pmf no crecientes en $\{0,1,2,3\}$ con $T>1$ y $\mu<3$. Entonces existe el mínimo en orden convexo de $S=\sum X_i$ entre todos los acoplamientos, y está soportado en $\{1,2,3\}$.

*Prueba.* Sea $\bar\pi$ en el interior relativo de la cara de acoplamientos lexicográficamente óptimos (ver Lema 8). Probamos que $\mathrm{supp}(\bar\pi)\subseteq\{S\in\{1,2,3\}\}$; como todo $\pi^*$ óptimo cumple $\mathrm{supp}(\pi^*)\subseteq\mathrm{supp}(\bar\pi)$, lo mismo vale para todo $\pi^*$. Por el Lema 3 aplicado a $\bar\pi$, $S\ge1$.
- Si $\bar\pi$ tiene un punto con $S=1$, el Lema 6 aplicado a $\bar\pi$ da $S\le3$.
- Si no, $S\ge2$ $\bar\pi$-c.s. Como $\mu<3$, hay un punto con $S=2$, y el Lema 8 (enunciado y probado para $\bar\pi$) da $S\le3$.

En los dos casos el soporte está en $\{1,2,3\}$, y por la sección "Uso", $\pi^*$ alcanza todos los $m_k$ a la vez. $\square$

Con el caso $T\le1$ (acoplamiento excluyente, `teorema_L2.md`), **C3 queda demostrada para $L\le3$ y $\mu<3$**.

## Vía μ ≥ 3 (en curso; `experimentos/exp67_mu_mayor_3.py`)
Sea $c=\lfloor\mu\rfloor\ge3$ y $\pi^*_c$ el lexicográfico $(E f_c,\ E S^2)$. Numéricamente $\pi^*_c$ está soportado en $\{c,c+1\}$ (exp60, 196/196). El plan tiene dos partes:
- **(G) GAP(3,c):** no hay a la vez puntos con $S\le c$ y con $S\ge c+2$. Como $\mu<c+1$, hay puntos con $S\le c$, así que (G) da $S\le c+1$.
- **(B) cota inferior:** si $S\le c+1$ en todo el soporte, no hay un punto con $S\le c-1$ junto con uno con $S=c+1$. Como $\mu\ge c$, eso da $S\ge c$.

Con (G) y (B), el soporte está en $\{c,c+1\}$, y una ley entera de dos puntos consecutivos es la mínima convexa entre las de esa media.

Se usa el mismo motor que en el Lema 8, con las raíces tomadas del catálogo de pares para el nivel $c$. Todas las hipótesis (presentes, exclusiones de rama, extremos) se refieren, como en el Lema 8, a $\bar\pi_c$ en el interior relativo de la cara lexicográficamente óptima para $(E f_c, E S^2)$. Con la opción "extremos" se toma $x$ de suma mínima e $y$ de suma máxima.

**Estado para $c=3$** (es decir, $\mu\in[3,4)$):
- (B): las 7 clases cierran.
- (G): 16 de 19 clases cierran. Quedan abiertas las tres con $x=3e_m$.

**Para $c$ general** la abstracción por tipos no es uniforme en $c$ (ver INTENTOS 47).
