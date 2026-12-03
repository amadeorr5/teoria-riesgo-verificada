# Programa JHW discreto para K_L (cola + cuerpo en el retículo)

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para buscar literatura, escribir y correr las verificaciones (LP y aritmética exacta) y explorar las formulaciones.

Archivo nuevo (2026-12-03). Sigue a `hacia_DL_y_KL.md` §2.3–2.4. Intentos 65–66 de `INTENTOS.md`. Convención: [D] demostrado, [N] verificado numéricamente, [C] conjetura.

**Fuente.** C. Jakobsons, X. Han y R. Wang, "General convex order on risk aggregation", *Scandinavian Actuarial Journal* 2016(8), 713–740, Teorema 3.1 y su prueba (ecuaciones (E1)–(E2), Lema 3.4). El cuerpo usa B. Wang y R. Wang, "Joint mixability", *Mathematics of Operations Research* 41(3), 2016, Teorema 3.2.

## Resumen

- **Cota de cuantiles en el retículo [D].** Para marginales cualesquiera en $\mathbb Z_{\ge0}$, $\varphi_k=\min_\pi E(S-k)_+\ \ge\ \psi_k$, con $\psi_k$ el máximo de una función lineal a trozos (§1). Es la cota de la prueba de JHW, adaptada a átomos. Se calcula exacta en $\mathbb Q$ por enumeración de vértices.
- **Caracterización de la igualdad [D].** Un acoplamiento alcanza $\psi_k$ si y sólo si su evento superior de nivel $k$ es una unión disjunta de eventos "uno grande, los demás chicos", en cuantiles (§2). Es la cola de JHW.
- **$\psi_k=\varphi_k$ para pmf no crecientes: [D] con $n=2$** (Teorema 3, §3.1: $F_i^{-1}$ es el piso de una función convexa); **[C, N] con $n\ge3$.** Sin ninguna brecha en 650 familias al azar ($L=3,4,6$), en los cuatro contraejemplos exactos a $\Phi,\Phi',\Phi''$ y en 23 ascensos adversarios (1327 evaluaciones), del mismo tipo que sí rompió $\Phi''$ (§3). Con pmf cualesquiera falla (78 de 300): la monotonía importa.
- **Forma cola + cuerpo de las mínimas [N].** Con umbrales en *valores* falla en 8 de 500 familias (exp91). Con umbrales en *cuantiles* (átomos partidos) aparece en todas las familias con cola: 245 de 245, incluidas las 8 (§4).
- **El cuerpo NO es (A2) ni $\mathcal D_L$ (§5).** Los cuerpos de las mínimas tienen anchos iguales (81 de 84, como en JHW) y media por debajo del umbral de $\mathcal D_L$/Wang–Wang (84 de 84). Hace falta un enunciado nuevo. Lo dejo planteado en forma condicional exacta, (B$_t$).
- **Ruta a K_L sin $\psi=\varphi$ como hipótesis (§6).** $\psi_k$ es afín en las marginales en cada celda combinatoria. Por eso "existe $\pi$ con $E_\pi(S-k)_+\le\psi_k$ para todo $k$" es convexo por celdas y alcanza con chequear los vértices de cada celda. Esto prueba a la vez $\psi=\varphi$ y la existencia de la mínima en la celda. Es el "$\psi_k$ afín por celdas" que faltaba en `hacia_DL_y_KL.md` §2.
- **¿Segunda prueba corta de K3? Todavía no (§7).** Falta una reducción en $n$ análoga a quitar pares (Lema 3 de `DL.md`). Sin ella, la ruta da un chequeo finito para cada $(L,n)$, no para todo $n$.

## 1. La cota inferior de cuantiles en el retículo [D]

Notación. $X_i\sim p_i$ en $\{0,1,\dots\}$, $F_i$ su fda, $F_i^{-1}$ su cuantil. Para $q\in[0,1]$:
$$\mathrm{Top}_i(q)=\int_{1-q}^1F_i^{-1}(u)\,du,\qquad \mathrm{Bot}_i(q)=\int_0^qF_i^{-1}(u)\,du .$$
$\mathrm{Top}_i$ es la esperanza de la masa $q$ tomada desde arriba (partiendo el átomo del borde) y $\mathrm{Bot}_i$ la tomada desde abajo. Para $c\in[0,1]$ y $p=(p_1,..,p_n)$ con $0\le p_i\le c$ y $\sum_ip_i=c$:
$$\Gamma(p,c)=\sum_i\big[\mathrm{Top}_i(p_i)+\mathrm{Bot}_i(c-p_i)\big],\qquad \psi_k=\sup_{c,\,p}\ \big[\Gamma(p,c)-k\,c\big]\ (\ge 0\text{ con }c=0).$$

**Proposición 1.** Para cualquier acoplamiento $\pi$ de $p_1,..,p_n$ y todo $k$: $E_\pi(S-k)_+\ge\psi_k$. Es decir, $\varphi_k\ge\psi_k$.

*Prueba.* Agrandamos el espacio con una uniforme independiente y usamos la transformada distribucional (Rüschendorf): hay $V_i\sim U[0,1]$ con $X_i=F_i^{-1}(V_i)$ c.s.
- Sean $B_i=\{V_i>1-p_i\}$, con $P(B_i)=p_i$ y $E[X_i\mathbf 1_{B_i}]=\mathrm{Top}_i(p_i)$.
- $P(\bigcup B_i)\le\sum p_i=c$. Como el espacio no tiene átomos, hay un evento $A\supseteq\bigcup_iB_i$ con $P(A)=c$.
- Para $j$ fijo, $P(A\setminus B_j)=c-p_j$, así que $E[X_j\mathbf 1_{A\setminus B_j}]\ge\mathrm{Bot}_j(c-p_j)$: la menor esperanza sobre un evento de probabilidad $q$ es la de los cuantiles más bajos.
- Entonces $E[S\mathbf 1_A]=\sum_j\big(E[X_j\mathbf 1_{B_j}]+E[X_j\mathbf 1_{A\setminus B_j}]\big)\ge\Gamma(p,c)$.
- Además $E[S\mathbf 1_A]\le\int_{1-c}^1F_S^{-1}$, por la misma razón aplicada a $S$.
- Por último, $E(S-k)_+=\sup_{c'\in[0,1]}\big(\int_{1-c'}^1F_S^{-1}-kc'\big)\ge\int_{1-c}^1F_S^{-1}-kc\ge\Gamma(p,c)-kc$. Tomando supremo en $(p,c)$ se obtiene la cota. $\square$

Es la cota de la prueba del Teorema 3.1 de JHW, donde $A_S(u)=\bigcup_i\{X_i>y_i(u)\}$. Acá los umbrales van en el nivel uniforme $V_i$, no en el valor. No usa monotonía.

**Cálculo exacto** (`experimentos/exp92_cota_jhw.py`). $\Gamma-kc$ es lineal a trozos en $(p,c)$, y sus quiebres son:
- $p_i=\bar F_i(v^-)$ (quiebres de $\mathrm{Top}_i$);
- $c-p_i=F_i(v^-)$ (quiebres de $\mathrm{Bot}_i$);
- los bordes $p_i\in\{0,c\}$ y $c=1$.

El supremo está en un vértice del arreglo. Se enumeran todas las elecciones (un quiebre por coordenada, más $\sum p_i=c$, o una coordenada libre con $c$ en un quiebre) en `Fraction`. La lista de pares $(\Gamma,c)$ no depende de $k$: se calcula una vez por familia.

**Conexión con el dual de Bonferroni.** El dual óptimo que apareció en el contraejemplo a $\Phi''$ (intento 63), $s-3+\mathbf 1[x=0]+\mathbf 1[y=0]$, es de tipo cota de la unión. Es justamente lo que da $P(\bigcup B_i)\le\sum p_i$.

## 2. Cuándo se alcanza la cota: la cola de JHW [D]

**Proposición 2.** Sea $(p^*,c^*)$ un maximizador de $\psi_k$ con $c^*>0$. Un acoplamiento $\pi$ cumple $E_\pi(S-k)_+=\psi_k$ si y sólo si, con los $V_i$ de la prueba anterior (eligiendo la aleatorización), valen:
1. **(disjuntos)** los $B_i=\{V_i>1-p^*_i\}$ son disjuntos dos a dos y $A=\bigsqcup_iB_i$ tiene probabilidad $c^*$;
2. **(los demás chicos)** en $B_i$, cada $j\ne i$ cumple $V_j<c^*-p^*_j$. Es decir, $A\setminus B_j$ es el evento inferior de probabilidad $c^*-p^*_j$ de $X_j$;
3. **(nivel)** $A$ es un evento superior de $S$ con $\{S>k\}\subseteq A\subseteq\{S\ge k\}$ (salvo nulos).

*Prueba.* La igualdad $E(S-k)_+=\Gamma-kc^*$ obliga a que las tres desigualdades de la prueba de la Proposición 1 sean igualdades:
- la de la unión da 1;
- la de los $\mathrm{Bot}$ da 2 (con átomos, igualdad en esperanza obliga a usar sólo el cuantil inferior, salvo empates de valor, que se absorben eligiendo la aleatorización);
- las de $S$ dan 3.

La recíproca es la misma cuenta. $\square$

Ésta es la **cola de JHW en el retículo**: con probabilidad $c^*$, *exactamente una* coordenada está en su cuantil superior $p^*_i$ y todas las demás en su cuantil inferior.
- (E1) discreta: $\sum_i p^*_i=c^*$, que es la (E1) de JHW, $\sum\bar F_i(y_i)=x$.
- (E2) discreta: el ancho del evento chico de $X_j$ es $c^*-p^*_j$, como en (E2), $F_j(y_j-y)+\bar F_j(y_j)=x$.

La diferencia con el caso continuo es que **los átomos se parten**: un mismo valor puede estar a la vez en la parte chica y en el cuerpo (o en el cuerpo y en la grande). Por eso falla la versión con umbrales en valores (§4).

**Corolario.** Si para pmf dadas existe la suma mínima $S^*$ y además $\psi_k=\varphi_k$ para todo $k$, entonces un acoplamiento mínimo tiene la cola de JHW en cuantiles **en todos los niveles $k$ a la vez**: las colas de los distintos niveles quedan anidadas. Recíprocamente, la existencia de la mínima equivale a poder realizar todas esas colas a la vez sobre un mismo acoplamiento.

## 3. $\psi_k=\varphi_k$ para pmf no crecientes [C, N]

**Conjetura $\Psi$.** Si $p_1,..,p_n$ son pmf no crecientes en $\{0..L\}$, entonces $\varphi_k=\psi_k$ para todo $k$.

Evidencia (`exp92_cota_jhw.py`: $\psi_k$ exacta en $\mathbb Q$, $\varphi_k$ por LP HiGHS, tolerancia $10^{-9}$):

| Familias | Resultado | Salida |
|---|---|---|
| contraejemplos exactos a $\Phi$ (U1,U1,U6), $\Phi'$ (U2,U2,U6), $\Phi''$ ($L=4$ y $L=6$) | $\psi_k=\varphi_k$ en todo $k$ | consola, intento 65 |
| $L=4$, $n=3$, 300 al azar adelgazadas, $T>1$ | 300/300 | `exp92_azar_L4_n3.txt` |
| $L=3$, $n=4$, 200 | 200/200 | `exp92_azar_L3_n4.txt` |
| $L=6$, $n=3$, 150 | 150/150 | `exp92_azar_L6_n3.txt` |
| ascenso adversario sobre $\max_k(\varphi_k-\psi_k)$ (pesos en los vértices $U_k$, paso $1/24$, 80 pasos), $L=3$: 15 ascensos (844 evaluaciones); $L=4$: 8 ascensos (483) | **ninguna brecha** (máx. $1{,}6\cdot10^{-15}$) | `exp92_sube_L3_n3.txt`, `exp92_sube_L4_n3.txt` |
| **control:** pmf cualesquiera, $L=3$, $n=3$ | **78/300 con $\psi<\varphi$**, peor brecha 0,371 | `exp92_gen_control.txt` |

La cota no es trivialmente justa: con pmf no monótonas falla seguido. **Diferencia con $\Phi$:** $\Phi$ usaba sólo particiones (cada bloque de forma fija) y se rompía justo donde la cola necesita partir átomos y mezclar los roles "grande" y "chico" entre componentes. $\psi$ parte átomos por construcción.

### 3.1. $\Psi$ con $n=2$ [D]

**Teorema 3.** Sean $p_1,p_2$ pmf no crecientes con soporte finito en $\mathbb Z_{\ge0}$. Entonces $\psi_k=\varphi_k$ para todo $k$, y el acoplamiento contramonótono alcanza $\varphi_k$ para todo $k$ a la vez.

*Prueba.* Sea $L_i$ el máximo del soporte de $p_i$. Como $p_i$ es no creciente, su soporte es $\{0..L_i\}$ y $p_i(v)>0$ ahí.

*Paso 1: $F_1^{-1}$ es el piso de una función convexa.* Sea $H_1$ la poligonal que une los puntos $(F_1(v-1),\,v)$ para $v=0..L_1+1$, con $F_1(-1)=0$; el último punto es $(1,L_1+1)$.
- Entre $v$ y $v+1$ la abscisa avanza $p_1(v)$ y la ordenada $1$, así que la pendiente es $1/p_1(v)$.
- Esa pendiente es no decreciente porque $p_1$ es no creciente. Luego $H_1$ es convexa.
- En $[F_1(v-1),F_1(v))$ vale $F_1^{-1}(u)=v$ y $H_1(u)\in[v,v+1)$. Entonces $F_1^{-1}=\lfloor H_1\rfloor$.

*Paso 2: lo mismo para la segunda coordenada.* Con $H_2$ construida igual para $p_2$, $F_2^{-1}(1-u)=\lfloor H_2(1-u)\rfloor$ para casi todo $u$, y $u\mapsto H_2(1-u)$ también es convexa.

*Paso 3: $g$ casi no tiene jorobas.* Sean $g(u)=F_1^{-1}(u)+F_2^{-1}(1-u)$ y $H(u)=H_1(u)+H_2(1-u)$. $H$ es convexa y $H-2<g\le H$. Para $u_1<u_2<u_3$:
$$g(u_2)\le H(u_2)\le\max(H(u_1),H(u_3))<\max(g(u_1),g(u_3))+2.$$
Como $g$ es entera, $g(u_2)\le\max(g(u_1),g(u_3))+1$.

*Paso 4: los eventos.* Fijemos $k$. No existen $u_1<u_2<u_3$ con $g(u_1)<k<g(u_2)$ y $g(u_3)<k$, porque eso pediría $g(u_2)\ge\max(g(u_1),g(u_3))+2$.
- Entonces, asignando los tramos con $g=k$ adentro o afuera, el conjunto $A=\{g>k\}\cup(\text{parte de }\{g=k\})$ se puede tomar de la forma $(0,p_2)\cup(1-p_1,1)$, con $c=p_1+p_2\le1$.
- Sea $U$ uniforme, con $X=F_1^{-1}(U)$ e $Y=F_2^{-1}(1-U)$ (contramonótono). Sobre $\{U>1-p_1\}$, $X$ está en su cuantil superior $p_1$ e $Y$ en su cuantil inferior $p_1=c-p_2$. Sobre $\{U<p_2\}$ pasa lo simétrico.
- Por lo tanto $E(S-k)_+=E[(S-k)\mathbf 1_A]=\Gamma(p,c)-kc\le\psi_k$.

*Paso 5: cierre.* Con la Proposición 1, $\psi_k\le\varphi_k\le E_{\rm contra}(S-k)_+\le\psi_k$. $\square$

**Observaciones.**
- La prueba no cita la minimalidad del contramonótono para $n=2$ (Tchen 1980): la reobtiene para estas marginales.
- Sin monotonía, $H_i$ no es convexa y aparecen jorobas de altura $\ge2$. Eso es consistente con el control de §3 (78/300 brechas con pmf cualesquiera, $n=3$).

**Chequeo exacto** (`exp95_psi_n2.py`, todo en $\mathbb Q$, todas las pmf $\sum_k(w_k/Q)U_k$ y todos los pares no ordenados):
- $L=3$, $Q=4$: 0 brechas en 630 pares; $L=3$, $Q=6$: 0 en 3570 pares; $L=3$, $Q=8$: 0 en 13695 pares; $L=4$, $Q=4$: 0 en 2485 pares.
- En $L=3$, $Q=6$ y en $L=4$, $Q=4$ (salidas `exp95_L3_Q6.txt`, `exp95_L4_Q4.txt`), 0 niveles con patrón estricto (<k, >k, <k).
- La corrida $L=3$, $Q=8$ se hizo con la primera versión del test (empates no tratados como comodines). Su cuenta de brechas, 0, vale porque $\psi$ y $\varphi$ no dependían del test; la salida no se guardó.
- La primera versión del test contaba los tramos con $g=k$ como "abajo". Así daba "no en U" en miles de niveles, aunque nunca hubo brecha. Con los empates como comodines da 0, como dice el Paso 4.

**$n=3$: abierto.** Con tres componentes no hay un acoplamiento explícito que juegue el papel del contramonótono.
- Idea a probar: una cola JHW construida *a mano*, en la que el grande $i$ va acoplado contramonótonamente con la suma de los chicos. Para eso habría que mostrar que la suma de dos chicos tomados de sus cuantiles inferiores, con la dependencia adecuada, sigue teniendo $H$ convexa.
- No lo intenté en esta sesión.

## 4. Forma cola + cuerpo de las mínimas [N]

**Versión en valores** (`exp91_jhw_forma.py`). Umbrales enteros $b_i\le a_i$:
- cuerpo $=\{b_i\le x_i\le a_i\ \forall i,\ S\in\{c,c+1\}\}$;
- cola $=\{S\ge c+2$, exactamente un $x_i\ge a_i$ y los demás $x_j\le b_j\}$.

Se busca en forma exhaustiva un acoplamiento mínimo con soporte ahí.

| | sin cola | JHW | **NO** | sin mínimo | salida |
|---|---|---|---|---|---|
| $L=3$, $n=3$, 300 | 110 | 187 | **3** | 0 | `exp91_L3_n3.txt` |
| $L=4$, $n=3$, 200 | 40 | 155 | **5** | 0 | `exp91_L4_n3.txt` |

$L=4$, $n=4$ y $L=3$, $n=4$ se cortaron a mano (búsqueda de umbrales de tamaño $15^4$).

En la primera falla de $L=3$ (`exp91_L3_n3.txt`), toda mínima pone masa $\ge1/24$ en el punto de cola $(1,2,0)$, con dos coordenadas positivas, mientras el cuerpo usa $x_1=0$ (LP de masa mínima, consola). En valores no hay forma JHW: el átomo $x_1=1$ está a la vez en la parte chica de la cola y en el cuerpo.

**Versión en cuantiles** (`exp93_jhw_cuantil.py`). Para $t=(t_i)$ con $c'=\sum t_i$, cada $p_i$ se parte en tres piezas por cuantiles: chica $[0,c'-t_i]$, cuerpo $[c'-t_i,1-t_i]$, grande $[1-t_i,1]$. El LP pide:
- $\beta$ (cuerpo, $S\in\{c,c+1\}$) con marginales iguales a las piezas de cuerpo;
- $\tau_i$ (cola con grande $i$, $S\ge c+2$, o $\ge c+1$ en la versión "débil"), cuya marginal $i$ es la pieza grande de $i$ y que, sumadas sobre $i\ne j$, dan como marginal $j$ la pieza chica de $j$;
- $\beta+\sum\tau_i$ con $E(S-k)_+=\varphi_k$ para todo $k$.

Los candidatos $t$ son los maximizadores exactos de $\psi_{c+1}$ (Proposición 2 con $k=c+1$).

| Familias | sin cola | JHW cuantiles ($S\ge c+2$ en la cola) | JHW cuantiles débil ($S\ge c+1$) | **NO** | salida |
|---|---|---|---|---|---|
| las 8 fallas de exp91 | – | 0 | 8 | **0** | `exp93_casos_exp91_salida.txt` |
| $L=3$, $n=3$, 200 | 74 | 125 | 1 | **0** | `exp93_azar_L3_n3.txt` |
| $L=3$, $n=4$, 60 | 39 | 21 | 0 | **0** | `exp93_azar_L3_n4.txt` |
| $L=4$, $n=3$, 120 | 22 | 91 | 7 | **0** | `exp93_azar_L4_n3.txt` |

La versión débil es la natural en el retículo. En JHW $h\ge d$ y la cola toca el borde del cuerpo; acá eso es que la cola use $S=c+1$, el valor de arriba del cuerpo.

## 5. El cuerpo: enunciado exacto (para coordinar con (A2))

**Datos de las mínimas** (`exp94_cuerpos_jhw.py`, salida `exp94_cuerpos_L4_n3.txt`, $L=4$, $n=3$, 84 familias con cola). Las piezas de cuerpo $q_i$, normalizadas y corridas a $\{0..\ell_i\}$:
- **tienen anchos iguales** $\ell_1=\dots=\ell_n$ en 81 de 84, como el $[y_i-y,y_i]$ de ancho común $y$ en JHW;
- son no crecientes en 75 de 84; en las otras 9 el primer átomo está cortado por el cuantil y queda menor que el siguiente;
- **ninguna cumple la condición de media de $\mathcal D_L$ / Wang–Wang**, $\mu_q\ge\max\ell_i$ (0 de 84). Un ejemplo con $c=1$: tres piezas en $\{0,1,2\}$, con $\mu_q=1{,}79<2$ y suma $\in\{1,2\}$.

**Consecuencia.** El cuerpo **no** es un caso de $\mathcal D_L$ ni de (A2): está por debajo del umbral de media. (A2) y $\mathcal D_L$ piden $\mu\ge L$, y $U_{L-2}+U_L$ muestra que ese umbral es justo *para pmf arbitrarias*. El cuerpo de JHW vive por debajo y se mezcla gracias a la forma especial que le deja la cola: anchos iguales y piezas que son truncaciones por cuantiles de la misma pmf.

**Hipótesis naturales que NO alcanzan** (`exp94_cuerpo.py`, LP al azar, $n=3,4$, anchos $\le3$):
- pmf no crecientes salvo el primer átomo, con media en $[s,s+1]$ y las condiciones de soporte necesarias (S): falla en 48 de 400 (monótonas) y en 64 de 400 (primer átomo libre);
- con la condición de media de Wang–Wang (W): **0/600 fallas si las piezas son no crecientes** (es $\mathcal D_L$ corrido, consistente con `DL.md`); 27/300 y 17/300 fallas si el primer átomo es libre.

**Enunciado del cuerpo, forma condicional exacta (B$_t$).** Sean $p_1,..,p_n$ pmf no crecientes en $\{0..L\}$, $c=\min\operatorname{sop}S^*$ y $(t,c')$ un maximizador de $\psi_{c+1}$ con $c'=\sum t_i$. Las piezas de cuerpo $q_i=p_i|_{[c'-t_i,\,1-t_i]}$ (masa $1-c'$, átomos partidos) admiten un acoplamiento con $S\in\{c,c+1\}$ **que, pegado a la cola de la Proposición 2, da $E(S-k)_+=\psi_k$ para todo $k$.**
- Es lo que verifica el LP de exp93.
- Como enunciado autónomo **no** se reduce a (A2): necesita una hipótesis que use la cola (anchos iguales y la relación de media que fija el maximizador de $\psi_{c+1}$), y todavía no la tengo en forma cerrada.
- **Para coordinar:** no hay solapamiento con el trabajo de (A2-3) y (A2-4\*). Los vértices del cuerpo sí son tuplas de uniformes en intervalos (por (T), ya probado) y aristas con un extremo $U\{1..b\}$ (primer átomo cortado). Esas aristas son una extensión de (A2) con inicios distintos. Sólo entrarían si se encuentra una condición convexa para el cuerpo, que hoy no existe.

## 6. Ruta a K_L: $\psi$ afín por celdas

Para cada $k$ fijemos un **tipo combinatorio** $\sigma$ de vértice de §1: qué quiebre usa cada coordenada y en qué intervalo de valores cae el corte de cada $\mathrm{Top}_i/\mathrm{Bot}_i$.
- Con $\sigma$ fijo, $p^\sigma$ y $c^\sigma$ son lineales en las marginales (colas y fda).
- $\Gamma(p^\sigma,c^\sigma)$ es afín en las marginales: es una suma de $v\cdot p_i(v)$ más (resto lineal)$\times$(valor del corte fijo).
- La validez de $\sigma$ ($0\le p_i\le c\le1$ y los cortes en los intervalos elegidos) son desigualdades lineales.

Entonces $A_{\sigma,k}(p)=\Gamma(p^\sigma,c^\sigma)-kc^\sigma$ es una **minorante afín de $\varphi_k$ en el politopo $R_\sigma$** donde $\sigma$ es válido.

**Lema (convexidad por celdas) [D].** Sea $R=\mathcal C^n\cap\{T>1,\ \mu\le L\}\cap\bigcap_kR_{\sigma_k}$ (un politopo). El conjunto
$$\{p\in R:\ \exists\pi\text{ que acopla }p\text{ con }E_\pi(S-k)_+\le A_{\sigma_k,k}(p)\ \forall k\}$$
es convexo, porque las restricciones son lineales en $(p,\pi)$ y se proyecta. Si contiene los vértices de $R$, contiene a $R$. En cada $p\in R$ hay entonces un $\pi$ con $E_\pi(S-k)_+\le A_{\sigma_k,k}(p)\le\psi_k\le\varphi_k$: **$\pi$ es mínimo y, de paso, $\psi=\varphi$ en $R$.**

Las celdas $\bigcap_kR_{\sigma_k}$, con $\sigma_k$ recorriendo los maximizadores, cubren la región. Una advertencia: en un vértice de la celda donde $\sigma_k$ ya no es el maximizador, $A_{\sigma_k,k}<\psi_k$ y el chequeo puede fallar aunque la mínima exista. En ese caso hay que subdividir la celda o elegir otra $\sigma_k$; el lema da una condición suficiente, no un "si y sólo si". Para $(L,n)$ fijos, **K_L se reduce a un chequeo finito exacto**: LP en los vértices de cada celda, con aritmética racional como en exp88. Es el esquema que pedía `hacia_DL_y_KL.md` §2 ("cota inferior afín por celdas"), ahora con una cota que, por lo visto en §3, sí es justa. **No está implementado.** Lo que cuesta es enumerar las celdas, que son muchas: un tipo por cada $k$.

## 7. ¿Da esto una segunda prueba corta de K3?

**Todavía no.** Lo que tiene y lo que le falta:
- **Lo que daría:** para $L=3$ y $n$ fijo, un chequeo finito por celdas (§6), en vértices y con certificados exactos, como $\mathcal D_3$. Sin el Teorema R, sin $\bar\pi$, sin tipos.
- **Lo que falta para "todo $n$":** $\mathcal D_L$ maneja $n$ arbitrario con el Lema 3 (sacar pares $U_v,U_v$ que suman $v$ constante), que reduce a familias irreducibles finitas. En K_L con $T>1$ y $\mu<L$:
  - $n$ no está acotado, porque muchas componentes pueden tener $p_i(\{1..L\})$ chico;
  - sacar un par contramonótono cambia $c=\min\operatorname{sop}S^*$ y la cola, y no conmuta con la estructura de §2.

  Haría falta un lema de reducción en $n$ propio de K_L (por ejemplo, fusionar dos componentes con poca masa positiva en una sola pmf no creciente sin cambiar los $\varphi_k$). No lo tengo.
- **Comparación honesta:** para la parte $\mu\ge3$, $\mathcal D_3$ ya dio la prueba corta. Para K3 ($T>1$, $\mu<3$) la ruta JHW aporta la estructura (§2, §4) y la cota justa conjetural (§3), pero no un argumento cerrado.
- **Test barato que sí queda:** implementar §6 para $L=3$, $n=2,3$ y comparar con la prueba existente de K3. Si las celdas son pocas, eso valida el método, como $\mathcal D_3$ validó la reducción de $\mathcal D_L$.

## 8. Archivos

- `experimentos/exp91_jhw_forma.py`, salidas `exp91_L3_n3.txt`, `exp91_L4_n3.txt` (y `exp91_L3_n4.txt`, `exp91_L4_n4.txt`, cortadas).
- `experimentos/exp92_cota_jhw.py` ($\psi_k$ exacta), salidas `exp92_azar_*.txt`, `exp92_gen_control.txt`, `exp92_sube_*.txt`.
- `experimentos/exp93_jhw_cuantil.py`, entradas y salidas `exp93_casos_exp91.txt`, `exp93_casos_exp91_salida.txt`, `exp93_azar_*.txt`.
- `experimentos/exp94_cuerpo.py` (hipótesis candidatas para el cuerpo, consola) y `exp94_cuerpos_jhw.py` (salida `exp94_cuerpos_L4_n3.txt`).
