# R3: no singularidad del sistema (2.7) de Grigutis–Petkelis (arXiv:2607.11275, Conjetura 1)

**Autor:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, buscar literatura y hacer los chequeos numéricos.

**Estado:** prueba en papel de la Conjetura 1 **completa**, bajo las hipótesis del paper. §§0–5 tratan el caso $m_j\le0$ para todo $j$; §6 reduce el caso general (algún $m_j>0$, sistema reducido del Ejemplo 1 del paper) a ese por fusión de pasos. Incluye la cuenta de raíces (Paso 4), que el paper toma de su ref. [6]. La revisión independiente (`revision_R3.md`) dio por correctos los pasos 0–4 con seis correcciones menores, ya incorporadas (intento 11). §6 se escribió después de esa revisión, a partir de una sugerencia del revisor. Una segunda revisión independiente (`revision_R3_2.md`) lo dio por correcto, con correcciones menores ya incorporadas (intento 13). **La Conjetura 1 queda probada completa en papel, con revisión.** Chequeos numéricos: `experimentos/exp05`, `exp06`, `exp07`. No está en Lean; la parte analítica (álgebra de Wiener) sería costosa de formalizar.

---

## 0. Marco y enunciado

$X_1,\dots,X_N$ son independientes, con valores enteros, $X_j\ge m_j$ y $p^{(j)}_{m_j}=\mathbb P(X_j=m_j)>0$ (el soporte empieza en $m_j$). La sucesión es $N$-periódica en distribución, con $D=\sum_jm_j<0$, $\kappa:=-D$ y $\mathbb ES_N<0$, donde $S_N=X_1+\dots+X_N$. En §§0–5 suponemos además **$m_j\le0$ para todo $j$**: es el caso en que los bloques $A_j$ del paper, con $-m_{j-1}$ columnas, se leen literalmente. Si algún $m_j>0$, el paper usa el sistema reducido (Ejemplo 1): saca las incógnitas que son cero a priori, y siempre quedan exactamente $\kappa$. Ese caso se trata en §6.

Sea $\mathcal M_j=\max\{0,X_j,X_j+X_{j+1},\dots\}$ y $\pi^{(j)}_i=\mathbb P(\mathcal M_j=i)$. Las incógnitas son $\pi^{(j+1)}_i$, con $0\le i<-m_j$ y $j=1..N$: hay $\kappa$ en total. Índices cíclicos: $\pi^{(N+1)}=\pi^{(1)}$.

Para un vector $\pi=(\pi^{(j)}_i)$ cualquiera, sea

$$T_j(\pi;s)=s^{m_j}\sum_{i=0}^{-m_j-1}\pi^{(j+1)}_i\sum_{r=0}^{-m_j-1-i}s^{r+i}F_{X_j}(m_j+r),$$
$$R(\pi;s)=T_N(\pi;s)+\sum_{j=1}^{N-1}G_{X_N+X_1+\dots+X_{j-1}}(s)\,T_j(\pi;s).$$

Las filas de (2.7) son, para cada raíz $\alpha$ de $G_{S_N}(s)=1$ con $0<|\alpha|\le1$ y $\alpha\ne1$, la forma lineal $\pi\mapsto(1-\alpha)R(\pi;\alpha)$. Si $\alpha$ tiene multiplicidad $\mu$, se agregan las derivadas de orden $<\mu$, según la NOTE 1. La última fila es $\pi\mapsto R(\pi;1)=\sum_jT_j(\pi;1)$, que es el lado izquierdo de (2.6).

*Observación sobre el Lema 1 del paper.* Tal como está impreso, (2.5) pone el prefijo $G_{X_N+X_1+\dots+X_0}:=1$ en el término $j=1$. Con esa convención el lado izquierdo **no** se anula en las raíces para las probabilidades verdaderas (`exp06`: residuo de orden $10^{1}$). La convención de los bloques $B_j$ de la matriz (2.7) es la que vale (residuo $10^{-14}$): prefijo $1$ en $j=N$ y $G_{X_N+X_1+\dots+X_{j-1}}$ en $j\le N-1$. Es la $R$ de arriba. Se trata de una errata de índices en (2.5) y su convención. La prueba del propio Lema 1 (el vector fila (3.10)), la matriz (2.7) y el Ejemplo 3 usan la convención correcta. Con la impresa, la matriz del Ejemplo 3 sale singular (`revision_R3.md` §2).

**Teorema R3.** Bajo esas hipótesis, si $\pi\in\mathbb C^\kappa$ anula todas las filas de (2.7), entonces $\pi=0$. Es decir, el núcleo **complejo** es trivial. Hace falta trabajar sobre $\mathbb C$ porque las filas son complejas. Como el número de filas es $\kappa$ (Paso 4), la matriz de (2.7) es no singular.

## 1. Paso 0: las incógnitas parametrizan las soluciones del sistema armónico

Dado $\pi$, sea $c_{j+1}(y)=\sum_{i\le y}\pi^{(j+1)}_i$ para $0\le y<-m_j$ (la "cdf" de las incógnitas). Definimos funciones $g_j:\mathbb N_0\to\mathbb C$ por $g_{j+1}(y)=c_{j+1}(y)$ si $y<-m_j$ y por las relaciones

$$(\mathrm R_j)\qquad g_j(x)=\sum_{k=m_j}^{x}p^{(j)}_k\,g_{j+1}(x-k)\qquad(x\ge0,\ g_{N+1}=g_1).$$

Como $p^{(j)}_{m_j}>0$, $(\mathrm R_j)$ en $x$ despeja $g_{j+1}(x-m_j)$ a partir de $g_j(x)$ y de valores $g_{j+1}(y')$ con $y'<x-m_j$. Así quedan definidos todos los $g_{j+1}(y)$ con $y\ge-m_j$, y cada relación se usa exactamente una vez. El orden de cálculo está bien fundado. Se hace inducción en el nivel $y$ y, dentro de un nivel, en la cadena de índices con $m=0$. Para $y\ge-m_j$, el valor $g_{j+1}(y)$ se obtiene de $g_j(y+m_j)$ y de valores $g_{j+1}(y')$ con $y'<y$. Si $m_j<0$, $g_j(y+m_j)$ está en un nivel estrictamente menor. Si $m_j=0$, está en el mismo nivel pero con índice $j$, y se pasa a $j-1$, y así hacia atrás. Una cadena de índices consecutivos con $m=0$ tiene largo $<N$, porque $D<0$, así que termina en un índice con $m<0$ (nivel menor) o en un valor dado. Resulta una biyección lineal entre los vectores $\pi\in\mathbb C^\kappa$ y las familias $(g_j)$ que cumplen todas las $(\mathrm R_j)$. Para el $\pi$ verdadero, $g_j(x)=\mathbb P(\mathcal M_j\le x)$, porque $\mathcal M_j=\max(0,X_j+\mathcal M_{j+1})$.

## 2. Paso 1: identidad de generatrices

Sea $\widehat G_j(s)=\sum_{x\ge0}g_j(x)s^x$ (serie formal). $(\mathrm R_j)$ dice que $\widehat G_j$ es la parte de grado $\ge0$ de $G_{X_j}\widehat G_{j+1}$ (serie de Laurent con finitas potencias negativas). Su parte de grado negativo es

$$\sum_{x=m_j}^{-1}s^x\sum_{y=0}^{x-m_j}p^{(j)}_{x-y}\,g_{j+1}(y)=\sum_{i}\pi^{(j+1)}_i\sum_{x}s^xF_{X_j}(x-i)=T_j(\pi;s),$$

por suma por partes ($g=\sum_{i\le y}\pi_i$) y el cambio $x=m_j+r+i$. Entonces $\widehat G_j=G_{X_j}\widehat G_{j+1}-T_j$. Recorriendo el ciclo desde $j=N$:

$$\widehat G_N(s)\,\big(G_{S_N}(s)-1\big)=R(\pi;s)\qquad\text{(identidad de series de Laurent formales).}$$

(Para el $\pi$ verdadero, multiplicada por $1-s$, es (2.5) con la convención correcta.)

## 3. Paso 2: si $\pi$ está en el núcleo, $g_N(x)\to0$

Sean $P(s)=s^\kappa(G_{S_N}(s)-1)$ y $Q(s)=s^\kappa R(\pi;s)$. Ambas son series de potencias, y $P(0)=\mathbb P(S_N=D)=\prod_jp^{(j)}_{m_j}>0$. Como $X_j\ge m_j$ y $\mathbb ES_N<0$, todos los $\mathbb EX_j$ son finitos. Por lo tanto los coeficientes cumplen $\sum n|P_n|<\infty$ y $\sum n|Q_n|<\infty$: $T_j$ es un polinomio de Laurent y los prefijos son p.g.f. con media finita. En particular $P,Q\in W^+$ (series con coeficientes absolutamente sumables), y son $C^1$ en el disco cerrado $\overline{\mathbb D}$.

**(a) Ceros de $P$ en $\overline{\mathbb D}$.** Si $|\omega|=1$ y $P(\omega)=0$, entonces $\sum_k\mathbb P(S_N=k)\omega^k=1$ obliga a $\omega^k=1$ en todo el soporte, y $P'(\omega)=\omega^{\kappa-1}\mathbb ES_N\ne0$. Así, los ceros en el borde son simples, y entre ellos está $s=1$. Por el desarrollo de primer orden de una función $C^1$ en un convexo, esos ceros están aislados dentro de $\overline{\mathbb D}$. En el interior, $P$ es analítica y no nula ($P(0)\ne0$). Por compacidad, $P$ tiene finitos ceros en $\overline{\mathbb D}$: llamémoslos $\alpha$, con multiplicidades $\mu_\alpha$.

**(b) $Q$ se anula donde $P$.** Si $\pi$ anula las filas, $R(\pi;\cdot)$ y sus derivadas de orden $<\mu_\alpha$ se anulan en cada $\alpha\ne1$, porque $1-\alpha\ne0$; lo mismo vale para $Q=s^\kappa R$, ya que $\alpha\ne0$. En $s=1$ (cero simple), $Q(1)=R(\pi;1)=0$ por la última fila.

**(c) División en $W^+$.** Si $f\in W^+$ y $f(\alpha)=0$, entonces $f=(s-\alpha)q$ con $q_k=\sum_{n>k}f_n\alpha^{n-1-k}$. Si $|\alpha|<1$, $\|q\|_{\ell^1}\le\|f\|_{\ell^1}/(1-|\alpha|)$. Si $|\alpha|=1$, $\|q\|_{\ell^1}\le\sum_nn|f_n|$. Sean $\omega_1,\dots,\omega_d$ los ceros del borde (simples) y $B_\partial=\prod_l(s-\omega_l)$. Por fracciones simples, $1/B_\partial=\sum_l a_l/(s-\omega_l)$. Como $f\in\{P,Q\}$ se anula en cada $\omega_l$ y tiene primer momento finito, $f/B_\partial=\sum_la_l\,f/(s-\omega_l)\in W^+$: cada división usa sólo el primer momento de $f$, y no se encadenan divisiones por ceros del borde. Después se divide por los ceros interiores, repitiendo $\mu_\alpha$ veces, lo que no requiere momentos. Con $B(s)=\prod_\alpha(s-\alpha)^{\mu_\alpha}$ (todos los ceros en $\overline{\mathbb D}$) se obtienen $Q/B\in W^+$ y $U:=P/B\in W^+$. Además $U$ no se anula en $\overline{\mathbb D}$: fuera de los ceros de $B$ porque $P\ne0$ ahí; en un cero interior por la multiplicidad exacta; y en un cero del borde $\omega$, $U(\omega)=\lim_{s\to\omega}P(s)/B(s)=P'(\omega)/B'(\omega)\ne0$, porque $P$ es $C^1$ en $\overline{\mathbb D}$ y $B$ es un polinomio con cero simple en $\omega$. Por el lema de Wiener para $W^+$ (el espacio de ideales maximales de $\ell^1(\mathbb N_0)$ es $\overline{\mathbb D}$), $1/U\in W^+$, y entonces $H:=(Q/B)(1/U)\in W^+$.

**(d)** Como $P(0)\ne0$ y $\widehat G_NP=Q$ formalmente (Paso 1), $\widehat G_N=Q/P$ es el desarrollo de Taylor en $0$ de $H$. Luego $\sum_x|g_N(x)|<\infty$, y en particular $g_N(x)\to0$.

## 4. Paso 3: unicidad por primera entrada (Teorema G con el período como un paso)

Componiendo $(\mathrm R_N),(\mathrm R_1),\dots,(\mathrm R_{N-1})$ se obtiene

$$g_N(x)=\sum_{y\ge0}K(x,y)\,g_N(y)\qquad(x\ge0),$$

donde $K(x,y)=\mathbb P\big(x-X_N\ge0,\ x-X_N-X_1\ge0,\ \dots,\ x-S_N=y\big)$ (con $S_N$ en el orden $X_N,X_1,\dots,X_{N-1}$). $K$ es subestocástico, sube a lo sumo $\kappa$ por paso y $K(x,x+\kappa)=\prod_jp^{(j)}_{m_j}>0$: como todos los $m_j\le0$, el camino de saltos mínimos nunca baja de $x\ge0$.

El Teorema G (PRUEBA.md §9.1) vale con la misma prueba cuando el estado $0$ aparece a la derecha, o sea, para $f(u)=\sum_{k=0}^{u+\kappa}K(u,k)f(k)$: las sumas de $\sigma_j,\tau^{(r)}_j$ corren desde $i=0$ y las cotas no cambian. Da que, para $u\le n$, $v_u=\sum_{r<\kappa}c^{(r)}_{u,n}v_{n+r}$ con $c\ge0$ y $\sum_rc^{(r)}_{u,n}\le1$. Como toda solución es lineal en $v$,

$$|g_N(u)|\le\max_{0\le r<\kappa}|g_N(n+r)|\xrightarrow[n\to\infty]{}0 .$$

Luego $g_N\equiv0$. Entonces $g_{N-1}=[G_{X_{N-1}}\widehat G_N]_{\ge0}\equiv0$, y así sucesivamente, $g_j\equiv0$ para todo $j$. Por la biyección del Paso 0, $\pi=0$. $\blacksquare$

## 5. Paso 4: el sistema es cuadrado (cuenta de raíces sin citar [6])

Sea $\rho$ el número de filas: los ceros de $P$ en $\overline{\mathbb D}$ contados con multiplicidad, incluido $s=1$. Los pasos 0–3, que valen palabra por palabra sobre $\mathbb C$, prueban que la aplicación $\mathbb C$-lineal $\mathbb C^\kappa\to\mathbb C^\rho$ de las filas es inyectiva, luego $\rho\ge\kappa$. Para la otra desigualdad, sea $\lambda>1$ y $P_\lambda(s)=s^\kappa(G_{S_N}(s)-\lambda)$, una serie de potencias. En $|s|=1$ vale $|s^\kappa G_{S_N}(s)|\le1<\lambda=|\lambda s^\kappa|$, así que por Rouché $P_\lambda$ tiene exactamente $\kappa$ ceros en $\mathbb D$. Cuando $\lambda\downarrow1$:
- cada cero interior $\alpha$ de $P$, de multiplicidad $\mu$, atrae $\mu$ ceros de $P_\lambda$ (Hurwitz, en un disco chico alrededor de $\alpha$);
- cada cero del borde $\omega$ (simple, con $f=G_{S_N}-1$ y $f'(\omega)=\omega^{-1}\mathbb ES_N$) atrae un cero de $P_\lambda$ **dentro** de $\mathbb D$. Con $t=\lambda-1$ y $s_t=\omega(1+t/\mathbb ES_N)$, que cumple $|s_t|=1-t/|\mathbb ES_N|<1$, en la circunferencia $|s-s_t|=\varepsilon t$ (contenida en $\mathbb D$ si $\varepsilon<1/|\mathbb ES_N|$) vale $f(s)-t=f'(\omega)(s-s_t)+o(t)$ por ser $f$ de clase $C^1$ en $\overline{\mathbb D}$, y $|f'(\omega)(s-s_t)|=|\mathbb ES_N|\varepsilon t$ domina a $o(t)$. Rouché da un cero de $f-t$, y por lo tanto de $P_\lambda$, en ese disquito.

Los entornos son disjuntos, así que $\kappa\ge\rho$. Por lo tanto $\rho=\kappa$: la matriz (2.7) es cuadrada, y por los pasos 0–3 es no singular. Esto reprueba de paso la cuenta "$-D-1$ raíces en $|s|\le1$, $s\ne0,1$" que el paper toma de [6, Lema 4]. $\blacksquare$

**Comentarios.**
1. La prueba muestra algo más fuerte: el sistema de las raíces es equivalente a pedir que la solución armónica generada por $\pi$ tenga límite (cero en el caso homogéneo). Las filas de (2.7) eliminan exactamente los modos que no decaen.
2. Con soporte acotado ($X_j\le$ cte), el Paso 2 es elemental: $\widehat G_N=Q/P$ es racional y, si $Q$ anula los ceros de $P$ en $\overline{\mathbb D}$, todos sus polos están fuera del disco cerrado, así que los coeficientes decaen geométricamente.
3. Si algún $m_j>0$, el paper usa el sistema reducido; ver §6.

## 6. El caso general: algún $m_j>0$ (fusión de pasos)

**Sistema reducido.** Sea $L_k=\max(0,m_k,m_k+m_{k+1},\dots)$, el mínimo de $\mathcal M_k$. Vale $L_k=\max(0,m_k+L_{k+1})$, con índices cíclicos; está bien definido porque $D<0$. Entonces $\pi^{(k)}_i=0$ para $i<L_k$, y el sistema que usa el paper tiene incógnitas $\pi^{(k+1)}_i$ con $L_{k+1}\le i<-m_k$. Un bloque queda vacío si $-m_k\le L_{k+1}$, en particular si $m_k>0$. Las filas son las mismas formas $R(\pi;\alpha)$ y $R(\pi;1)$ restringidas a ese subespacio. Como $\max(0,-m_k-L_{k+1})=L_k-L_{k+1}-m_k$, sumando sobre el ciclo hay exactamente $\kappa$ incógnitas (observación del revisor). El número de filas es $\rho=\kappa$ por el Paso 4, que sólo depende de $P$. Basta entonces ver que el núcleo complejo es trivial.

**Las filas no dependen del punto base.** Para $\ell\in\{1..N\}$ sea $R_\ell=T_\ell+\sum_{k\ne\ell}G_{X_\ell+X_{\ell+1}+\dots+X_{k-1}}T_k$, con prefijos que recorren el ciclo desde $\ell$ hasta $k-1$. La $R$ de §0 es $R_N$. Vale $R_{\ell-1}=G_{X_{\ell-1}}R_\ell-T_{\ell-1}\,(G_{S_N}-1)$ como identidad algebraica de series de Laurent. Esto no usa las $g_j$, que con algún $m_j>0$ podrían no existir. En efecto, sea $P_{\ell,k}=\prod_{i=\ell}^{k-1}G_{X_i}$ (cíclico), así que $R_\ell=T_\ell+\sum_{k\ne\ell}P_{\ell,k}T_k$. Al multiplicar por $G_{X_{\ell-1}}$ hay tres casos. Si $k\notin\{\ell-1,\ell\}$, $G_{X_{\ell-1}}P_{\ell,k}=P_{\ell-1,k}$. Si $k=\ell$, $G_{X_{\ell-1}}=P_{\ell-1,\ell}$. Si $k=\ell-1$, $G_{X_{\ell-1}}P_{\ell,\ell-1}=G_{S_N}$. Por lo tanto $G_{X_{\ell-1}}R_\ell=R_{\ell-1}-T_{\ell-1}+G_{S_N}T_{\ell-1}$. En cada cero $\alpha$ de $P$ en $\overline{\mathbb D}$, $G_{X_{\ell-1}}(\alpha)\ne0$, porque $\prod_kG_{X_k}(\alpha)=1$. Además $G_{S_N}-1$ se anula en $\alpha$ con multiplicidad $\mu_\alpha$. Entonces $R_\ell$ se anula en $\alpha$ con orden $\ge\mu_\alpha$ si y sólo si $R_{\ell-1}$ también. En $s=1$, $R_{\ell-1}(1)=R_\ell(1)$. Por lo tanto **el núcleo del sistema no depende de la base $\ell$**: es el conjunto de $\pi$ con $R_\ell(\pi;\cdot)$ anulándose, con multiplicidad, en todos los ceros de $P$ en $\overline{\mathbb D}$.

**Fusión.** Sea $m_j>0$ y fusionemos $X_{j-1},X_j$ en $Z=X_{j-1}+X_j$ (período $N-1$; si $N=1$ no hay ningún $m_j>0$, porque $m_1=D<0$). $Z$ es independiente de los demás y su soporte empieza en $m_{j-1}+m_j$, con $\mathbb P(Z=m_{j-1}+m_j)=p^{(j-1)}_{m_{j-1}}p^{(j)}_{m_j}>0$. Tienen la misma $S_N$ (mismos $D$, $\kappa$, $\mathbb ES_N$, $P$ y raíces) y los mismos $L_k$ para $k\ne j$. En efecto, como $X_j\ge m_j>0$, la suma parcial que termina en $j-1$ es menor que la que termina en $j$, así que no cambia ningún máximo. En la posición de $Z$ (la de $k=j-1$), el $L$ fusionado es $\max(0,m_{j-1}+m_j+L_{j+1})=\max(0,m_{j-1}+L_j)=L_{j-1}$, porque $L_j=m_j+L_{j+1}$. El bloque de $Z$ tiene incógnitas $c_{j+1}(y)=\mathbb P(\mathcal M_{j+1}\le y)$ con $L_{j+1}\le y<-m_{j-1}-m_j$. El bloque $j-1$ original tiene $c_j(x)$ con $L_j\le x<-m_{j-1}$, y el bloque $j$ original es vacío. Usamos cdf en lugar de pmf, que es un cambio unitriangular. Definimos
$$\Phi:\ c_j(x)=\sum_{k\ge m_j}p^{(j)}_k\,c_{j+1}(x-k)\qquad(L_j\le x<-m_{j-1}).$$
Como $L_j=m_j+L_{j+1}$ (porque $m_j+L_{j+1}>0$), $\Phi$ es triangular entre los dos rangos de índices ($x=y+m_j$), con diagonal $p^{(j)}_{m_j}>0$, así que es invertible. Además manda "$c_{j+1}(y)=0$ para $y<L_{j+1}$" en "$c_j(x)=0$ para $x<L_j$". Con $C_{j+1}=\sum_{y<-m_{j-1}-m_j}c_{j+1}(y)s^y$, los coeficientes de grado $x<-m_{j-1}$ de $G_{X_j}C_{j+1}$ son exactamente $(\Phi c)_j(x)$, porque sólo usan $y\le x-m_j<-m_{j-1}-m_j$. Los de grado $x\ge-m_{j-1}$ no aportan a la parte negativa de $G_{X_{j-1}}\cdot(\cdot)$. Por lo tanto
$$T^{\mathrm{fus}}_Z=[G_ZC_{j+1}]_{<0}=[G_{X_{j-1}}\,(G_{X_j}C_{j+1})]_{<0}=T_{j-1}(\Phi c).$$
Tomamos base $\ell=j-1$ en el sistema original: $R_{j-1}=T_{j-1}+G_{X_{j-1}}T_j+\sum_{k\notin\{j-1,j\}}G_{X_{j-1}+X_j+\dots+X_{k-1}}T_k$. En el fusionado tomamos la base en $Z$: $R^{\mathrm{fus}}=T^{\mathrm{fus}}_Z+\sum_{k}G_{Z+X_{j+1}+\dots+X_{k-1}}T_k$. Los prefijos coinciden, porque $G_Z=G_{X_{j-1}}G_{X_j}$. El término $T_j$ original es $0$ (bloque vacío), y los demás $T_k$ coinciden. Luego $R^{\mathrm{fus}}(c;s)=R_{j-1}(\widetilde\Phi c;s)$ idénticamente, con $\widetilde\Phi=\Phi$ en el bloque y la identidad en el resto. Así, núcleo(original) $=\widetilde\Phi(\text{núcleo(fusionado)})$.

**Inducción.** Cada fusión baja $N$ en uno y conserva las hipótesis. Se fusiona mientras haya algún $m>0$. Termina, a lo sumo en $N=1$ con $m_1=D<0$, en una caminata con todos los $m\le0$. Ahí todos los $L_k=0$, el sistema reducido es el literal y, por §§0–5, su núcleo complejo es trivial. Por lo tanto el núcleo original es trivial y la matriz reducida, que es $\kappa\times\kappa$, es no singular. $\blacksquare$

**Teorema R3 (completo).** Bajo las hipótesis del paper (independencia, $N$-periodicidad, soporte que empieza en $m_j$, $D<0$, $\mathbb ES_N<0$), la matriz de (2.7), en la forma reducida que usa el paper cuando algún $m_j>0$, es cuadrada ($\kappa\times\kappa$) y no singular. Es la Conjetura 1 de Grigutis–Petkelis.

*Verificación (`exp07_caso_m_positivo.py`).* Tomé 60 casos al azar con algún $m_j>0$ ($N=2..4$, $m_j\in\{-3..2\}$). En todos, el sistema reducido es $\kappa\times\kappa$ y su solución coincide con las cdf verdaderas (error $<10^{-6}$). Lo mismo vale para el sistema fusionado hasta $m\le0$. El valor singular relativo mínimo es $1{,}8\cdot10^{-3}$, con 0 problemas.

## 7. Verificación numérica

- `exp05_grigutis_petkelis.py`: arma el sistema en la forma $R_1$, que es equivalente porque $R_N=G_{X_N}R_1-T_N(G_{S_N}-1)$ con $G_{X_N}(\alpha)\ne0$ en las raíces. Tomé 150 casos al azar con $N\in\{2,3\}$ y $m_j\in\{-3..0\}$. Resultados: el número de raíces en el disco es siempre $\kappa-1$; la solución del sistema coincide con $\mathbb P(\mathcal M_j\le y)$ calculada aparte por iteración de valores (error $<10^{-6}$); el valor singular mínimo relativo nunca es menor que $1{,}7\cdot10^{-4}$. Hubo 0 problemas.
- `exp06_lema1_convencion.py`: muestra la errata de índices del Lema 1 impreso (12 casos).
