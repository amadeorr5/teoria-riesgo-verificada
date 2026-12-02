# Revisión independiente R2: Proyecto 05 (pesos de San Petersburgo)

Fecha: 2026-12-02. Objeto: `TEOREMA.md` (136 líneas) y `README.md`, en el estado del commit `1b0a3da`.
Método: (1) lectura de la fuente; (2) relectura línea por línea de cada prueba; (3) un script propio, `experimentos/revision.py`, escrito **antes** de abrir los `exp0*` del autor y sin reutilizar `sp.py`; (4) compilación de Lean y `#print axioms`; (5) chequeo de novedad.

## Veredicto resumido

| Afirmación | Veredicto |
|---|---|
| Lemas 1 y 2 (l. 22–34) | **Correctos.** |
| Teorema 1, ⊇ (l. 42–44) | **Correcto.** |
| Teorema 1, ⊆ y cota (*) (l. 46–59) | **Correcto.** Verificado en exacto, sin excepciones. |
| Teorema 2 (l. 65–81) | **Correcto.** Hay un paso abreviado en la l. 78 que se arregla en una línea. |
| Teorema 3 (l. 87–97) | **Correcto.** |
| Teorema 4 (l. 106–120) | **Correcto.** |
| Conjetura 5 (l. 128–131) | Está bien etiquetada como conjetura, **pero "⇒" probablemente es falsa**: encontré un candidato a contraejemplo exacto (§5). |
| Aparte sobre el Thm 4.2 de Vincent (README l. 19) | **Correcto.** |
| Lean (`lean/Contraejemplos.lean`) | **Compila.** Usa sólo los axiomas estándar y los enunciados dicen lo que afirma el texto. |
| Novedad | No encontré nada que responda las preguntas. Hay dos matices de redacción (§6). |

## 1. Fuente

Vincent, arXiv:2507.16265 v3 (10/03/2026), §6.2. Toma $P(X=2^m)=2^{-m}$, $m\in\mathbb N$, la misma convención que `TEOREMA.md` l. 8. El texto de la Obs. 6.2 es: *"A natural question is whether $\bar X_k\le_{st}\bar X_\ell$ can hold for pairs $(k,\ell)$ with $\ell/k$ not a power of two. … A complete characterization of the weight vectors for which $X\le_{st}\sum\theta_iX_i$ holds for iid St. Petersburg lotteries remains an open problem."*
- **Matiz (l. 12):** "Según los autores, ambas están abiertas". El paper tiene un solo autor. Además, sólo la segunda pregunta se llama explícitamente "open problem"; la primera se plantea como "a natural question" (implícitamente abierta). Propongo: "Vincent plantea la primera como pregunta y declara abierta la segunda."
- La Prop. 6.1 de Vincent ($\ell/k=2^a\Rightarrow$ dominancia) cita a Chen et al. (2025d). Ese trabajo es Chen–Hu–Wang–Zou, EJOR 323(1), 341–350, arXiv:2404.18467, y la cita es correcta. Ahí la Prop. 3 enuncia el caso $\ell/k=2^a$, y su prueba arranca con $X\le_{st}(X_1+X_2)/2$. El Ej. 1 da $P(\bar X_3<8)=195/256$. Reproduje las dos cosas (sección E del script).

## 2. Pruebas, línea por línea

**Lema 1 (l. 22–26).** Correcto. $P(X>x)=2^{-m}$ en $[2^m,2^{m+1})$ y $\inf_{x<2^{m+1}}P(S>x)=P(S\ge2^{m+1})$. El testigo $x\in[x^*,2^{m+1})$ y la finitud de los átomos están bien.

**Lema 2 (l. 28–34).** Correcto. Rehice $P(\theta X\ge2^{m+1})=2^{-m}d(\theta)$ y $j^*=m+\lceil L\rceil$ (caso no diádico), que da $\rho=\theta2^{\lceil L\rceil-1}\in[\frac12,1)$. También vale el caso $\theta=1$ ($L=0$, $\rho=\frac12$).

**Teorema 1, ⊇ (l. 42–44).** Correcto. La paridad de las hojas de profundidad máxima sale de $\sum2^{K-k_i}=2^K$. Después de fusionar dos hojas, el vector sigue cumpliendo Kraft y la inducción cierra. La cerradura de $\le_{st}$ bajo escala positiva y convolución independiente es estándar. Una aclaración de lectura: el pedido "⊇ para pesos que suman 1 pero no son diádicos" no corresponde, porque esos pesos no están en el conjunto de la derecha. Lo que sí hay que comprobar es que el argumento de fusión no los cubra por accidente, y no los cubre: exige hojas $2^{-K}$ iguales.

**Teorema 1, ⊆ (l. 46–57).**
- $D>0$ porque $d(\theta_i)<\theta_i$ para algún $i$. $\rho<1$ porque hay finitos pesos. $n\ge2$ después de sacar los ceros.
- Caso 1 (l. 53): la cota de la unión no necesita independencia. Vale $\sum_i2^{-m}d(\theta_i)=2^{-m}(1-D)$. Correcto.
- Caso 2 (l. 54): si $\theta_iX_i<x$ para todo $i$, el efecto de red da $\theta_iX_i\le\rho(\theta_i)x\le\rho x$, y eso usa el Lema 2 con $m\ge1$. Si $M$ es el máximo, los otros $n-1$ sumandos suman $\ge(1-\rho)x$, así que alguno es $\ge\eta x$, y entonces $M\ge\eta x$. (La frase "$M\ge x/n$" y la cadena $\eta\le1/n$ sobran: $M$ es mayor o igual que cualquier otro sumando. No hay error.) Hay entonces dos índices distintos por encima de $\eta x$. Recién acá se usa la independencia, en $P(A_i\cap A_k)=P(A_i)P(A_k)$, y es legítima. $P(X\ge y)\le2/y$ vale para todo $y>0$, y $\sum_{i<k}\theta_i\theta_k\le\frac12$. La cuenta final da $2/(\eta^2x^2)=2^{-2m}/(2\eta^2)$. Correcto.
- La partición Caso 1 / Caso 2 es exhaustiva, así que (*) vale. Estrictez: $(*)<2^{-m}\iff2^{-m}<2\eta^2D$. Es una desigualdad estricta, y como el lado izquierdo decrece en $m$, **la violación es estricta para todo $m\ge m_0$**, no sólo "para $m$ grande". Correcto.
- $m_0$ (l. 59): $\min\{m:m>c\}=\lfloor c\rfloor+1$ también cuando $c$ es entero. $c>1$ porque $2\eta^2D<\frac12$. Correcto.

**Teorema 2 (l. 65–81).**
- (a) Rehecho: $2/t+2\ge10$ y $7/16+1/8=9/16$. Correcto.
- (b) "Ganancias" (l. 78): de "$a>b$ y $\max\le m+1$" **no** se deduce "$a=m+1$", como dice el texto ("o sea"). Falta descartar $a\le m$, que es inmediato: $S\le(\frac12+\varepsilon)2^m+(\frac12-\varepsilon)2^{m-1}=3\cdot2^{m-2}+\varepsilon2^{m-1}<2^{m+1}$. Es un hueco de redacción, no de matemática. Sugiero agregar esa línea.
- "Pérdidas" (l. 79): rehecho. El caso $b\ge m+3$ usa $\varepsilon\le\frac14$. Con $b=m+2$ se llega a $2^a<\varepsilon2^{m+3}/(1+2\varepsilon)<2^{m+1}$. Correcto.
- $P(X<c)>0\iff c>2\iff2^{m+2}>2+1/\varepsilon$. Correcto. Con $\varepsilon=2^{-k}$ ($k\ge3$) sale $m^*=k-1$. Correcto. (a) y (b) juntos cubren $t\in(0,\frac12)$, así que $\Theta_2$ queda bien (l. 83).

**Teorema 3 (l. 87–97).** Correcto.
- Caso $2^{-a}$: la igualdad en ley contradice $P(\bar X_m=2)=2^{-m}$.
- Caso no entero: la cota inferior por Bonferroni usa $X_i/k\le\bar X_k$. Para la cota superior, como $x_N\in(\rho y_N,y_N)$ y no hay átomos de $X/\ell$ en ese intervalo, $\{X_i/\ell>x_N\}=\{X_i/\ell\ge y_N\}$. El caso de dos sumandos grandes, con margen $(1-\rho)/(2(\ell-1))$, da $O(4^{-N})$. $\delta$ es fijo en $N$, y la desigualdad final es estricta para $N$ grande.

**Teorema 4 (l. 106–120).** Correcto, y es el resultado más fuerte del archivo.
- Comprobé $P(\theta X\ge2^s)=2^{1-s}\theta g(s+L)$ (para $s+L\ge1$).
- (2): $\rho_j(w)<1$ depende de $w$ pero no de $N$, y basta con eso porque $w$ está fijo.
- (4): $g$ es continua por izquierda en los enteros ($g(n)=1=g(n^-)$, $g(n^+)=\frac12$). Dos funciones continuas por izquierda que coinciden en casi todo punto coinciden en todo punto, porque el conjunto donde coinciden es denso.
- (5): el salto del término $i$ es $-\frac12 2^{-w_0}\theta_i$ exactamente cuando $\operatorname{frac}(L_i)=\operatorname{frac}(-w_0)$. Correcto.
- Comprobación numérica: para $\theta=(3/5,2/5)$, $P(S\ge2^N)2^{N-1}\to G(0)=0.75$ (0.7539, 0.7505, 0.7501 con $N=8,11,14$).

## 3. Verificación independiente (`experimentos/revision.py`)

Hace la convolución exacta (`Fraction`) sumando por sumando sobre la red $\{\theta_i2^j\}$, con corte en $T$. Así $P(S<t)$ es exacto para $t\le T$. Para la dominancia entre dos sumas, compara las funciones de distribución en **todos** los átomos menores que $T$ de las dos leyes. Resultado: `RESUMEN: todo OK`.

- **A (Teorema 1).**
  - 8 vectores de Kraft, incluido uno con ceros: ninguna violación hasta $m=8$–$11$.
  - 12 no diádicos elegidos para estresar la prueba:
    - casi diádicos: $(\frac12,\frac14\pm\frac1{64})$, $(\frac{65}{128},\frac{63}{128})$ con $\eta=1/64$ y $m_0=14$;
    - $D$ chico: $(\frac12+\frac1{64},\frac14+\frac1{64},\frac18+\frac1{64},\frac1{16}+\frac1{64})$ con $D=\frac1{16}$; y $(\frac12,\frac18,\frac18,\frac18,\frac1{12},\frac1{24})$ con $D=\frac1{32}$;
    - muchos pesos chicos: $(\frac15)^5$ y $(\frac16)^6$.
  - La cota (*) valió en todos los $m$ calculados. Cuando $m_0\le M$, el orden falla en **todo** $m\in[m_0,M]$. El primer fallo real es siempre $\le m_0$ y suele ser mucho menor (por ejemplo, 6 frente a 14).
  - Fuzz con 60 $\theta$ aleatorios de denominador chico: 60/60 consistentes.
- **B (Teorema 2).** La fórmula (b) coincide con el cómputo directo en 1534 pares $(\varepsilon,m)$, con $m\le13$. El valor de $m^*(\varepsilon)$ es exacto en todos los casos, incluidos $\varepsilon=2^{-10},\ 2^{-12}/3,\ 2^{-9}+2^{-20}$. (a) vale en 51 valores de $t$.
- **C (Teorema 3).** Los 25 pares $k\le5$, $\ell\le6$, $k\ne\ell$, con todos los átomos hasta $T=2^8$–$2^{13}$. Domina exactamente cuando $\ell/k\in\{2,4\}$, que son los pares (1,2), (1,4), (2,4) y (3,6). En los demás aparece un testigo explícito, por ejemplo $x=22/3$ para (1,3) y $x=2$ cuando $\ell<k$.
- **D (Teorema 4).** Tres pares con masas de fase distintas: ninguno domina en ninguna dirección. Los refinamientos dominan en la dirección predicha.
- **E.** $X\le_{st}(X_1+X_2)/2$ en todos los átomos $<2^{16}$, y el Ej. 1 de CHWZ reproducido.

## 4. Lean

Corrí `lake env lean` sobre una copia con `#print axioms` agregado, sin modificar el archivo. Compila sin errores ni `sorry`. `no_domina_3_4` y `no_domina_17_32` dependen sólo de `[propext, Classical.choice, Quot.sound]`.

Los enunciados dicen lo que afirma el texto. `P2lt a b c` es la serie doble $\sum_{(j_1,j_2)}\mathbf 1[a2^{j_1}+b2^{j_2}<c]\,w_{j_1}w_{j_2}$, con $w_0=0$, así que el índice 0 no aporta. Es exactamente $P(aX_1+bX_2<c)$ bajo la ley producto. Los teoremas afirman $P(X<c)<P(S<c)$, que es el testigo del Lema 1 en $c=2^{m+1}$. El modelo no pasa por `MeasureTheory` ni por una definición de $\le_{st}$: certifica dos números, no "$X\not\le_{st}S$" como proposición sobre medidas. El README (l. 14) lo describe con honestidad. También comprobé a mano el valor $121/128$ con la fórmula del Teorema 2 ($15/16+2^{-6}\cdot\frac12$).

## 5. Conjetura 5: no está sobrevendida, pero "⇒" parece falsa

**Etiquetado.** En `TEOREMA.md` l. 128 aparece como **[C]**, y la l. 130 dice que "⇒" está abierta. En el README, l. 16 dice "[abierta]". No hay sobreafirmación. Sólo un matiz: el README (l. 15) dice que el Teorema 4 "Contiene a los Teoremas 1 y 3". Eso es cierto sólo para ⊆ y para $\ell>k$; ⊇ y el caso $\ell/k=2^{-a}$ necesitan Chen et al. y la estrictez. `TEOREMA.md` l. 122–124 lo dice bien.

**Candidato a contraejemplo (sección F del script, red entera exacta).** Sean
$$A=(\tfrac12,\tfrac18,\tfrac18,\tfrac18,\tfrac18),\qquad B=(\tfrac14,\tfrac14,\tfrac14,\tfrac18,\tfrac18).$$
Ambos son de Kraft (una sola clase de fase), y **ninguno es refinamiento del otro**. De $A$ a $B$, los cuatro bloques de suma $\frac18$ tendrían que salir de $\{\frac14,\frac18,\frac18\}$, y eso es imposible. De $B$ a $A$, no se puede obtener $\frac12$. La Conjetura 5 predice entonces que no se comparan. Sin embargo:
- $S_B\le_{st}S_A$ **falla**, con testigo $x=9/4$.
- $S_A\le_{st}S_B$ **vale en todos los átomos $<2^{17}$**. Lo comprobé con una DP entera aparte (scratch) y, en el script, hasta $2^{15}$ y con `Fraction` hasta $2^9$.
- El margen normalizado $\min_{x\in[2^o,2^{o+1})}(F_A-F_B)(x)\,x^3$ baja lentamente: 1.11, 1.78, 1.52, 1.31, 1.19, 1.11, 1.07, 1.00, 0.97, 0.92, 0.90, 0.88, 0.87, 0.86, 0.85 para $o=2,\dots,16$. Parece estabilizarse alrededor de 0.85 > 0. El orden de segundo grado ($x^{-2}$) se anula en los peores puntos, justo debajo de las potencias de 2, y la diferencia la decide el término $x^{-3}$.

No es una prueba: falta el rango $x\ge2^{17}$, y el margen todavía no está acotado lejos de 0 de manera rigurosa. Pero la evidencia es fuerte, y en ese caso **"⇒" de la Conjetura 5 sería falsa**: el orden $\le_{st}$ entre pesos diádicos no es el orden de refinamiento.

Control: $(\frac12,\frac14,\frac18,\frac18)$ y $(\frac14,\frac14,\frac14,\frac14)$ no se comparan, y $(1,\frac14,\frac14)$ y $(\frac12,\frac12,\frac12)$ (escalas de $(\frac23,\frac16,\frac16)$ y $(\frac13,\frac13,\frac13)$) tampoco. Tampoco es simple mayorización. La evidencia del autor (`exp04`: 4 refinamientos y 3 cruzados) no incluía pares de este tipo.

**Recomendación:** retirar o reformular la Conjetura 5 antes de difundirla. Por ejemplo: "el orden de refinamiento es suficiente; no es necesario: ver $A,B$". Si se quiere afirmar $A\le_{st}B$ como teorema, hace falta una prueba para todo $x$.

## 6. Novedad

- Citas de 2507.16265 en Semantic Scholar, consultadas el 2026-12-02: 2609.26398 (Müller, WUVS), 2606.22884 (UVS), 2603.07842 (tests), 2511.00764 (Zeng, con una versión que se lista con otro título). Coincide con el README (l. 21). Ninguna caracteriza $\Theta_n$ ni el par $(k,\ell)$. 2505.01739 (Chen–Hu–Shneer–Zou) trata distribuciones "inverted concave", no la red de San Petersburgo. La búsqueda web no encontró nada más.
- **Matiz:** la prueba del Thm 2.1 de Müller (2609.26398) da una violación con pesos $(1-\varepsilon,\varepsilon)$, $\varepsilon$ chico, para cualquier ley discreta. Aplicada a San Petersburgo, es un caso particular del Teorema 2(a). Conviene decirlo en el README (l. 21–22), que hoy sólo dice que Müller trata "todos los pesos". No afecta la novedad de ⊆ en general ni la de los Teoremas 2(b), 3 y 4.
- El README (l. 22) omite al Teorema 4 en la lista de lo nuevo. Es, probablemente, lo más interesante.
- Aparte sobre el Thm 4.2 (README l. 19): la hipótesis exige $\theta_K\bar F(x)\le\bar F(x/\theta_K)$ para todo $\{i\}\subseteq K\subsetneq[n]$, y por el Lema 6.3 eso obliga a que $\theta_K$ sea diádico. Con $(\frac12,\frac14,\frac14)$ y $K=\{1,2\}$ queda $\theta_K=\frac34$, así que el Thm 4.2 no se aplica, aunque la dominancia vale. Correcto.

## 7. Correcciones sugeridas (no aplicadas)

1. l. 12: "los autores" → "el autor". Distinguir "pregunta" de "problema abierto".
2. l. 78: agregar el descarte de $a\le m$.
3. l. 54: borrar "$M\ge x/n$" y la cadena $\eta\le1/n$, que sobran.
4. l. 128–131 y README l. 16: Conjetura 5 con el candidato a contraejemplo $A,B$.
5. README l. 15: "contiene a ⊆ del Teorema 1 y al Teorema 3 salvo el signo".
6. README l. 21–22: mencionar el ejemplo $(1-\varepsilon,\varepsilon)$ de Müller y agregar el Teorema 4 a lo nuevo.

## Addendum (después del commit concurrente `a3367d0`)

Mientras corría esta revisión, otra sesión publicó el commit `a3367d0`. Ese commit agrega a `TEOREMA.md` (líneas nuevas 133–137) que la Conjetura 5 es "probablemente FALSA", con el mismo par $A,B$ verificado hasta $y\le2^{11}$, y una Conjetura 6 (dominancia ⇒ mayorización). Por accidente, ese commit **también incluyó este `experimentos/revision.py`** (mismo contenido). Por eso el commit de esta revisión sólo agrega `revision.md`.

Las dos búsquedas llegaron al mismo par. Esta revisión lo extiende a $2^{17}$. Corrección al texto nuevo (l. 135, "decide el segundo orden"): en los peores puntos, justo debajo de las potencias de 2, **el término de segundo orden $x^{-2}$ se anula**, y $(F_A-F_B)\,x^2\to0$, mientras que $(F_A-F_B)\,x^3\approx0.85$. Para probar $A\le_{st}B$ en la cola hace falta controlar el **tercer** orden cerca de $2^N$. El segundo orden no alcanza.

Conjetura 6: no la revisé, porque está fuera del encargo. Es compatible con lo que vi: el control $(\frac12,\frac14,\frac18,\frac18)$ frente a $(\frac14)^4$ no domina, y coincide con su "recíproca falsa".
