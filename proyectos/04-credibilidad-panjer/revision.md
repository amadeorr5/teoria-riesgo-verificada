# Revisión independiente R9 — `TEOREMA.md` (proyecto 04)

Fecha: 2026-12-02. Revisión adversarial de `TEOREMA.md` (líneas citadas como `T:nn`) y `README.md` (`R:nn`).
Chequeo propio en `experimentos/revision.py`, escrito antes de mirar `exp01`–`exp06` y sin reutilizar su código. Salida resumida en §6.

## 0. Veredictos

| Afirmación | Veredicto |
|---|---|
| Encuadre frente a Park–Kim–Bae–Ahn (definiciones, "sólo suficientes", notación) | **Correcto**, con una trampa de notación en `R:37` y una salvedad sobre la clase de previas (G1) |
| Lema 0, Lema 2 | **Correcto** |
| Teorema 1 (1 ⇔ 2 ⇔ 3) | **Correcto con huecos menores que se pueden arreglar** (G2, G3) |
| Corolario 1 | **Correcto con un hueco que se puede arreglar**: falta enunciar (P0) (G4) |
| Corolario 2 y su cuadro | **Correcto** |
| Corolario 3 (no-go) | **Correcto con huecos que se pueden arreglar**: "cualquier vínculo" exige (P0) (G4); "falla para alguna previa" usa previas de dos puntos (G1) |
| Corolario 4 ((a,b,1)) | **Incorrecto tal como está escrito para las leyes truncadas en cero** (ETNB, logarítmica, BN truncada): la prueba no las cubre (G5). Creo que el enunciado es cierto y se puede arreglar |
| Proposición 4 | **Correcto** |
| Teorema 5 | **Correcto** (G6 es de redacción). El "cuadro completo" de `T:200-202` está **exagerado**: no es una dicotomía (G7) |
| Ejemplo 1 (77/138, 47/23) | **Correcto**: verificado en aritmética exacta y en Lean |
| Lean (`Contraejemplo.lean`, `Teorema.lean`) | **Compila**. Sin `sorry`. Axiomas: `propext`, `Classical.choice`, `Quot.sound`. Los enunciados dicen lo que se afirma y no hay trampas (ver §5) |

No encontré errores fatales. Los teoremas centrales (Teorema 1, Proposición 4, Teorema 5 y Ejemplo 1) se sostienen.

## 1. Cotejo con arXiv:2607.25623v1

Leí la versión HTML v1.
- **Modelo.** $N_t\mid R\sim$ Poisson$(\lambda_t\sigma_1(R_1))$ e $Y_{t,j}\mid R\sim$ Gamma$(a,\mu_t\sigma_2(R_2))$, donde el segundo parámetro es la **escala**: la media es $a\mu_tR$. La "a" del paper es la **forma** Gamma. `TEOREMA.md` la llama κ y usa (a,b) para Panjer (`R:51`). Coincide: la escala de la severidad es $\mu_t r$ (`T:15`), tanto en el paper como en `TEOREMA.md`.
- **Def. 2 ($\le_H$).** $n_{1:t}\le n'_{1:t}$ coordenada a coordenada, e $y_{j,k}\le y'_{j,k}$ para $k\le\min\{n_j,n'_j\}=n_j$. Los siniestros extra de $h'$ no se comparan con nada. `T:16` lo dice bien, y el movimiento M2 de `T:45` (agregar un siniestro arbitrario al final) es justamente lo que permite la definición.
- **Def. 3.** "for every $t\ge1$ and all histories $h_t\le_H h'_t$". La previa es parte del modelo, y `T:20` la cuantifica bien.
- **Sólo suficientes.** El paper habla de "sufficient conditions", nunca reclama necesidad, y §7 dice que los resultados de frecuencia están "limited to the Poisson and CMP settings" y propone "Extending the framework to richer frequency models". `R:35-37` lo cita bien.
- **Correspondencia de teoremas.** Thm 1: Poisson$(\lambda R)$ con $a\in(0,1]$ ↔ κ ≤ 1 (`T:121`). Thm 2: $\sigma_1=\sigma_2^b$, $b\ge a$ ↔ Poisson$(\lambda r^\beta)$ con β ≥ κ (`T:122`). Las dos coinciden.
- **Trampa de notación.** `R:37` dice "su Thm 2 (b ≥ a)" con la notación **del paper** (b es la potencia y a la forma), en el mismo documento donde (a,b) son los parámetros de Panjer. Hay que reescribirlo como "β ≥ κ".
- **(G1) Clase de previas.** El Modelo 1 del paper trabaja con una "prior density π". La necesidad del Teorema 1 (`T:68-74`) usa previas de **dos puntos**, que no tienen densidad. Para decir que "los Thms 1 y 2 del paper son exactos" (`T:127`) dentro de la clase del paper hace falta la Proposición 4. Esa proposición sí cubre toda previa no degenerada, con densidad o sin ella: Poisson$(\lambda r^\beta)$ con β < κ da $\varphi=r^{\beta-\kappa}$ estrictamente decreciente. Basta con citarla en `T:127`. En cambio, para el no-go del Corolario 3 con **vínculo arbitrario**, pasar de dos puntos a previas con densidad requiere un argumento de aproximación. Si $r\mapsto p_{t,n}(r)$ es continua, la desigualdad estricta en $x=0$ se conserva al reemplazar los átomos por densidades muy concentradas. Conviene agregarlo o enunciar el no-go para la clase de todas las previas.
- **Agregado posible.** Con el mismo Teorema 1, el Thm 3 del paper (Poisson$(\lambda R)$ con severidad de escala y A1: $-xg'/g\ge0$ y no decreciente) y el Thm 4 (CMP, con $q_n=\lambda r/(n+1)^{\nu}$ y la misma razón $c$ que la Poisson) también son exactos cuando 𝓡 es un intervalo: (C2) se reduce a $\Gamma_g(c)\le1$, es decir, $g$ no creciente, y (C1) a que $B$ sea cóncava. Eso es exactamente A1, o $a\le1$ en el Thm 4.

## 2. Teorema 1, línea por línea

- **Lema 0 (`T:25-26`).** Bien: si $\Gamma_g(c)<1/c$, entonces $g(cx)<g(x)/c$ en todo punto y la integral da una desigualdad estricta absurda.
- **Paso 1 (`T:45-48`).** Bien. La verosimilitud es simétrica dentro de cada período, así que el lugar donde se agrega el siniestro da lo mismo. Las historias intermedias no tienen que ser admisibles, porque sólo se usa $\ell=\prod$ de cocientes, y $L>0$ en todo 𝓡 por el soporte común y $g>0$.
- **Paso 2 (`T:50-54`).** M1 ⇔ (C1) bien, porque el factor $1/(\mu r)$ se cancela. M2: el cambio $x=y/(\mu r_2)$ recorre $(0,\infty)$, y el supremo puede valer ∞. Bien.
- **Paso 3 (`T:56-64`).** Lo de Chebyshev y la covarianza está bien con $f$ acotada y $\ell\in L^1(\Pi_h)$. La parte (b) también: Lema 0 ⇒ $q(r_2)\ge q(r_1)$ ⇒ orden de razón de verosimilitudes ⇒ acoplamiento.
  **(G2) Medibilidad.** En §1 no se pide que $r\mapsto p_{t,n}(r)$ sea medible, y hace falta para definir $L$, $m_\Pi$ y la posterior. Dentro del teorema se salva: con (P0), $p_{t,0}$ es monótona, y con (C2) y el Lema 0 cada $q_{t,n}$ es monótona, así que $p_{t,n}=p_{t,0}\prod q$ es medible, y $r\mapsto\bar F_r(x)$ es monótona y por lo tanto Borel. Pero `T:32` dice que (P0) "sólo se usa para la necesidad", lo cual es falso: también garantiza la medibilidad en la suficiencia. Arreglo: pedir medibilidad en §1.
- **Paso 5 (`T:68-74`).** La fórmula de $P(S>0\mid h)$ es correcta (la verifiqué). Con (P0), el orden en $x=0$ obliga a $\ell(r_2)\ge\ell(r_1)$. (C2) sale para todo $t$ y todo $n$ con $n+1\in\mathcal N_t$: hace falta $n\in\mathcal N_t$, que vale porque el soporte es un intervalo que contiene al 0, y (P0) para el período $t+1$. (C1) sale con $t=1$ gracias a $1\in\mathcal N_1$. Bien.
- **(G3) Observación `T:79`** ((C1) ⇔ $B$ cóncava). Es correcta si 𝓡 tiene interior no vacío. Con 𝓡 "intervalo" degenerado o numerable no vale. Basta precisarlo.
- **Verificación numérica (`revision.py` §B).** Hice 160 casos al azar: Poisson$(\lambda r^\beta)$, BN de media λr, BN con $a=Ar^\beta/(1+Ar^\beta)$ y binomial con chance $Cr^\beta$; Gamma(κ) con κ ∈ (0,2; 3); 2 o 3 átomos.
  - En los **52** casos donde (C1)+(C2) valen en los átomos, con previas de Dirichlet al azar y 225 pares $h\le_H h'$ de 1 o 2 períodos (incluyen montos subidos y siniestros agregados), hay **0 violaciones** en la predictiva completa (61 valores de $x$, incluido $x=0$).
  - En los **108** casos donde fallan, la historia del Paso 5 rompe el orden en $x=0$ en **108/108**.
  - Con una severidad bimodal (C1 falla), el movimiento M1 rompe el orden: 0,704 → 0,653.
  - Hubo un falso negativo en la primera corrida, que se debía a que yo truncaba una BN de media ~80 en $n=200$. Lo corregí con $n\le3000$.

## 3. Corolarios 1–4

- **Corolario 1 (`T:103-105`).** El álgebra $c\,\Gamma_g(c)=c^{\nu}$ es correcta. **(G4)** El enunciado no repite (P0), y la parte "sólo si" y la frase "falla para toda frecuencia" lo necesitan: si la frecuencia no depende de $r$, el argumento en $x=0$ no dice nada.
- **Lema 2 y su cuadro (`T:85-101`).** Rehice $xg'/g$ para las 6 severidades y todas las filas dan bien. $\theta_0>-\infty$ porque $B'_+$ es no creciente. La prueba de que ν > 0 es correcta.
- **Corolario 2 (`T:111-115`).** Bien: combinación convexa ($n=0$ da $a+b$ y $n\to\infty$ da $a$) y, en la binomial, $q_n=\frac{m-n}{n+1}\cdot$chance. La fila de BN de media λr la rederivé: $\frac{d}{dr}\log(ar^{-\kappa})\ge0\iff r\le(1-\kappa)\rho/(\kappa\lambda)$. Coincide.
- **Corolario 3 (`T:129-131`).** El argumento ($a(r)\ge a(r_0)(r/r_0)^\nu\to\infty$ contra $a<1$) es correcto y está certificado en Lean (`no_go`). Tiene dos huecos:
  - **(G4)** "con cualquier vínculo $r\mapsto(a(r),b(r))$, incluso con ρ dependiente de $r$" va más allá de la prueba. Con ρ variable se puede tener $p_0(r)$ constante, por ejemplo $(1-a)^\rho\equiv1/2$ con $a=r/(1+r)$ y $\rho=\log2/\log(1+r)$. Entonces (P0) falla y la necesidad del Teorema 1 no se aplica. En `revision.py` §D, ese vínculo **igual viola** el orden, en algún $x>0$ (diferencia de −0,072). Así que la afirmación parece cierta, pero no está demostrada. Arreglo: agregar "con (P0)" o probar una necesidad en $x$ chico (ver G5).
  - **(G1)** "falla para alguna previa": la previa es de dos puntos.
  - Además, `R:24-25` omite la hipótesis "$B$ cóncava" que tiene `T:129`.
- **Corolario 4 (`T:137-142`).** El álgebra para $n\ge1$ es correcta (pesos $1-2/(n+1)$ y $2/(n+1)$, no negativos), y $0\le a\le1$ también (la Sibuya tiene $a=1$, y el argumento sigue andando).
  **(G5)** La **ETNB, la logarítmica y la BN truncada** tienen $P(N=0)=0$ para todo $r$. Están fuera del marco de §1 (`T:12` pide soporte $\{0,\dots,m\}$ o $\mathbb N_0$), $q_{t,0}=p_1/p_0$ no está definido y (P0) falla. La necesidad del Teorema 1, que usa sólo $x=0$, no dice nada sobre ellas, porque $P(S>0)\equiv1$. Así que "quedan excluidas … la ETNB y la logarítmica" (`T:142`, `R:25-26`) **no está demostrado**. En `revision.py` §D, la logarítmica con $a=r/(1+r)$ viola el orden en algún $x>0$ (−0,062), así que el enunciado probablemente es cierto.
  Arreglo sugerido: hacer una versión del Paso 5 con $x\downarrow0$. Si $p_0\equiv0$, entonces $P(S\le x\mid r)\sim p_1(r)\,C\,(x/\mu r)^{\nu}/\nu$, y el papel de $p_0$ lo cumple $p_1(r)r^{-\nu}$. Hay que exigir que sea estrictamente monótona. Para las cero-modificadas con $p_0^M(r)$ libre también hay que suponer (P0) explícitamente.

## 4. Proposición 4 y Teorema 5

- **Proposición 4 (`T:148-155`).** La reescribí entera:
  - la factorización $T_y=Cy^{\nu-1}\mu^{-\nu}\varphi\,\psi$;
  - $\psi$ es no creciente con $\psi(0^+)=1$ (porque $B'\le\theta_0$);
  - convergencia dominada con $\varphi\in L^1(\Pi_h)$;
  - la covarianza es estrictamente positiva, porque $\Pi_h\sim\Pi$ no es degenerada;
  - $m_\Pi(h^{+y})<\infty$ sale gratis de $T_y\le C'\varphi$.

  En los casos de `T:155` la integrabilidad vale: si $h$ tiene un siniestro, $\varphi L$ es acotada en $(0,\infty)$. **Correcto.** Detalle menor: si la primera previa está concentrada en $(r^*,\infty)$, se le puede aplicar la Proposición 4 directamente (φ es estrictamente decreciente ahí), y conviene decirlo en §8.
- **Teorema 5 (`T:172-196`).**
  - (A): rederivé $\ell'$, $F=r^2\ell'$, $F'$ y la fórmula de $s$. $s>0$ se cumple con margen (basta $(\rho+1)\lambda r_0>(1-\kappa)(\rho+\lambda r_0)$, que es más débil que $r_0>r^*$). La concavidad estricta de $F$, la raíz única y $\ell''(r_0)<0$ también están bien.
  - (B): verifiqué la cota $Z_T\le C/\sqrt T$ (la parte $J^c$ usa $\int e^{\ell-\ell_0}d\Pi\le1$, que vale para cualquier Π), la de $\Pi_T(A),\Pi_T(B)\ge c$, la de $\Pi_T(J^c)=O(\sqrt T e^{-T\eta})$ y la cota de la covarianza $\ge c^2m^2/T-O(\sqrt Te^{-T\eta})$. El factor ½ está bien contado.
  - (C): usa sólo el paso al límite de la Proposición 4, no la monotonía de φ. Bien.

  **(G6)** El enunciado "Π tiene una densidad π continua y positiva en $r_0$" hay que precisarlo. La prueba sólo usa que $\Pi|_J$ sea absolutamente continua, con densidad entre $c_1$ y $c_2$. Fuera de $J$, Π puede tener átomos. Es un problema de redacción, no un error.
  **Numérico (§C).** Usé previa uniforme sobre $[r_0\pm r^*/2]$ con $r_0=1{,}02\,r^*$ (muy cerca del umbral), monto $y$ finito ($10^{-6}$ y $10^{-3}$, no sólo el límite) y mpmath con 30 dígitos:
  - con $(\rho,\lambda,\kappa)=(5,1,0{,}25)$ hay violación desde $T=10$ hasta $T=5000$. La diferencia cae como $1/T$ y la confirmé con 45 dígitos;
  - con $(2,1,0{,}5)$, lo mismo;
  - con la previa U$(0,r^*]$ no hay violación.
- **(G7) "Cuadro completo" (`T:200-202`) y `R:32`.** No es una dicotomía. Con $\rho=2$, $\lambda=1$, κ = 0,5 y $r^*=2$, la previa de dos puntos $\{0{,}4;\ 3\}$ pone masa **más allá de $r^*$** y aun así cumple el orden. La razón es que $\varphi(3)=0{,}346\ge\varphi(0{,}4)=0{,}264$, así que (C2) vale en $\{0{,}4;3\}$ y el Teorema 1 con $\mathcal R=\{0{,}4;3\}$ da el orden. La fuerza bruta lo confirma: el peor caso es $-2\cdot10^{-16}$, es decir, 0. Lo correcto es que el orden vale para soporte en $(0,r^*]$ y falla para previas con densidad continua y positiva más allá de $r^*$ (o con soporte en $(r^*,\infty)$), y que **entre los dos casos hay previas** (discretas o a ambos lados de $r^*$) **que pueden cumplirlo**. La frase "falla para toda previa Gamma, lognormal, etc., con cualquier κ > 0" sí es correcta.

## 5. Lean

`lake env lean` sobre copias con `#print axioms` agregado: los dos archivos compilan, no tienen `sorry`, y todas las declaraciones dependen sólo de `[propext, Classical.choice, Quot.sound]` (`viola_orden_estocastico`, `baja_la_prima`, `w2_h'`, `cheb_finito`, `dos_puntos_necesidad`, `panjer_combinacion`, `no_go`).
- `Contraejemplo.lean`: `p0`, `p1`, `dens`, `w2`, `probPos` y `mediaS` (con $E[S\mid r]=r\cdot r$) coinciden con mis cuentas a mano.
  - División por cero: los denominadores son $1+r$, $r\in\{1,2\}$ y sumas positivas, así que no aparece el $x/0=0$ de Lean.
  - No hay restas en ℕ (todo está en ℝ).
  - Lo que **no** se certifica es la regla de Bayes ni la parte de teoría de la medida (el propio archivo lo dice en las líneas 14-15). Es honesto.
- `Teorema.lean`:
  - `cheb_finito` es la desigualdad de Chebyshev cruzada, sin dividir. Vale incluso sin pedir $L\ge0$, así que es más general que lo que se necesita.
  - `dos_puntos_necesidad` es álgebra trivial.
  - `panjer_combinacion` está bien: hace el cast de $n$ a ℝ y no hay trampas con ℕ.
  - En `no_go` las hipótesis no son vacías: `hunb` fuerza que $R$ no sea vacío. La conclusión es $a(r_0)\le0$, que junto con $a\ge0$ da $a\equiv0$.
  - Ninguno de los cuatro formaliza el modelo con historias. `R:47-48` lo reconoce.

## 6. Salida de `revision.py` (resumen)

```
A. w(h)=2/5, w(h')=8/23; P(S2>0): 17/30 -> 77/138; E[S2]: 11/5 -> 47/23; umbral y = log(9/4) = 2 log(3/2)
B. {'crit_si_sin_viol': 52, 'crit_si_con_viol': 0, 'crit_no_paso5_viola': 108, 'crit_no_paso5_noviola': 0}
   bimodal (C1 falla): P(S>0) 0.703934 -> 0.652946
C. (5,1,.25), r0=1.02 r*: T=1 no viola; T=10..5000 VIOLA (+1.4e-7 ... +5.2e-10)
   (2,1,.5): T=10..5000 VIOLA; previa U(0,r*]: no viola (T=1,20,200)
   dos puntos {0.4, 3}, r*=2: (C1,C2)=(True,True), peor diferencia -2.4e-16 -> el orden VALE
D. BN con p0 = 1/2 constante: viola en x>0 (-7.2e-2); logarítmica: viola en x>0 (-6.2e-2)
```

## 7. Arreglos pedidos, por prioridad

1. **G5:** en el Corolario 4 y en `R:25-26`, sacar la ETNB, la logarítmica y la BN truncada, o agregar una necesidad en $x\downarrow0$ para $p_0\equiv0$.
2. **G7:** reescribir el "cuadro completo" de `T:200-202` y `R:32`: no es una dicotomía.
3. **G4:** agregar (P0) al Corolario 1 y al Corolario 3, y matizar "cualquier vínculo… ρ dependiente de r".
4. **G1:** en `T:127` citar la Proposición 4 para la clase de previas con densidad del paper. Para el no-go con vínculo arbitrario, agregar el argumento de aproximación (pide continuidad en $r$).
5. **G2/G3/G6:** medibilidad en §1, aclarar que (P0) también se usa en la suficiencia, interior no vacío en `T:79`, y la redacción de la hipótesis de densidad del Teorema 5.
6. `R:37`: "b ≥ a" → "β ≥ κ".
