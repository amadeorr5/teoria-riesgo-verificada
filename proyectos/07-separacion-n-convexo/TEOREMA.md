# 07 — La Conjetura 5.1 de Su–Guan–Zou–Hu es falsa para n = 4

Etiquetas: **[D]** demostrado en papel, **[L]** certificado en Lean, **[N]** numérico, **[C]** conjetura.

## 1. Definiciones (Su–Guan–Zou–Hu, arXiv:2610.37025, Defs. 2.1–2.2)

Para $X\in L^{n-1}$ sea $\bar F_X^{[n]}(t)=E(X-t)_+^{n-1}/(n-1)!$, la cola integrada de orden $n$.
- $X\le_{n\text{-wcx}}Y$ si $E X^k=E Y^k$ para $k=1,\dots,n-2$ y $\bar F_X^{[n]}\le\bar F_Y^{[n]}$ en todo $\mathbb R$.
- $X\le_{n\text{-cx}}Y$ si además $E X^{n-1}=E Y^{n-1}$.

**Conjetura 5.1 (Su–Guan–Zou–Hu).** Para $n>2$ y $X,Y\in L^{n-1}$: $X\le_{n\text{-wcx}}Y$ si y sólo si existe $Z\in L^{n-1}$ con $X\le_{(n-1)\text{-cx}}Z\le_{n\text{-cx}}Y$.

- Con $n=2$ es la separación clásica del orden convexo creciente.
- Con $n=3$ la prueban los autores (Thm. 4.1).
- Para $n\ge4$, los autores dicen que la prueba de Denuit–Liu–Meyer (IME 59, 2014) "contains notable gaps" y la dejan como conjetura.

**Lema 1 (la recíproca vale) [D].** Si $X\le_{(n-1)\text{-cx}}Z\le_{n\text{-cx}}Y$, entonces $X\le_{n\text{-wcx}}Y$.

*Prueba.* Para $W\in L^{n-1}$, por Fubini, $E(W-t)_+^{n-1}/(n-1)!=\int_t^\infty \bar F_W^{[n-1]}(s)\,ds$. El orden $X\le_{(n-1)\text{-cx}}Z$ da $\bar F_X^{[n-1]}\le\bar F_Z^{[n-1]}$ punto a punto, e integrando sobre $[t,\infty)$ queda $E(X-t)_+^{n-1}\le E(Z-t)_+^{n-1}$. Por $Z\le_{n\text{-cx}}Y$, además $E(Z-t)_+^{n-1}\le E(Y-t)_+^{n-1}$. Los momentos de orden $\le n-2$ coinciden a lo largo de la cadena. $\square$ (Esta dirección no se usa en el contraejemplo.)

Lo que está en juego es entonces la implicación "⇒".

## 2. El contraejemplo (n = 4)

$$X:\ P(X=0,2,3,4)=\tfrac3{50},\ \tfrac{11}{20},\ \tfrac1{100},\ \tfrac{19}{50};\qquad Y:\ P(Y=1,3,4,5)=\tfrac{111}{400},\ \tfrac{119}{200},\ \tfrac1{20},\ \tfrac{31}{400}.$$

**Teorema 1 [D, L].** $X\le_{4\text{-wcx}}Y$, y **no existe** ninguna variable aleatoria real $Z\in L^3$ con $X\le_{3\text{-cx}}Z\le_{4\text{-cx}}Y$. Por lo tanto la Conjetura 5.1 es falsa para $n=4$, incluso con $X$ y $Y$ no negativas, de soporte finito y con probabilidades racionales.

### 2.1 $X\le_{4\text{-wcx}}Y$

- $EX=EY=\tfrac{53}{20}$ y $EX^2=EY^2=\tfrac{837}{100}$. Además $EX^3=\tfrac{2899}{100}<EY^3=\tfrac{2923}{100}$, así que el orden no es 4-cx.
- Sea $d(t)=E(Y-t)_+^3-E(X-t)_+^3$.
  - Si $t\le0$, como los momentos de orden 1 y 2 coinciden, $d(t)=EY^3-EX^3=\tfrac{6}{25}>0$.
  - Si $t\ge5$, $d(t)=0$.
  - En cada $[j,j+1]$, $j=0,\dots,4$, $d$ es una cúbica cuyos coeficientes de Bernstein son $\ge0$, así que $d\ge0$. Sus mínimos son 0,18; 0,030; 0,0375; 0,0775 y 0.

  Esto está verificado en forma exacta (`exp04`, `exp06`) y en Lean (`orden_4wcx`).

### 2.2 No existe $Z$: certificado de Farkas

**Lema 2 (cola izquierda) [D].** Si $Z\le_{4\text{-cx}}Y$, entonces $E(t-Z)_+^3\le E(t-Y)_+^3$ para todo $t$.
*Prueba.* $(t-z)_+^3=(z-t)_+^3-(z-t)^3$. Los momentos de orden $\le3$ coinciden, así que $E(Z-t)^3=E(Y-t)^3$, y $E(Z-t)_+^3\le E(Y-t)_+^3$. $\square$

(En particular, $Z\in[\min Y,\max Y]=[1,5]$ c.s. Para eso alcanza con tomar $t=1$ y $t=5$.)

Sean $t_1=\tfrac{51}{50}$ y
$$\Psi(z)=\ell_0+\ell_1z+\ell_2z^2+\ell_3z^3+m_1(z-\tfrac52)_+^2+m_2(z-3)_+^2-\kappa_1(t_1-z)_+^3-\kappa_2(z-5)_+^3,$$
con $\ell=(\tfrac{99}{100},-\tfrac{9379}{5000},\tfrac{10753}{10000},-\tfrac{1947}{10000})$, $m_1=\tfrac{3069}{5000}$, $m_2=\tfrac{1931}{5000}$, $\kappa_1=300$ y $\kappa_2=1$.

1. **$\Psi\le0$ en todo $\mathbb R$** [D, L]. Usamos Bernstein exacto en 12 subintervalos de $[0,5]$ y coeficientes $\le0$ en $s\ge0$ para $z=-s$ y para $z=5+s$ (`exp07`; Lean `psi_nopos`).
2. **Sea $Z$ cualquiera con $X\le_{3\text{-cx}}Z\le_{4\text{-cx}}Y$.** Entonces:
   - $EZ^k=EY^k$ para $k\le3$;
   - $E(Z-t)_+^2\ge E(X-t)_+^2$, por el orden 3-cx;
   - $E(Z-5)_+^3\le E(Y-5)_+^3=0$;
   - $E(t_1-Z)_+^3\le E(t_1-Y)_+^3=\tfrac{111}{400}(\tfrac1{50})^3$, por el Lema 2.

   Por lo tanto
$$E\Psi(Z)\ \ge\ \sum_k\ell_kEY^k+m_1E(X-\tfrac52)_+^2+m_2E(X-3)_+^2-\kappa_1E(t_1-Y)_+^3-\kappa_2\cdot0\ =\ \tfrac{1467}{2000000}>0 .$$
3. Por el punto 1, $E\Psi(Z)\le0$, lo que es una contradicción. $\square$

**Lectura del certificado.** No hace falta toda la familia de restricciones. Alcanzan los tres momentos, dos desigualdades del orden 3-cx (en $t=\tfrac52$ y $t=3$) y el confinamiento de $Z$ en $[1,5]$ que impone el orden 4-cx. Por eso el obstáculo es claro: $X$ tiene un átomo en 0, por debajo del soporte de $Y$. El orden 3-cx empuja masa de $Z$ hacia la cola derecha de orden 2, el orden 4-cx impide que $Z$ salga de $[1,5]$, y con los tres momentos fijos las dos cosas son incompatibles.

## 3. Cómo se encontró [N]

- `exp01`/`exp02`: búsqueda con LP (HiGHS). $X$ se elige al azar en $\{0,\dots,N\}$ e $Y$ es un vértice del poliedro de las $Y$ que dominan a $X$ en el orden 4-wcx, impuesto con coeficientes de Bernstein. Luego se resuelve el LP de existencia de $Z$ en una grilla.
  - Con $N\le4$ no apareció ningún candidato en 300 pares.
  - Con $N=5,6$ hubo 12 y 14 candidatos en 200 pares.
- **Cuidado** con los primeros candidatos de `exp01`: imponer el orden sólo en una grilla de $t$ producía pares inválidos. Por eso se pasó a Bernstein. Además, redondear $X$ después de elegir $Y$ destruía la infactibilidad, así que en `exp04` $X$ es racional desde el principio e $Y$ es el vértice exacto.
- `exp04`: pares exactos, con infactibilidad en las grillas $K=8,32,64$. `exp05`: certificado de Farkas por LP dual, verificado en forma exacta. `exp06`/`exp07`: certificado con racionales chicos, válido en todo $\mathbb R$.

## 4. Qué sigue

- **$n\ge5$:** resuelto en §5–6. Con $n=6,8,10$ hay contraejemplos certificados en Lean. Con $n=5,7$ no se encontraron contraejemplos; el Teorema 4 muestra que con $n$ impar no hay certificado de Farkas.
- **Conjetura 5.2** [D, sin certificado Lean adicional]. El paper define $X\le_{(n,m)\text{-cx}}Y$ por $\bar F_X^{[n]}\le\bar F_Y^{[n]}$ en $\mathbb R$ y $EX^k=EY^k$ para $k=1,\dots,m$. Así, $(3,2)$-cx $=$ 3-cx, $(4,3)$-cx $=$ 4-cx y $(4,2)$-cx $=$ 4-wcx. El mismo par refuta:
  - **5.2(1) con $(n,m)=(4,2)$ y 5.2(2) con $(n,k,m)=(4,3,2)$.** Ambas son literalmente la 5.1 con $n=4$ (observado en la revisión independiente).
  - **5.2(1) con $(n,m)=(4,1)$.** Vale $X\le_{(4,1)\text{-cx}}Y$, porque es más débil que 4-wcx. Supongamos que existiera la cadena $X\le_{(2,1)}Z_1\le_{(3,2)}Z_2\le_{(4,3)}Y$. Entonces $EZ_1^2=EZ_2^2=EY^2=EX^2$. Pero $X\le_{\text{cx}}Z_1$ con segundos momentos iguales implica $Z_1\overset d=X$: en efecto, $\int_{\mathbb R}(\bar F^{[2]}_{Z_1}-\bar F^{[2]}_X)=\tfrac12(\operatorname{Var}Z_1-\operatorname{Var}X)=0$ con integrando continuo $\ge0$, y $\bar F^{[2]}$ determina la ley. Así quedaría $X\le_{3\text{-cx}}Z_2\le_{4\text{-cx}}Y$, que no existe por el Teorema 1.
  - **5.2(2) con $(n,k,m)=(4,3,1)$.** Supongamos $X\le_{(3,1)}Z\le_{(4,3)}Y$. Entonces $EZ^2=EY^2=EX^2$, así que $X\le_{(3,2)}Z$, es decir $X\le_{3\text{-cx}}Z\le_{4\text{-cx}}Y$, imposible.
  - En cambio, **5.2(2) con $(4,2,1)$** no se refuta: $Z=X$ sirve.
- **Denuit–Liu–Meyer (2014):** si su enunciado para $s=4$ coincide con 5.1 en variables no negativas (no pude leer el texto completo, que está detrás de un muro de pago), este contraejemplo también lo refuta. **[a verificar]**
- Una **caracterización correcta** de la implicación "⇒" para $n$ par: sigue abierta. La candidata $\operatorname{supp}X\subset[\min Y,\max Y]$ es **falsa** (Proposición 2, §5.1).

## 5. Resultados posteriores (02/12/2026)

**Revisiones independientes.** La 1ª ronda (`revision.md`, e54c697) cubre §1–2. La 2ª ronda (`revision_2.md`, 5b06e44) cubre §4–5: el par de §5.1, $n=6$, $n=8$, las reducciones de la Conj. 5.2 y el lema de confinamiento para $n$ par; también confirma que los archivos Lean son fieles. §6 todavía no fue revisada.

Herramientas:
- `experimentos/exp09_pipeline.py`, para $n$ general. Toma $X$ racional e $Y$ como vértice exacto del poliedro 4-wcx/$n$-wcx con Bernstein de grado $n-1$, filtra con el LP de $Z$ y busca un certificado de Farkas **global**:
  - $\Psi(z)=\sum_k\lambda_kz^k+\sum_t\mu_t(z-t)_+^{n-2}-\sum_t\nu_t(z-t)_+^{n-1}\le0$ en todo $\mathbb R$;
  - $\mathrm{val}=\sum_k\lambda_kEY^k+\sum_t\mu_tE(X-t)_+^{n-2}-\sum_t\nu_tE(Y-t)_+^{n-1}>0$.

  La verificación es exacta: Bernstein con subdivisión entre nodos, y en las colas $z=a-s$, $z=b+s$ con coeficientes en $s$ que son $\le0$.
- `experimentos/gen_lean_general.py` genera un archivo Lean con `momentos`, `orden_wcx` (para todo $t$), `psi_nopos` (para todo $z$) y `no_existe_Z` (para toda medida de probabilidad en $\mathbb R$ con $|z|^{n-1}$ integrable). Las desigualdades por tramos salen por `linarith` con las pistas de Bernstein $(z-a)^k(b-z)^{d-k}\ge0$.

El argumento de dualidad es el mismo que en §2.2: si $Z$ cumple $X\le_{(n-1)\text{-cx}}Z\le_{n\text{-cx}}Y$, entonces $E\Psi(Z)\ge\mathrm{val}>0\ge E\Psi(Z)$.

### 5.1 La "corrección" $\operatorname{supp}X\subset[\min Y,\max Y]$ no alcanza [D, L]

**Proposición 2.** Hay pares con $\operatorname{supp}X\subset[\min Y,\max Y]$ y $X\le_{4\text{-wcx}}Y$ para los que no existe $Z$ con $X\le_{3\text{-cx}}Z\le_{4\text{-cx}}Y$. Por ejemplo, en $\{0,\dots,6\}$:
$$X=(0,\tfrac{83}{1000},\tfrac{21}{250},\tfrac{537}{1000},\tfrac{7}{100},\tfrac{113}{500},0),\qquad Y=(\tfrac1{1000},0,\tfrac{1207}{3000},\tfrac{89}{4500},\tfrac{79}{150},0,\tfrac{113}{2250}).$$
- $EX=EY=\tfrac{409}{125}$ y $EX^2=EY^2=\tfrac{6011}{500}$, mientras que $EX^3=\tfrac{5998}{125}<EY^3=\tfrac{72461}{1500}$.
- $\operatorname{supp}X=\{1,\dots,5\}\subset[0,6]$.
- El certificado tiene $\mu$ en $t=\tfrac{13}4,\tfrac72,4,\tfrac{17}4$, $\nu$ en $t=\tfrac{11}4$ y $\mathrm{val}\approx1{,}07\cdot10^{-3}$.

Archivos: `exp09_cert_n4_hull_s1.json`, índice 0, y Lean `lean/Casco.lean` (compila sin `sorry`; axiomas estándar).

[N] En la búsqueda, con masa de $Y$ en los extremos $\ge\tfrac1{50}$ y $N\le7$ no apareció ningún ejemplo; con masa $\tfrac1{1000}$ sí. El contraejemplo de §5.2 ($n=6$) también cumple $\operatorname{supp}X\subset[\min Y,\max Y]=[0,9]$, con masa de $Y$ en 0 igual a $\tfrac{156}{11275}\approx0{,}014$.

### 5.2 $n=6$: la Conjetura 5.1 también es falsa [D, L]

**Teorema 3.** En $\{0,\dots,9\}$ sean
$$X=(\tfrac1{20},\tfrac4{25},\tfrac2{25},\tfrac{19}{100},\tfrac3{100},0,\tfrac{29}{100},0,\tfrac1{10},\tfrac1{10}),$$
$$Y=(\tfrac{156}{11275},\tfrac{12851}{45100},0,0,\tfrac{18159}{56375},0,\tfrac{441}{45100},\tfrac{11411}{45100},0,\tfrac{26229}{225500}).$$
Entonces:
- los momentos de orden 1–4 coinciden ($\tfrac{89}{20},\tfrac{2761}{100},\tfrac{19459}{100},\tfrac{29321}{20}$);
- $EX^5=\tfrac{230327}{20}<EY^5$;
- $X\le_{6\text{-wcx}}Y$;
- no existe $Z$ con $X\le_{5\text{-cx}}Z\le_{6\text{-cx}}Y$.

El certificado tiene $\mu$ en $t=\tfrac{11}2,\tfrac{23}4,\tfrac{29}4,\tfrac{15}2$, $\nu$ en $t=4$ y $\mathrm{val}\approx0{,}016$. Archivos: `exp09_cert_n6_libre_s3.json`, índice 7, y Lean `lean/ContraejemploN6.lean` (compila sin `sorry` en unos 80 s; axiomas estándar).

### 5.2bis $n=8$ [D, L]

En $\{0,\dots,11\}$ sean
$$X=(\tfrac1{25},\tfrac1{20},\tfrac{13}{50},\tfrac1{100},0,\tfrac1{10},0,\tfrac1{100},\tfrac{51}{100},0,\tfrac1{50},0),$$
$$Y=(\tfrac{621977}{22503950},\tfrac{1384513}{11251975},\tfrac{3182071}{33755925},\tfrac{214607}{1285940},0,0,0,\tfrac{269707}{1800316},\tfrac{16235623}{45007900},\tfrac{135549}{1800316},0,\tfrac{22471}{9644550}).$$
Entonces $X\le_{8\text{-wcx}}Y$, con los momentos $1$–$6$ iguales, y no existe $Z$ con $X\le_{7\text{-cx}}Z\le_{8\text{-cx}}Y$. El certificado tiene $\mu$ en $t=\tfrac{13}2,7$, $\nu$ en $t=\tfrac{11}2$, $\lambda_7=\tfrac{36}{8897}$ y $\mathrm{val}\approx0{,}044$. Archivos: `exp09_cert_n8_libre_s1.json`, índice 1, y Lean `lean/ContraejemploN8.lean`.

### 5.3 $n$ par contra $n$ impar [N, C]

**Búsquedas** (`exp08`: LP en punto flotante; `exp09`: exacta):

| $n$ | pares probados | resultado |
|---|---|---|
| 4 | — | contraejemplos con $N=5,6$ (§2, §5.1) |
| 6 | 450 ($N=9$) | 25 certificados exactos |
| 8 | 97 ($N=11$) | 3 certificados exactos; uno en Lean (`lean/ContraejemploN8.lean`, $\mathrm{val}\approx0{,}044$; compila sin `sorry` en unos 90 s) **[D, L]** |
| 5 | ~2500 ($N=5$–$12$, distintas dispersiones de $X$) | **ningún** certificado. Los pocos candidatos del LP flotante se vuelven factibles al ampliar la grilla de $Z$ hacia la izquierda, y el LP dual global, con nodos cada $1/6$, no da certificado |
| 7 | 150 ($N=10$) | ningún candidato |

**Mecanismo** [D para el soporte, N para el resto]:
- Si $n$ es par, $Z\le_{n\text{-cx}}Y$ obliga a $Z\in[\min Y,\max Y]$, con el argumento del Lema 2: $(t-z)_+^{n-1}=(z-t)_+^{n-1}-(z-t)^{n-1}$.
- Si $n$ es impar, sólo obliga a $Z\le\max Y$. Por abajo, $E(t-Z)_+^{n-1}\ge E(t-Y)_+^{n-1}$ no restringe nada.
- Experimento con $n=5$ y $N=6$, sobre 100 pares: si se restringe artificialmente $Z\ge0$, el 9 % de los pares queda infactible. Con $Z\ge-1$, ninguno. La libertad de poner masa a la izquierda del soporte es justo lo que falta en el caso par.

**Matiz (2ª revisión).** Con $n$ impar no hay cota de soporte por abajo, pero el momento $n-1$ (que es par) está fijo. Eso limita cuánta masa puede ir lejos a la izquierda: un átomo $\varepsilon$ en $-M$ aporta $\varepsilon M^{n-1}\le EY^{n-1}$.

**Conjetura 3 [C].** La Conjetura 5.1 vale para todo $n$ impar y falla para todo $n$ par $\ge4$. Para $n=3$ es el Teorema 4.1 de Su et al.

**Construcción para $n$ par general:** **[pendiente]**. Los ejemplos con $n=4,6,8$ (los tres en Lean) salen de la búsqueda; todavía no tengo una familia explícita.

## 6. Por qué la paridad importa (02/12/2026, **sin revisión independiente**)

Notación: $d=n-1$, $\Delta=EY^d-EX^d\ge0$, $D(t)=E(Y-t)_+^d-E(X-t)_+^d\ge0$, y $G_W(t)=E(W-t)_+^d$.

### 6.1 Con $n$ impar no hay certificados de Farkas [D]

**Teorema 4.** Sean $n\ge3$ impar (así $d$ es par) y $X\le_{n\text{-wcx}}Y$. Tomemos cualquier
$$\Psi(z)=\sum_{k=0}^{d}\lambda_kz^k+\sum_j\mu_j(z-t_j)_+^{d-1}-\sum_j\nu_j(z-s_j)_+^{d},\qquad \mu_j,\nu_j\ge0,$$
con finitos términos, tal que $\Psi\le0$ en todo $\mathbb R$. Entonces
$$\mathrm{val}:=\sum_k\lambda_kEY^k+\sum_j\mu_jE(X-t_j)_+^{d-1}-\sum_j\nu_jE(Y-s_j)_+^{d}\ \le\ 0.$$
Es decir: el tipo de certificado que refuta la conjetura para $n=4,6,8,10$ **no puede existir** si $n$ es impar.

*Prueba.*
1. Restando $E\Psi(X)$ y usando que los momentos de orden $0,\dots,d-1$ coinciden:
$$\mathrm{val}=E\Psi(X)+\lambda_d\Delta-\sum_j\nu_jD(s_j).$$
2. $E\Psi(X)\le0$, porque $\Psi\le0$.
3. $\nu_jD(s_j)\ge0$, porque $D\ge0$.
4. Para $z<\min_j\min(t_j,s_j)$ todas las partes positivas se anulan, y queda $\Psi(z)=\sum_k\lambda_kz^k$. Como $d$ es par, si $\lambda_d>0$ entonces $\Psi(z)\to+\infty$ cuando $z\to-\infty$, lo que contradice $\Psi\le0$. Por lo tanto $\lambda_d\le0$, y $\lambda_d\Delta\le0$.

Sumando los tres términos, $\mathrm{val}\le0$. $\square$

**Contraste con $n$ par.** Ahí $d$ es impar, así que $\Psi\le0$ en $-\infty$ obliga a $\lambda_d\ge0$, y el término $\lambda_d\Delta>0$ es justamente la fuente de $\mathrm{val}>0$. Los cuatro certificados en Lean lo confirman:
- $n=4$: el término $-300(\tfrac{51}{50}-z)_+^3$ aporta $+300$ al coeficiente de $z^3$, que queda en $\approx299{,}8$;
- $n=4$ con la condición de soporte: $\lambda_3=\tfrac{347}{4999}$;
- $n=6$: $\lambda_5=\tfrac{167}{9287}$;
- $n=8$: $\lambda_7=\tfrac{36}{8897}$.

Todos son $>0$. Para que $\lambda_d>0$ sea compatible con $\Psi\le0$ hace falta el confinamiento $Z\ge\min Y$, que es exactamente el mecanismo del Lema 2.

**Lo que el Teorema 4 no da** **[C]**. Que no exista ningún certificado no implica todavía que $Z$ exista. Pasar de una cosa a la otra requiere un teorema de dualidad sin salto para este problema semi-infinito, con $Z$ no acotada por abajo. La intuición del Teorema 4 es que el "$Z$ óptimo" es $X$ más una masa infinitesimal en $-\infty$ que aporta $\Delta$ al momento $d$: el término $\varepsilon\,\delta_{-M}$ con $\varepsilon M^d\to\Delta$ suma $\Delta$ al momento par $d$ y $O(M^{-1})$ a los demás. Si ese ínfimo no se alcanza, podría haber huecos de dualidad.
- Numéricamente [N], con $n=5$, el LP de $Z$ con $Z\ge-1$ fue factible en todos los pares probados. Hay pares en los que $Z$ necesita salir por abajo del soporte, pero no hasta $-\infty$.
- **Pendiente:** probar la existencia, por ejemplo así: (i) en $[-M,b]$ el problema es compacto y vale la dualidad de Farkas con certificados en $[-M,b]$; (ii) adaptar el paso 4 de la prueba a $[-M,b]$ con $M$ grande, que es donde está la dificultad.

### 6.2 Lema del toque (cualquier $n\ge4$) [D]

**Lema 5.** Sea $Z$ cualquier variable con $X\le_{(n-1)\text{-cx}}Z\le_{n\text{-cx}}Y$, y sea $H=G_Z-G_X$. Entonces:
- $H$ es no creciente, $0\le H\le D$, $H(-\infty)=\Delta$ y $H(+\infty)=0$;
- si $D(t_0)=0$, entonces $Z$ y $X$ tienen la misma ley en $(t_0,\infty)$, y $\sigma=P_Z-P_X$ vive en $(-\infty,t_0]$, con $\sigma^-\le P_X$, momentos $0,\dots,d-1$ nulos y momento $d$ igual a $\Delta$;
- en particular, si $\Delta>0$, $D(t_0)=0$ y $P_X$ restringida a $(-\infty,t_0]$ es a lo sumo un átomo, **no existe $Z$**.

*Prueba.*
1. **$H$ es no creciente.** $-H'(t)/d=E(Z-t)_+^{d-1}-E(X-t)_+^{d-1}\ge0$, por el orden $(n-1)$-cx.
2. **Límites.** Para cualquier $W\in L^d$, $G_W(t)-E(W-t)^d=E[(t-W)_+^d]\cdot(-1)^{d+1}\to0$ cuando $t\to-\infty$, por convergencia dominada: $(t-W)_+^d\le|W|^d$ si $t\le0$, y tiende a $0$ puntualmente. Como los momentos $1,\dots,d-1$ de $Z$ y $X$ coinciden, $E(Z-t)^d-E(X-t)^d=EZ^d-EX^d=\Delta$ para todo $t$, así que $H(t)\to\Delta$ cuando $t\to-\infty$. Además $H(+\infty)=0$ (también por convergencia dominada). Como $H$ es no creciente, $H\ge0$.
3. **$H\le D$.** Equivale a $G_Z\le G_Y$, que es el orden $n$-cx.
4. **Si $D(t_0)=0$.** Entonces $H(t_0)=0$, y por monotonía $H=0$ en $[t_0,\infty)$. Derivando $d-1$ veces (las funciones $G_W$ son $C^{d-1}$), $E(Z-t)_+-E(X-t)_+=0$ en $(t_0,\infty)$, y la derivada lateral derecha da $\bar F_Z(t)=\bar F_X(t)$ para todo $t>t_0$.
5. **Propiedades de $\sigma$.** Por el paso 4, $\sigma$ no tiene masa en $(t_0,\infty)$. Además $\sigma^-\le P_X$, porque $P_Z\ge0$. Sus momentos de orden $0,\dots,d-1$ se anulan porque los de $Z$ y $X$ coinciden, y su momento $d$ es $\Delta$.
6. **Caso de un solo átomo.** Si $P_X|_{(-\infty,t_0]}=p\,\delta_{x_1}$, entonces $\sigma=\rho-\alpha\delta_{x_1}$ con $\rho\ge0$, y $\rho$ tiene masa, media y segundo momento iguales a los de $\alpha\delta_{x_1}$ (se usa $d-1\ge2$). Una medida positiva con varianza nula es un átomo, así que $\rho=\alpha\delta_{x_1}$ y $\sigma=0$. Eso contradice $\Delta>0$. Si $P_X|_{(-\infty,t_0]}=0$, entonces $\sigma\ge0$ con masa 0, y otra vez $\sigma=0$. $\square$

[N] Busqué pares con esa configuración: $X$ con un solo átomo por debajo de $t_0$, $D(t_0)=0$ y $X\le_{n\text{-wcx}}Y$, para $n=4,5,6$, $t_0$ entero y $Y$ en enteros o semienteros, con $D\ge0$ impuesto por Bernstein ($r=1$, $e=0$; `exp10_toque.py`). El LP de $Y$ fue **siempre infactible**. Para $n$ par esto sólo refleja lo restringido de la grilla: el Teorema 6 (§7) construye esas configuraciones fuera de ella.

### 6.3 Familia explícita para todo $n$ par: **no lograda** [pendiente]
- **Lo que no funciona** [N]. Con $Y$ "determinada" en $[\min Y,\max Y]$ (en la frontera del espacio de momentos, como dos átomos en los extremos con $n=4$, o tres átomos con $n=6$), $Z$ queda forzada a ser $Y$. Pero entonces el LP no encontró ningún $X\le_{n\text{-wcx}}Y$ que viole $X\le_{(n-1)\text{-cx}}Y$: la violación máxima fue $\approx10^{-13}$.
- **Lo que hay.** Contraejemplos certificados con $n=4,6,8$ (Lean), y con $n=10$ (`exp09_cert_n10_libre_s1.json`, índice 0; Lean `lean/ContraejemploN10.lean`, sin `sorry`, con `maxHeartbeats` en 4000000; unos 2 min). Todos salen de la misma tubería.

## 7. La Conjetura 5.1 es falsa para **todo** $n$ par $\ge4$ (02/12/2026, **sin revisión independiente**)

**Teorema 6 [D].** Para cada $n\ge4$ par hay $X,Y$ acotadas, con $X\le_{n\text{-wcx}}Y$, para las que no existe ninguna $Z$ con $X\le_{(n-1)\text{-cx}}Z\le_{n\text{-cx}}Y$.

*Construcción.* Sea $d=n-1$, que es impar y $\ge3$. Fijemos $p>0$ (se elige chico más abajo) y
$$q=2^{d-1}p,\qquad P(t)=p\Big[\tfrac12+2^{d-1}\big(t-\tfrac12\big)^d-t^d\Big].$$

1. **Propiedades de $P$.**
   - $P(1)=p[\tfrac12+\tfrac12-1]=0$.
   - $P'(t)=pd\,t^{d-1}\big[\big(\tfrac{t-1/2}{t/2}\big)^{d-1}-1\big]$, así que $P'(1)=0$, y $P'(t)>0$ para $t>1$ porque $\tfrac{t-1/2}{t/2}=2-\tfrac1t>1$. Por lo tanto $P>0$ en $(1,\infty)$.
2. **Corte suave.** Sea $\varphi\in C^{d-1}(\mathbb R)$ polinomial a trozos y no creciente, con $\varphi=1$ en $(-\infty,2]$ y $\varphi=0$ en $[3,\infty)$. Por ejemplo, $\varphi(t)=1-I(t-2)$ en $[2,3]$, con $I$ el polinomio de grado $2d-1$ que vale $0$ en $0$, $1$ en $1$ y tiene derivadas $1,\dots,d-1$ nulas en ambos extremos.
   - Sea $S=P\varphi$ en $[1,\infty)$. Entonces $S\ge0$, $S=P$ en $[1,2]$, $S=0$ en $[3,\infty)$, $S\in C^{d-1}$, y $S^{(d)}$ es de variación acotada.
   - Sea $\omega=\tfrac{(-1)^{d+1}}{d!}\,dS^{(d)}$, una medida con signo soportada en $[2,3]$. Integrando por partes $d+1$ veces, $S(t)=\int(z-t)_+^d\,d\omega(z)$ para $t\ge1$.
   - Para $t\le2$, $\int(z-t)^d\,d\omega$ es un polinomio de grado $d$ que coincide con $P$ en $[1,2]$, así que coincide con $P$ en todo $\mathbb R$.
   - Como $\omega$ escala con $p$, para $p$ chico vale $\omega^\pm(\mathbb R)\le\tfrac12$ y $q\le\tfrac12$.
   - Ponemos
   $$X=p\,\delta_0+\omega^-+c_X\,\delta_4,\qquad Y=q\,\delta_{1/2}+\omega^++c_Y\,\delta_4,$$
   con $c_X=1-p-\omega^-(\mathbb R)\ge0$ y $c_Y=1-q-\omega^+(\mathbb R)\ge0$. De hecho $c_X=c_Y$, porque $c_Y-c_X=p-q-(\omega^+-\omega^-)(\mathbb R)=p-q-m_0(\omega)=0$ (punto 3 con $k=0$). La masa común en 4 es la misma para las dos leyes.
3. **Momentos.** Comparando los coeficientes de $(-t)^{d-k}$ en $\int(z-t)^d\,d\omega=P(t)$, y usando que $d$ es impar, sale
$$m_k(\omega)=p\,0^k-q\,2^{-k}\quad(k=0,\dots,d-1),\qquad m_d(\omega)=\tfrac p2-q\,2^{-d}.$$
   Entonces $EY^k-EX^k=q2^{-k}-p0^k+m_k(\omega)=0$ para $k\le d-1$, y la masa total da 1. Además $\Delta=EY^d-EX^d=\tfrac p2>0$.
4. **$D\ge0$ y $D(1)=0$.** Con $d$ impar, $(w-t)_+^d=(w-t)^d+(t-w)_+^d$, así que $D(t)=\Delta+L_Y(t)-L_X(t)$, con $L_W(t)=E(t-W)_+^d$.
   - Para $t\le1$ sólo cuentan los átomos $0$ y $\tfrac12$: $D(t)=\tfrac p2+q(t-\tfrac12)_+^d-p\,t_+^d$.
   - Si $t\le0$, $D=\tfrac p2>0$.
   - Si $0\le t\le\tfrac12$, $D=p(\tfrac12-t^d)>0$.
   - Si $\tfrac12\le t\le1$, $D=P(t)$. Ahí $P'(t)\le0$ (la misma cuenta del punto 1 con $2-\tfrac1t\le1$) y $P(1)=0$, así que $D\ge0$.
   - Para $t\ge1$, $D(t)=\int(z-t)_+^d\,d(\omega^+-\omega^-)=S(t)\ge0$ (la masa común en 4 se cancela).
   - Por lo tanto $X\le_{n\text{-wcx}}Y$ y $D(1)=0$.
5. **No existe $Z$.** $P_X$ restringida a $(-\infty,1]$ es el átomo $p\,\delta_0$, porque $\omega^-$ vive en $[2,3]$. Por el Lema 5 (con $t_0=1$, $\Delta>0$ y $n\ge4$), no existe $Z$. $\square$

**Versión discreta con racionales [D, verificada en forma exacta, `exp11_familia_par.py`].** En lugar de $\varphi$ se usan nodos $k_j=2+j$, $j=0,\dots,d$. Se toma $S=P-\sum_jc_j(t-k_j)_+^d$, con los $c_j$ que hacen $S\equiv0$ para $t\ge k_d$, y $\omega=\sum_j(-c_j)\,\delta_{k_j}$. La positividad de $S$ ya no es automática, así que la verifiqué en forma exacta (mínimo de $D$ por tramos, con raíces reales) para $n=4,6,8,10,12$, y en todos los casos se cumplen todas las hipótesis del Lema 5. Para $n=4$:
$$X=\{0:\tfrac1{256},\ 2:\tfrac{49}{768},\ 4:\tfrac{19}{256},\ 6:\tfrac{659}{768}\},\qquad Y=\{\tfrac12:\tfrac1{64},\ 3:\tfrac{55}{512},\ 5:\tfrac{29}{1536},\ 6:\tfrac{659}{768}\}.$$

Este miembro de la familia, escalado por 2 (soporte $\{0,4,8,12\}$ y $\{1,6,10,12\}$), también está certificado en Lean, independientemente del Lema 5, con un certificado de Farkas global: `exp12_cert_familia.py` y `lean/FamiliaN4.lean` (sin `sorry`, axiomas estándar, $\mathrm{val}\approx6\cdot10^{-4}$).

**Comentarios.**
- La obstrucción para $n$ par es de "toque": $D$ se anula en $t_0=1$, donde $X$ tiene un solo átomo por debajo. El Lema 5 fuerza entonces $Z=X$ por encima de $t_0$, y una sola masa por debajo no deja lugar para subir el momento $d$.
- Con $n$ impar la misma receta falla en el punto 4: con $d$ par, $D=\Delta-L_Y+L_X$, y la cuenta cambia de signo.
- **Corrección (02/12/2026).** Una versión anterior citaba conteos de una búsqueda de "toques" con $r=1$, $e=0$ (`toque2`, ahora `experimentos/exp15_toque_grilla.py`) en la que $D\ge0$ se imponía sólo en una grilla de $t$ (paso $\tfrac14$): 120 de 140 factibles para $n=4,6,8$. Esos conteos eran **artefactos**, igual que los de `exp13` (grilla, varios $(r,e)$): en grilla fina, $D$ se hacía negativa entre puntos de la grilla, en $n=4,5,6$ por igual, con mínimos relativos de hasta $-3\%$ (`experimentos/exp15b_artefactos.py`). No sostienen nada. El Teorema 6 no depende de ellos: su construcción es exacta (puntos 1–5, y `exp11` para la versión discreta).

## 8. $n$ impar: hacia la prueba (02/12/2026) [parcial]

**Lema 7 (dualidad en un compacto) [D].** Fijemos $M$ con $[-M,b]\supset\operatorname{supp}X\cup\operatorname{supp}Y$, donde $b=\max Y$. Con $n$ impar, $Z\le_{n\text{-cx}}Y$ implica $Z\le b$. No existe $Z$ con valores en $K=[-M,b]$ si y sólo si hay $\lambda\in\mathbb R^{d+1}$ y medidas $\alpha,\nu\ge0$ en $K$ con $\Psi\le0$ en $K$ y $\mathrm{val}>0$ (las sumas se reemplazan por integrales).

*Prueba.*
1. El conjunto $\mathcal C=\{((\int z^k d\mu)_k,\ \int(z-\cdot)_+^{d-1}d\mu,\ \int(z-\cdot)_+^{d}d\mu):\mu\in\mathcal P(K)\}$ es convexo y compacto en $\mathbb R^d\times C(K)^2$. Es la imagen continua de $\mathcal P(K)$, que es compacto débil-*, y los núcleos son conjuntamente continuos en $K\times K$. Detalle de la continuidad: el núcleo $(z,t)\mapsto(z-t)_+^{j}$ es uniformemente continuo en el compacto $K\times K$. Entonces, si $\mu_\alpha\to\mu$ débil-*, $\sup_t|\int(z-t)_+^j\,d(\mu_\alpha-\mu)|\to0$ (equicontinuidad de la familia $\{(\cdot-t)_+^j\}_t$ más compacidad de $K$, vía una red finita en $t$). Así, el mapa de débil-* a norma es continuo y $\mathcal C$ es compacto. Por qué $Z$ e $Y$ viven en $(-\infty,b]$: $G_Y(t)=0$ para $t\ge b$, así que $G_Z\le G_Y=0$ (orden $n$-cx) y también $G_X\le G_Y=0$ (orden $n$-wcx) para $t\ge b$. Por lo tanto $X,Z\le b$ casi seguro.
2. Las restricciones con $t<-M$ son redundantes, por los momentos.
3. El conjunto objetivo $\{m\}\times\{f\ge A\}\times\{f\le B\}$ es convexo y cerrado.
4. Si $\mathcal C$ y el objetivo son disjuntos, Hahn–Banach los separa estrictamente con un funcional $(\lambda,\alpha,-\nu)$. La separación es finita sólo si $\alpha,\nu\ge0$, y el supremo sobre $\mathcal P(K)$ se alcanza en átomos. $\square$

(Es el teorema de Kemperman (1968) en este caso particular. No hace falta un punto de Slater, porque la separación es entre un compacto y un cerrado.)

**Qué falta [C].**
- Hay que mostrar que, para $M$ grande, ningún certificado en $[-M,b]$ tiene $\mathrm{val}>0$.
- La identidad $\mathrm{val}=E\Psi(X)+\lambda_d\Delta-\int D\,d\nu$ sigue valiendo. Pero ahora $\Psi\le0$ sólo en $[-M,b]$, así que $\lambda_d>0$ ya no está excluido.
- Probando con la medida $(1-\varepsilon)P_X+\varepsilon\delta_{-M}$, con $\varepsilon M^d=\Delta$, se obtiene $\mathrm{val}\le O(\sum_k|\lambda_k|/M)$. Haría falta acotar los $\lambda_k$ uniformemente en $M$ (normalizando $\alpha(K)+\nu(K)=1$).
- Una ruta alternativa, la que sugiere el coordinador, es la compactificación por un punto, con el peso $1+|z|^d$ (Kemperman trata dominios no acotados con pesos).
- **Obstáculo concreto [C]:** el Lema 5 generalizado. Si $\Delta>0$, $D(t_0)=0$ y $P_X|_{(-\infty,t_0]}$ tiene "índice" menor que $d/2$ (está en la frontera del espacio de momentos de orden $d-1$), entonces no existe $Z$. Por lo tanto, cualquier prueba para $n$ impar tiene que mostrar, en particular, que esas configuraciones de toque **no pueden darse** con $d$ par. Numéricamente no se dan [N], pero no lo probé. (La forma general, con la frontera del cono de momentos en $(-\infty,t_0]$, es **[C]**. El caso particular $2r+e\le d-1$ está probado en el Lema 5' de §9.)

## 9. $n$ impar $\ge5$: problema abierto (estado al 02/12/2026)

**Problema.** Sea $n\ge5$ impar y sea $d=n-1$, que es par. Si $X\le_{n\text{-wcx}}Y$, ¿existe $Z$ con $X\le_{(n-1)\text{-cx}}Z\le_{n\text{-cx}}Y$? Para $n=3$ la respuesta es sí (Su et al., Thm. 4.1). Para $n$ par $\ge4$ es no (Teorema 6).

**Lo que sabemos.**
1. **Teorema 4 [D].** Ningún certificado de la forma de §6.1 (con $\Psi\le0$ en $\mathbb R$ y finitos nodos) prueba que $Z$ no existe, porque con $d$ par se tiene $\lambda_d\le0$.
2. **Lema 7 [D].** En $[-M,b]$ vale la dualidad sin salto: $Z$ con valores en $[-M,b]$ existe si y sólo si no hay certificado en $[-M,b]$.
3. **Lema 5' (toque en la frontera) [D], para cualquier $n\ge4$.** Supongamos $\Delta>0$, $D(t_0)=0$ y que $\kappa=P_X|_{(-\infty,t_0]}$ tiene $r$ átomos en $(-\infty,t_0)$, con $e=1$ si $\kappa$ tiene un átomo en $t_0$ y $e=0$ si no, y $2r+e\le d-1$. Entonces no existe $Z$. (Sin $\Delta>0$ es falso: con $X=Y=\tfrac12\delta_0+\tfrac12\delta_2$, $n=5$ y $t_0=1$, $Z=X$ sirve.)
   *Prueba.*
   - Por el Lema 5, $\rho=P_Z|_{(-\infty,t_0]}$ y $\kappa=P_X|_{(-\infty,t_0]}$ tienen los mismos momentos $0,\dots,d-1$, y el momento $d$ de $\rho$ es mayor en $\Delta$. (Por encima de $t_0$, $P_Z=P_X$; en $t_0$ mismo puede diferir, y por eso se trabaja en $(-\infty,t_0]$.)
   - Sea $Q(z)=(t_0-z)^e\prod_{x\in\operatorname{supp}\kappa,\,x<t_0}(z-x)^2$. Es $\ge0$ en $(-\infty,t_0]$, tiene grado $2r+e\le d-1$ y se anula en $\operatorname{supp}\kappa$.
   - Entonces $\int Q\,d\rho=\int Q\,d\kappa=0$, así que $\rho$ vive en $\operatorname{supp}\kappa$, que tiene $r+e\le d$ puntos.
   - Los momentos $0,\dots,d-1$ determinan los pesos (Vandermonde), así que $\rho=\kappa$. Entonces $\Delta=0$, lo que es una contradicción. $\square$
4. **Consecuencia.** Para probar el caso impar hay que mostrar, en particular, que con $d$ par **no existen** toques $D(t_0)=0$ con $2r+e\le d-1$. Con $d$ impar sí existen: el Teorema 6 usa $r=1$, $e=0$.
5. **Evidencia [N].**
   - La búsqueda exacta no encontró contraejemplos con $n=5,7$ (unos 2650 pares).
   - Toques con $r=1$, $e=0$ y $n=5$: el LP de $Y$ es infactible con Bernstein en la grilla entera (`exp10`, 0 de 60), e incluso con la relajación por grilla de $t$ e $Y$ en paso $\tfrac14$ (`exp15_toque_grilla.py`, 0 de 60; con $n=7$, 0 de 40).
   - Toques con $r=1$, $e=1$ y $n=5$: la relajación por grilla es factible (`exp13`, 36 de 40, pero artefactos según `exp15b`), pero con $D\ge0$ impuesto por Bernstein en celdas de ancho $\tfrac14$ resultó infactible en 40 de 40 casos (`exp14`). La condición de Bernstein es sólo suficiente, así que esto no es concluyente.
6. **Rutas posibles.**
   - (a) Acotar los multiplicadores de los certificados en $[-M,b]$ uniformemente en $M$, usando el momento par $d$ fijo, y pasar al límite.
   - (b) Usar la dualidad de Kemperman en la compactificación por un punto, con el peso $1+|z|^d$.
   - (c) Generalizar la construcción de Su et al. para $n=3$ (§4 del paper, que corta $F^{[2]}$ con una cuerda). Para $d\ge4$ la dificultad es que la función $F^{[d]}$ de una ley debe tener derivadas alternadas hasta el orden $d-1$, y el máximo de dos de esas funciones no es de esa clase.
