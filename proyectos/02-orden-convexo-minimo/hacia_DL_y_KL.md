# Hacia D_L para todo L y hacia K_L (intentos 61–63)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, buscar literatura y correr los experimentos.

Estado:
- **Partes 1.1–1.4: probadas en papel, sin revisión independiente.**
- **Lema del triángulo y caso (A2):** conjeturas aquí, con evidencia numérica. El triángulo ya es conocido (Perchet–Rigollet–Le Gouic 2024, Prop. 15, según el otro probador, `triangulo_uniformes.md`), que también toma (A2).
- **Fórmula Φ y sus extensiones Φ′, Φ″: REFUTADAS** (§2.2), con $\varphi_k$ exacto en $\mathbb Q$ en los contraejemplos.

## 1. D_L a mano: familias (A1)

Notación:
- $U_k$ es la uniforme en $\{0..k\}$.
- Una familia $(k_1..k_n)$ es **mezclable** si hay un acoplamiento de $U_{k_1},..,U_{k_n}$ con suma constante.

(A1) con $m=\sum k_i/2\ge L\ge\max k_i$ cumple la **desigualdad del polígono** $\max_i k_i\le\sum_{j\ne i}k_j$.

### 1.1 Lema de fusión (Pólya), probado
$U_a\oplus U_b\to U_{a+b}$: hay $X\sim U_a$, $Y\sim U_b$ con $X+Y\sim U_{a+b}$.

*Prueba.* Sea $P\sim U[0,1]$ y, dado $P$, sean $a+b$ ensayos Bernoulli$(P)$ independientes. Llamamos $X$ y $Y$ a los éxitos en los primeros $a$ ensayos y en los últimos $b$. El número de éxitos en $k$ ensayos es beta-binomial$(k;1,1)$, es decir $U_k$, porque $\int_0^1\binom kj p^j(1-p)^{k-j}\,dp=1/(k+1)$. Así $X\sim U_a$, $Y\sim U_b$ y $X+Y\sim U_{a+b}$. $\square$

(Paso a paso es la urna de Pólya: $P(\text{éxito}\mid s\text{ éxitos en }t)=(s+1)/(t+2)$.)

### 1.2 Construcción por partición, probada
Supongamos que $\{k_i\}$ se parte en dos grupos $G_+,G_-$ con $\sum_{G_+}k_i=\sum_{G_-}k_i=K$. Entonces la familia es mezclable, con suma $K$.

*Prueba.* Tomamos $K$ ensayos Bernoulli$(P)$ como en 1.1.
- Cada $i\in G_+$ toma un bloque propio de $k_i$ ensayos y cuenta sus **éxitos**.
- Cada $i\in G_-$ toma un bloque propio de $k_i$ ensayos de los **mismos** $K$ y cuenta sus **fracasos**.

Los fracasos de $k$ ensayos son beta-binomiales con $1-P\sim U[0,1]$, o sea también $U_k$. La suma es éxitos más fracasos, igual a $K$. $\square$

Esto generaliza el par contramonótono del Lema 3 de `DL.md`.

### 1.3 Reducción de (A1) al triángulo, probada
Si vale el **lema del triángulo** (abajo), toda familia (A1) cumple, para todo $L$.

*Prueba.*
- **Caso $\sum k$ par.** Inducción en $n$, con $k_1\ge..\ge k_n$ y la desigualdad del polígono.
  - $n=1$ obliga a $k_1=0$, y $n=2$ obliga a $k_1=k_2$: contramonótonas.
  - Con $n\ge4$, fusionamos $k_{n-1},k_n$ en $k'=k_{n-1}+k_n$. La desigualdad del polígono se conserva: si $k'$ es el nuevo máximo, $k'\le k_1+k_2\le$ suma de los demás; si no, el máximo $k_1$ sigue acotado por la misma suma.
  - Por inducción hay un acoplamiento con $W\sim U_{k'}$ y suma constante. Dado $W$, sorteamos $(X_{n-1},X_n)$ con la ley condicional de la fusión de 1.1 (pegado condicional): las marginales son $U_{k_{n-1}}$ y $U_{k_n}$, y la suma no cambia.
  - $n=3$ es el triángulo.
- **Caso $\sum k$ impar ($m$ semientero).** Agregamos una componente $U_1$.
  - La familia nueva tiene suma par y cumple la desigualdad del polígono, porque $\max\le\sum_{\text{otros}}\le\sum_{\text{otros}}+1$ y $1\le\sum k$.
  - Su acoplamiento da $S+X_{\rm extra}\equiv m+\tfrac12$, o sea $S\in\{m-\tfrac12,m+\tfrac12\}$. $\square$

### 1.4 Lema del triángulo: abierto a mano
**Enunciado.** Sean $A\le B\le C\le A+B$ con $A+B+C$ par. Entonces $(U_A,U_B,U_C)$ es mezclable, con suma $(A+B+C)/2$.

Lo que se sabe:
- Verificado por LP (flotante) para todo $C\le9$, sin fallas.
- Los irreducibles de 3 componentes con $k\le7$ están entre los acoplamientos exactos de exp88.
- El análogo continuo es Wang–Wang (2016, Teorema 3.1), probado con una descomposición explícita en 6 piezas.

Lo que no sirve:
- La construcción por partición sólo cubre $C=A+B$.
- Partir cada uniforme con 1.1 en $(x,y)$, $(x,z)$, $(y,z)$, con $x=(A+B-C)/2$ y lo demás análogo, crea un ciclo impar de restricciones de pares. En la versión con parámetro común $P$ obliga a $P=1/2$.
- Un "paso" $(A-1,B-1,C)\to(A,B,C)$ sumando $\beta$ y $1-\beta$ falla para acoplamientos arbitrarios: 451/672 vértices. Haría falta un invariante sobre el acoplamiento.
- Redondeo de un latente continuo, con $X_i=\lfloor t_i\rfloor+\text{Bernoulli}$ y $\sum t_i=m$. Para obtener $U_k$, la ley de $t_i$ tiene que ser $G_k=\frac k{k+1}U[0,k]+\frac1{2(k+1)}(\delta_0+\delta_k)$. Los pesos dependen de $k$, y el resto no es mezclable en general.

### 1.5 Caso (A2): abierto a mano
Uniformes más una componente $\lambda U_a+(1-\lambda)U_b$, con media entera $M$: hay que probar que es mezclable. Es la versión discreta, en vértices, del Teorema 3.2 de Wang–Wang (densidades decrecientes, condición de media).

Su prueba continua usa una reducción por funciones escalón (Lemas 5.2–5.10). Adaptarla al retículo es la ruta natural.

Datos útiles, con 3 componentes $U_A,U_B,\lambda U_a+(1-\lambda)U_b$, $A,B\le9$, $b\le6$ (LP):
- 242/450 casos fallan sin condiciones;
- **0/432 fallan** cuando valen las condiciones necesarias de soporte $\max(A,B,b)\le M$, $A+B\ge M$, $A+b\ge M$ y $B+b\ge M$.

## 2. K_L: la formulación convexa correcta

Sea $\varphi_k(p)=\min_\pi E_\pi(S-k)_+$. Existe la suma mínima si y sólo si algún $\pi$ alcanza **todos** los $\varphi_k$ a la vez.

**Por qué no alcanza la convexidad de la condición de soporte.** $\varphi_k$ es convexa en $p$: es el valor de un LP, un supremo de funciones lineales por dualidad. Al mezclar dos acoplamientos óptimos se obtiene $\lambda\varphi_k(p)+(1-\lambda)\varphi_k(p')\ge\varphi_k(\text{mezcla})$, con la desigualdad en el sentido equivocado. El conjunto de familias con mínimo no es convexo en general.

**Enunciado convexo.** Supongamos que en una región $R$ se conoce una cota inferior válida $\psi_k\le\varphi_k$ que es **afín** en cada celda de una partición poliédrica de $R$. Entonces, en cada celda, el conjunto

$$\{p:\ \exists\pi\text{ con }S\in\{1..L\}\text{ y }E_\pi(S-k)_+\le\psi_k(p)\ \forall k\}$$

es convexo, y basta verificarlo en los vértices de la celda. La igualdad $E_\pi(S-k)_+=\varphi_k=\psi_k$ sale entonces sola, por dualidad débil. Esto es lo que hace $\mathcal D_L$, con $\psi_k$ = stop-loss de la ley de dos puntos, que es afín en $\mu$.

Con $S\in\{1..L\}$, $E(S-1)_+=\mu-1$ es automático. Así K$_L$ se reduce a alcanzar a la vez $\psi_2,\dots,\psi_{L-1}$.

### 2.1 Candidata para $\psi_k$: la fórmula de particiones Φ (conjetura)
Para $x\ge0$ vale la superaditividad $(a+b-k)_+\ge(a-k)_++(b-k)_+$. Por eso, para toda partición $\mathcal P$ de las componentes,
$$\varphi_k(p)\ \ge\ \Psi_k(p):=\max_{\mathcal P}\sum_{B\in\mathcal P}g_k(B),$$
donde:
- $g_k(\{i\})=E(X_i-k)_+$;
- $g_k(\{i,j\})$ es el valor del acoplamiento contramonótono, que es exacto para dos componentes;
- $g_k(B)=\mu_B-k$ si $|B|\ge3$.

La cota es válida siempre (está probado).

**Conjetura Φ (REFUTADA, ver §2.2).** Para pmf **no crecientes**, $\varphi_k=\Psi_k$ para todo $k$.

Evidencia (`experimentos/exp89_cotas_phi.py`, LP en flotante, tolerancia $10^{-9}$):
- $T>1$, $\mu<L$, $n=2..5$: igualdad en todos los $k$ en 200 familias para cada $L=3,4,5,6$ (corridas de consola, sin archivo de salida);
- con salida guardada ($n=3..5$): $L=5$, $T>1$, $\mu<L$: 300/300 (`exp89_L5_K.txt`); $L=4$, no crecientes sin filtro de región: 500/500 (`exp89_L4_todo.txt`);
- **control:** con pmf cualesquiera (no monótonas) falla (2/400 en $L=3$, `exp89_L3_gen_control.txt`). La monotonía importa.

Si Φ vale:
- $\psi_k=\Psi_k$ es explícita y afín por celdas (las celdas las fijan la partición óptima y los cortes de las funciones cuantil de los pares);
- K$_L$ queda como el enunciado convexo de arriba, verificable en vértices por celda;
- falta, como en $\mathcal D_L$, una reducción que no dependa de $n$, del tipo de quitar pares.

(Este plan quedó descartado: ver §2.2.)

### 2.2 Φ es FALSA, y también sus dos extensiones (intento 63)
Todo esto se calcula con `experimentos/exp90_phi_adversario.py`, `exp90_psi_reflejada.py` y `exp90_exacto.py`, con salida en `exp90_exacto.txt`.

**Lección.** Los chequeos al azar de §2.1 (más de 1400 familias sin fallas) eran engañosos: el generador produce familias "fáciles". El ascenso adversario (modo `sube`) encuentra fallas enseguida.

**(a) Contraejemplo exacto a Φ.** $U_1,U_1,U_6$ y $k=3$. Está en la región de K$_6$: $\mu=4$, $T>1$.
- $\varphi_3=8/7$ exacto: un acoplamiento racional da $\le$, y los potenciales $u_1=u_2=-\mathbf 1[x=0]$, $u_3(z)=(z-1)_+$ (verificados en toda la grilla) dan $\ge$.
- $\Psi_3=1$.

Con ascenso, Φ también falla con $L=4$: brecha hasta $0{,}097$ (`exp90_phi_sube_L4_n3.txt`).

**(b) Φ′: Φ cerrada por reflexión**, $(s-k)_+=s-k+(k-s)_+$ aplicado a bloques con $X'=M-X$. Arregla (a), pero falla de forma exacta en $U_2,U_2,U_6$, $k=5$:
- $\varphi_5=4/21$ y $\Lambda=1/7$;
- el dual es $u_1=u_2=-\mathbf 1[x=0]$, $u_3=(z-3)_+$.

**(c) Φ″: Φ′ más la regla de umbral**
$$(\textstyle\sum x-k)_+\ \ge\ \Lambda\big(B_1,\,k-\sum_{B_2}t_j\big)-\sum_{B_2}E(t_j-X_j)_+ ,$$
válida porque $x_j\ge t_j-(t_j-x_j)_+$. Es el análogo de la "cola izquierda" de JHW (§2.3).

Los barridos al azar no encuentran fallas:

| prueba | familias | fallas | salida |
|---|---|---|---|
| vértices, $L=6$, $n\le4$ | 203 | 0 | consola |
| vértices, $L=7$, $n\le4$ | 322 | 0 | `exp90_umbral_vert_L7.txt` |
| al azar, $L=6$, $n=4$ | 300 | 0 | `exp90_umbral_azar_L6_n4.txt` |
| al azar, $L=5$, $n=5$ | 150 | 0 | `exp90_umbral_azar_L5_n5.txt` |
| control con pmf cualesquiera | 300 | 80 | `exp90_umbral_gen_control.txt` |

**Pero el ascenso la refuta con $L=3$, $4$ y $6$:**

| $L$ | familias | fallas | brecha máxima | salida |
|---|---|---|---|---|
| 3 | 2440 | 236 | $0{,}062$ ($k=2$) | `exp90_phi2_sube_L3_n3.txt` |
| 4 | 2440 | 72 | $0{,}067$ ($k=2$) | `exp90_phi2_sube_L4_n3.txt` |
| 6 | — | 73 | $0{,}085$ ($k=3$) | `exp90_phi2_sube_L6_n3.txt` (corrida cortada a mano) |

Las tres corridas son con $n=3$.

Dos casos tienen $\varphi_k$ **exacto en $\mathbb Q$** (acoplamiento racional y dual racional verificado en toda la grilla), con $\Lambda$ en flotante:
- **$L=4$, $k=2$:** $\varphi_2=0{,}45141\ldots$, $\Lambda_2=0{,}38424\ldots$, brecha $0{,}067$, con $T=1{,}27$ y $\mu=2{,}38$ (región de K4).
  - El dual óptimo es $(s-2)_+\ge(x-1)_++(y-1)_++(z-1)_++\mathbf 1[z\ge1]-1$, equivalente a $s-3+\mathbf 1[x=0]+\mathbf 1[y=0]$.
  - Es una cota de tipo Bonferroni: el déficit $(2-s)_+$ es al menos $\mathbf 1[x=0]+\mathbf 1[y=0]-1$.
- **$L=6$, $k=3$:** brecha $0{,}085$, con $T=1{,}72$ y $\mu=3{,}39$.

**Conclusión.** $\varphi_k$ no tiene una fórmula cerrada de particiones con estas reglas, ni siquiera con $L=3$. Los duales óptimos combinan reflexión, umbrales e indicadores de tipo Bonferroni de manera no acotada a priori. **La ruta "fórmula explícita de $\varphi_k$ + vértices por celda" para K$_L$ queda descartada.**

Que K3 sea cierto (Teorema L3) no se contradice con esto: la mínima existe aunque su stop-loss no tenga esa fórmula.

### 2.3 Literatura: Jakobsons–Han–Wang
Jakobsons, Han y Wang, *General convex order on risk aggregation*, Scand. Actuar. J. 2016(8), 713–740, Teorema 3.1.

Para leyes continuas en $\mathbb R_+$ con densidad decreciente, construyen la mínima convexa explícita $R_{s_n}$ con dos partes:
- **cola:** con probabilidad $s_n$, exactamente un $X_i$ está en su cola derecha ($X_i>y_i$) y los demás en su cola izquierda ($X_j<y_j-y$), contramonótonos; los umbrales salen de las ecuaciones funcionales (E1)–(E2);
- **cuerpo:** con probabilidad $1-s_n$, el vector es una mezcla conjunta en el hipercubo $\prod[y_i-y,y_i]$, condición (D), que vale por Wang–Wang (2016), Teorema 3.2.

La cota inferior se prueba con la función cuantil de $S$ sobre los conjuntos $A_S(u)=\bigcup_i\{X_i>y_i(u)\}$, no con una fórmula para $E(S-k)_+$.

Bernard, Jiang y Wang (2014, IME) dan el caso homogéneo y muestran que la mínima puede no existir en general.

No encontré versión discreta (en el retículo) de ninguno de los dos. **K$_L$ es el análogo en el retículo del Teorema 3.1 de JHW.** C3 entero, es decir $\mathcal D_L$ más K$_L$, es la versión discreta de JHW más Wang–Wang.

### 2.4 K4: qué queda y la ruta recomendada
Sin fórmula cerrada para $\varphi_k$, el chequeo por celdas no tiene celdas explícitas. **No lo monté.**

Ruta recomendada: la **JHW discreta**.
1. Definir la cola discreta: el análogo en el retículo de (E1)–(E2), con un $X_i$ grande y los demás bajo umbrales.
2. Probar la cota inferior a la manera de JHW (i): un argumento de cuantiles sobre los conjuntos $A_S(u)$, sin fórmula para $\varphi_k$.
3. Reducir la existencia a una mezcla conjunta discreta del cuerpo: pmf no crecientes truncadas a intervalos, con suma en dos valores consecutivos. Es del tipo $\mathcal D$ / (A2), que está atacando el otro probador.

Lo verificable desde ya, que propongo como próximo paso:
- para $L=4$ y $n\le4$, ¿la mínima calculada por LP tiene la estructura cola + cuerpo de JHW?
- ¿el soporte de $S^*$ coincide con $\{\text{valores de }h\}\cup\{\text{dos puntos del cuerpo}\}$?
