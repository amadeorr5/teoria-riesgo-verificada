# Revisión — Proyecto 15 (refutación de la Conjetura 4.2 de Liu–Xia)

Fecha: 2026-12-03. Archivos revisados: `README.md`, `PRUEBA.md`, `INTENTOS.md` y `lean/Contraejemplo.lean`. El proyecto no tiene `TEOREMA.md`: los enunciados están en el README (l. 14–31) y en PRUEBA (l. 8–27).

Script: `experimentos/revision.py`, con la salida en `experimentos/revision_salida.txt`. Todo da OK. No usa nada de `exp01` a `exp09`. Resuelve la ecuación de Stein con la fórmula estándar de la solución, no con la representación por procesos de nacimiento y muerte del paper.

Fuentes descargadas el 2026-12-03 (fuente LaTeX de arXiv):
- Liu–Xia, arXiv:1906.10016**v2** (10/04/2020), archivo `20-04-07.tex`.
- Lu–Tan–Xia, arXiv:1810.04300**v2** (14/03/2024), archivo `arxiv_submission.tex`.

**Veredicto general.**
- El contraejemplo es correcto.
- Lo único que necesita de Liu–Xia es su convención f(0) = f(1). No necesita el Lema 4.1(iii).
- La Prop. 2 es correcta, pero su umbral es exactamente lo que ya da la prueba de Lu–Tan–Xia: ellos pierden un factor 2 al enunciarla. Hay que cambiar cómo se presenta (punto 4).

---

## 1. Fuentes y re-solución de la ecuación de Stein

| Afirmación | Dónde | Veredicto |
|---|---|---|
| Lema 4.1(iii): $C_{1\pm}$ con las fórmulas cerradas | README l. 23; PRUEBA l. 8 | **Correcto, textual.** El `.tex` dice: `\bc_{1-}(\lambda,k):=\frac{F(k-1)}{k\pi_k}\left(1-\frac{F(k-2)}{F(k-1)}\cdot\frac{\lambda}{k-1}\right)` y lo mismo para $C_{1+}$ con $\frac{\overline F(k+1)}{\overline F(k)}\cdot\frac{k}{\lambda}$. Ahí también están $\|\Delta f\|_{k-}=\sup_{i\le k-1}\lvert\Delta f(i)\rvert=C_{1-}\,\mathrm{Pn}(\lambda)\{h\}$ y la versión análoga para $k+$, con $h=\mathbf 1_{[k,\infty)}$ y $k\in\mathbb Z_+$. |
| Conjetura 4.2, textual | README l. 24 | **Correcto, textual:** "We conjecture that $\bc_{1-}(\lambda,k)>\bc_{1+}(\lambda,k)$ for all $k>\lambda$ and the gap increases exponentially as a function of $k-\lambda$." |
| Las $C_{1\pm}$ de la conjetura son las constantes de Stein | README l. 14 | **Correcto.** La conjetura se enuncia justo después del Lema 4.1, con los mismos símbolos. Su motivación es la representación $\Delta f(i)=f(k)(\mathbb E e^{-\tau_{i,k-1}}-\mathbb E e^{-\tau_{i-1,k-1}})$. $C_1=\max(C_{1-},C_{1+})$ (Steinconstantnew1) es la constante que se usa en sus teoremas. |
| La convención del paper: $f(0)=f(1)$ | (no citada en el proyecto) | **Hay que agregarla.** El paper dice textualmente "we set $f(0)=f(1)$ and $f(j)=0$ for $j<0$". Con eso $\Delta f(0)=0$. Es necesaria: $f(0)$ no entra en la ecuación de Stein, así que sin la convención $\sup_{i\le k-1}$ no está determinado. |
| Re-solución independiente con λ = 3/2, k = 2 | PRUEBA l. 19 | **Confirmado (V1).** Uso $f(j+1)=\frac{1}{\lambda\pi_j}\sum_{i\le j}\pi_i(h(i)-p)$ para $j<k$, y la suma por la cola para $j\ge k$. El residuo de la ecuación es $<10^{-60}$. Resultados: <br>• $\Delta f(0)=0$; <br>• $\Delta f(1)=-P(Y\ge2)/\lambda^2$, así que $\sup_{i\le1}\lvert\Delta f\rvert/P(Y\ge2)=\mathbf{4/9}$; <br>• $\Delta f(2)/P(Y\ge2)=\mathbf{0{,}470663014540181}$, y $\Delta f(i)$ decrece en $i\ge2$, así que el sup está en $i=2$; <br>• las dos cifras coinciden con las fórmulas cerradas a $10^{-45}$. |
| El contraejemplo no depende del Lema 4.1(iii) | PRUEBA l. 17 ("salvo el Lema 4.1(iii)") | **Se puede quitar la salvedad.** Con la convención $f(0)=f(1)$, $\sup_{i\le1}\lvert\Delta f\rvert=\lvert\Delta f(1)\rvert$ sale de dos valores explícitos de $f$. A su vez, $\sup_{i\ge2}\lvert\Delta f\rvert\ge\Delta f(2)$, y $\Delta f(2)$ es exactamente la fórmula cerrada de $C_{1+}$. Ni siquiera hace falta la monotonía del Lema 4.1(ii). |
| Control en una grilla | — | **Confirmado (V1).** 350 pares (λ, k), con λ ∈ [0,3; 11,5] y 2 ≤ k > λ. La solución directa coincide con el Lema 4.1(iii) en todos. Las 11 fallas de la conjetura están **todas** en $k=\lceil\lambda\rceil$, como dice el README (l. 33). |

## 2. Lema 1 y Prop. 3

| Afirmación | Dónde | Veredicto |
|---|---|---|
| $C_{1-}>C_{1+}\iff G>0$, con $G=[(x-\lambda)(x+\lambda)+x]ab-\lambda m[xa-\lambda b]$ | PRUEBA l. 10–13 | **Correcto (V2, sympy).** $C_{1-}-C_{1+}=C_0\cdot G/(x\,ab\,\lambda)$ con $C_0>0$, así que tienen el mismo signo. Los pasos $F(k-2)=a-m$, $\overline F(k+1)=b-\pi_k$ y $k\pi_k=\lambda m$ son correctos. |
| La forma (⋆): $G/m^2=s(cr-\lambda x)+\lambda^2r$, así que $G>0\iff r>\lambda xs/(\lambda^2+cs)$ | PRUEBA l. 12–13 | **Correcto.** El despeje necesita $\lambda^2+cs>0$, y alcanza con $c>0$. La hipótesis "$x\ge\lambda$" de la l. 12 es más de lo necesario. |
| Prop. 3: $G=2{,}75E-12{,}5E^2$ con $E=e^{-3/2}$, y $G<0\iff e^3<(50/11)^2$ | PRUEBA l. 17–18 | **Correcto (V2, exacto).** Con λ = 3/2 y x = 1 vale $c=-1/4<0$, así que (⋆) no se aplica, pero $G$ sí, y la prueba usa $G$. $G<0\iff E>11/50\iff e^{3/2}<50/11$. $e^3=20{,}0855<20{,}6612$. |
| C1− = 0,444444 y C1+ = 0,470663 | PRUEBA l. 19 | **Confirmado** a 15 cifras. |
| "La falla ocurre exactamente para λ > λ₂ ≈ 1,40" con k = 2 | PRUEBA l. 19 | Está rotulado [N]. No lo re-verifiqué más allá de la grilla: en ella λ = 1,7 falla con k = 2 y λ = 1,0 no. |

## 3. Lean (`lean/Contraejemplo.lean`)

- **Compilación:** ver el resultado al final de esta sección.
- **Fidelidad, correcta:**
  - `pmf`, `F` (suma finita) y `Fbar` (`tsum` de `pmf l (i+n)`) son las definiciones del paper.
  - `C1minus` y `C1plus` copian el Lema 4.1(iii) carácter por carácter. Hay resta natural en `F l (k - 1)` y `F l (k - 2)`, lo cual es correcto con k = 2; el divisor es `(k:ℝ) - 1`, en reales.
  - El enunciado de `contraejemplo` es `3/2 < 2 ∧ C1minus (3/2) 2 < C1plus (3/2) 2`, con λ y k sin trampa.
- **$F+\overline F=1$** (`F_add_Fbar`, l. 47–50): correcto.
  - Sale de `hasSum_pmf`, que es la serie de exp por $e^{-\lambda}$, más `Summable.sum_add_tsum_nat_add`.
  - Es la única conexión entre la cola infinita y los valores finitos que se usan ($\overline F(2)=1-\tfrac52E$ y $\overline F(3)=1-\tfrac{29}{8}E$). No hay `axiom` ni `sorry` que la reemplace.
- **`Real.exp_one_lt_d9`:** cotejado en Mathlib (`Analysis/Complex/ExponentialBounds.lean`, l. 41: `exp 1 < 2.7182818286`).
  - La cadena es $e^{3/2\cdot2}=e^3<2{,}7182818286^3=20{,}0855\ldots<(50/11)^2$, después $e^{3/2}<50/11$ (`nlinarith` con $e^{3/2}>0$) y por último $E>11/50$.
  - $E<2/5$ sale de `Real.add_one_lt_exp`.
  - La desigualdad final es $\tfrac{1-29E/8}{1-5E/2}<\tfrac{9}{20}$, que equivale a $E>11/50$, más $C_{1-}=4/9$.
- **Lo que queda fuera de Lean:** la identificación de $C_{1\pm}$ con $\sup\lvert\Delta f\rvert/P(Y\ge k)$, y está bien declarado (README l. 47). Por el punto 1, se podría formalizar sin el Lema 4.1, con sólo $f(1)$, $f(2)$ y $f(3)$ de la solución explícita, si se quisiera cerrar del todo.

**Compilación:** `lake env lean proyectos/15-stein-poisson-colas/lean/Contraejemplo.lean` termina con código 0 en 2 min 56 s (la máquina estaba cargada; un primer intento con `timeout 590` se cortó). No hay errores ni `sorry`. `#print axioms SteinPoisson.contraejemplo` da `[propext, Classical.choice, Quot.sound]`: sólo los axiomas estándar.

## 4. Prop. 2 (versión corregida lejos de la media)

| Afirmación | Dónde | Veredicto |
|---|---|---|
| Las cotas $r>\lambda/(x+1)+\lambda^2/((x+1)(x+2))$ y $\lambda xs/(\lambda^2+cs)<\lambda x/c$ | PRUEBA l. 24–25 | **Correcto.** Son los dos primeros términos de $r=\sum_{j\ge1}\lambda^jx!/(x+j)!$, y para la segunda alcanza con $c>0$. |
| Reducción a $x(x+1)\ge\lambda(x+2+\lambda)$ y la raíz $x^*$ | PRUEBA l. 26 | **Correcto (V3, sympy).** $(x+2+\lambda)c-x(x+1)(x+2)=\lambda[x(x+1)-\lambda(x+2+\lambda)]$, con $x^*=[(\lambda-1)+\sqrt{(5\lambda+1)(\lambda+1)}]/2$, que da $k^*=[(\lambda+1)+\sqrt{(5\lambda+1)(\lambda+1)}]/2$. Además $x^*>\lambda$, así que $c>0$. |
| "Es exactamente la mitad del umbral de LTX" | README l. 6, 26; PRUEBA l. 27 | **Correcto como hecho.** La Prop. 1 de LTX v2 (§2.4) dice textualmente "When $k\ge(\g+1)+\sqrt{(\g+1)(5\g+1)}$, we have ${\mathfrak C}_{1-}>{\mathfrak C}_{1+}$", y la mitad de eso es $k^*$. Sus (22)–(23) coinciden con el Lema 4.1(iii). **Pero la presentación es engañosa, ver abajo.** |
| Barrido numérico | PRUEBA l. 27 | **Confirmado (V3).** No hay violaciones con $k\ge k^*$ en 1693 pares, ni con $k\ge\lambda+1$ en la misma grilla. Esto último es [N]. |

**Hallazgo sobre la Prop. 2.** La prueba de LTX (Apéndice, "Proof of Proposition 1") hace exactamente lo mismo que la nuestra:
- acota $\pi_k/\overline F(k+1)\le\pi_k/\pi_{k+1}=(k+1)/\lambda$, que equivale a quedarse con dos términos de $r$;
- tira el factor $1+\pi_{k-1}/F(k-2)\ge1$, que equivale a reemplazar $\lambda xs/(\lambda^2+cs)$ por $\lambda x/c$;
- termina con "It is easy to verify that the desired inequality holds if the condition is satisfied".

Su desigualdad final es $(1+\tfrac{k+1}{\lambda})\tfrac{\lambda^2}{k(k-1)}<1$, que es $k^2-(\lambda+1)k-\lambda(\lambda+1)>0$, y eso da exactamente $k>k^*$ (V4). O sea: **LTX enunciaron un umbral el doble de grande del que su propia prueba da.** La Prop. 2 no mejora su método: corrige su aritmética.
- **Recomendación:** presentarla como "la prueba de LTX da en realidad $k^*$, la mitad del umbral enunciado", y no como una mejora propia.
- Lo que sí es nuevo es la reformulación (⋆) (Lema 1). El aporte real a la versión corregida sería la ventana central $\lambda+1\le k<k^*$, que sigue abierta.

## 5. Novedad

- **Citas (OpenAlex, 2026-12-03):** 5 trabajos citan a Liu–Xia (doi 10.1017/jpr.2020.47): LTX (MCAP 2026), Čekanavičius–Novak (Probab. Surveys 2022), "Birth, death, coincidences…" (MCAP 2023), myresearchgo (2025) y Novak, *Methods of Poisson approximation* (Probab. Surveys 23, 2026, 377–427, doi 10.1214/26-ps38, acceso abierto según OpenAlex). Coincide con el README l. 27–30.
- **Novak 2026:** no lo pude leer.
  - Project Euclid responde a curl con una página de Incapsula (bloqueo antibot), tanto el `.full` como el `.pdf`.
  - WebFetch recibe una página vacía.
  - Lo que dice el otro revisor (cita genérica, sin "conjecture" ni "counterexample" en el cuerpo, con confianza moderada) **no lo pude confirmar**. Queda como riesgo residual, igual que en el README l. 32.
- **LTX tiene borradores comentados (hallazgo).** La fuente LaTeX v2 tiene secciones dentro de `\begin{comment}` y líneas con `%`: "On a conjecture in [LX]: Old" y "Old2", y una línea de la introducción, "We further demonstrate … that the conjecture raised in [LX] does NOT hold in general".
  - En esos borradores los autores afirmaban que la conjetura falla, con un argumento equivocado: el cociente que tiende a 0 implica que la conjetura vale para $k$ grande, no que falla. Además invertían el sentido de la conjetura.
  - Nada de eso está en el PDF compilado, y no contiene ningún contraejemplo.
  - No es una refutación previa, pero conviene mencionarlo, por honestidad y porque muestra que los autores de LTX (Lu, Tan y C. H. Xia, que no es el A. Xia de Liu–Xia) sospecharon de la conjetura.
  - Ojo: es material no publicado, así que en una nota se cita como "la fuente arXiv de LTX v2 contiene borradores comentados…", o directamente no se cita.
- **Búsqueda web** (2 búsquedas): no aparece ninguna refutación ni contraejemplo previo.

## Resumen de veredictos

1. **Fuentes:** Lema 4.1(iii) y Conjetura 4.2 textuales y correctos. La re-solución de Stein independiente da $C_{1-}=4/9<C_{1+}=0{,}4706630145$. **El contraejemplo vale.** Sólo depende de la convención $f(0)=f(1)$ del paper, que hay que citar, y no del Lema 4.1.
2. **Lema 1, (⋆) y Prop. 3:** correctos. La hipótesis $x\ge\lambda$ de (⋆) puede cambiarse por $c>0$.
3. **Lean:** las definiciones son fieles, $F+\overline F=1$ está probado desde la serie, y la cota usada es `exp_one_lt_d9`. Compila sin errores ni `sorry` y sólo usa los axiomas estándar.
4. **Prop. 2:** correcta, y el umbral es exactamente la mitad del de LTX. Pero eso es lo que da la propia prueba de LTX, así que hay que reformular cómo se presenta.
5. **Novedad:** no hay refutación previa visible. Novak 2026 no se pudo leer desde aquí, y hay borradores comentados de LTX que sospechaban de la conjetura sin contraejemplo.

## Pendientes sugeridos
- [ ] Citar la convención $f(0)=f(1)$ y quitar "salvo el Lema 4.1(iii)" de la Prop. 3.
- [ ] Reescribir cómo se presenta la Prop. 2: "la prueba de LTX ya da $k^*$".
- [ ] Leer Novak 2026 desde un navegador (Project Euclid bloquea clientes automáticos).
