# Lema: acoplamientos Σ-contramonótonos óptimos y la cota S ≥ 1

**Autor:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, hacer experimentos numéricos y redactar.
**Fecha:** 2026-12-02. **Estado:** demostrado en papel; es corto y no depende de cálculos. Sin Lean.
**Para qué sirve:** reduce la conjetura K3 (C3 con $L\le3$ y $\mu<3$) a probar que $S\le3$ en un acoplamiento óptimo bien elegido. Ver INTENTOS 30–35.

## Notación
- $X_1,\dots,X_n$ con valores en $\{0,1,\dots\}$, soportes finitos y marginales fijas.
- Un **acoplamiento** es una ley $\pi$ en el producto de los soportes con esas marginales. Se escribe $S(x)=\sum_i x_i$ y $S_I(x)=\sum_{i\in I}x_i$.
- $f_k(s)=(s-k)_+$ y $m_k=\min_\pi E_\pi f_k(S)$.

**Definición (Puccetti–Wang 2015).** $\pi$ es **Σ-contramonótono** (Σ-CM) si para todo par $x,y$ del soporte de $\pi$ y todo $I\subseteq[n]$ vale
$$\big(S_I(y)-S_I(x)\big)\big(S_{I^c}(y)-S_{I^c}(x)\big)\le 0 .$$

## Lema 1 (intercambio)
Sean $x\neq y$ en el soporte de $\pi$ e $I\subseteq[n]$. Se definen $x'=(y_I,x_{I^c})$ e $y'=(x_I,y_{I^c})$, y $\varepsilon=\min(\pi(x),\pi(y))>0$. Entonces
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
