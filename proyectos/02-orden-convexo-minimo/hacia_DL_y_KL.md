# Hacia D_L para todo L y hacia K_L (intentos 61–62)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, buscar literatura y correr los experimentos.

Estado:
- **Partes 1.1–1.4: probadas en papel, sin revisión independiente.**
- **Lema del triángulo, caso (A2) y fórmula Φ: conjeturas**, con evidencia numérica.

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

**Conjetura Φ.** Para pmf **no crecientes**, $\varphi_k=\Psi_k$ para todo $k$.

Evidencia (`experimentos/exp89_cotas_phi.py`, LP en flotante, tolerancia $10^{-9}$):
- $T>1$, $\mu<L$, $n=2..5$: igualdad en todos los $k$ en 200 familias para cada $L=3,4,5,6$ (corridas de consola, sin archivo de salida);
- con salida guardada ($n=3..5$): $L=5$, $T>1$, $\mu<L$: 300/300 (`exp89_L5_K.txt`); $L=4$, no crecientes sin filtro de región: 500/500 (`exp89_L4_todo.txt`);
- **control:** con pmf cualesquiera (no monótonas) falla (2/400 en $L=3$, `exp89_L3_gen_control.txt`). La monotonía importa.

Si Φ vale:
- $\psi_k=\Psi_k$ es explícita y afín por celdas (las celdas las fijan la partición óptima y los cortes de las funciones cuantil de los pares);
- K$_L$ queda como el enunciado convexo de arriba, verificable en vértices por celda;
- falta, como en $\mathcal D_L$, una reducción que no dependa de $n$, del tipo de quitar pares.

Próximo paso: probar Φ, empezando por bloques de tamaño $\ge3$ con $\mu_B\ge$ algo, donde la cota $\mu_B-k$ es la de dos puntos de $\mathcal D_L$. Después, el chequeo exacto por vértices de celdas para $L=4$.
