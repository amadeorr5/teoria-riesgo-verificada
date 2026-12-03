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

*Prueba.* $(x-t)_+^{n-1}$ tiene derivada $(n-1)$-ésima $(n-1)!\,\mathbf 1\{x>t\}\ge0$, así que es $(n-1)$-convexa. Como el orden $(n-1)$-cx compara las esperanzas de funciones $(n-1)$-convexas, $E(X-t)_+^{n-1}\le E(Z-t)_+^{n-1}\le E(Y-t)_+^{n-1}$. Los momentos de orden $\le n-2$ coinciden a lo largo de la cadena. $\square$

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

- **$n\ge5$:** la misma búsqueda. Para $n$ impar, el orden $n$-cx no confina a $Z$ por abajo, así que el certificado tiene que usar otra cosa. **[pendiente]**
- **Conjetura 5.2** (órdenes $(n,m)$-cx): si la cadena con $(n,m)=(4,2)$ coincide con 5.1 para $n=4$, el contraejemplo la refuta también. **[a verificar con las definiciones exactas]**
- **Denuit–Liu–Meyer (2014):** si su enunciado para $s=4$ coincide con 5.1 en variables no negativas (no pude leer el texto completo, que está detrás de un muro de pago), este contraejemplo también lo refuta. **[a verificar]**
- Una **caracterización correcta** de la implicación "⇒": por ejemplo, si vale cuando $\operatorname{supp}X\subset[\min Y,\max Y]$. **[C]**
