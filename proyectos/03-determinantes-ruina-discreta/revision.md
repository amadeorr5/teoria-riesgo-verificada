# Revisión independiente R14 — proyecto 03 (determinantes D_n, modelo de riesgo discreto)

**Fecha:** 2026-12-02. **Revisor:** referee adversarial independiente (IA usada como herramienta de revisión, a pedido de Amadeo).
**Alcance:** `PRUEBA.md`, `lean/DeterminantesRuina.lean`, `nota/determinantes_ruina.tex`, `README.md`. Comparé contra los PDF de arXiv:2102.06987v3, arXiv:2104.14771v1 y la tesis de Coffman (epublications.vu.lt elaba:193202981), bajados por mi cuenta. Los scripts `exp01`–`exp04` del autor **no** se usaron: escribí `experimentos/revision.py` antes de mirarlos y sólo después comparé con `exp04_log.txt`.

## Veredicto resumido

| Afirmación | Veredicto |
|---|---|
| Conjetura 1 de Grigutis–Jankauskas (GJ), prima 2 | **Correcta.** Mismo D_n que el paper, prueba válida, Lean compila sin `sorry` con axiomas estándar. |
| Enunciado Lean `grigutis_jankauskas'` fiel al paper | **Sí.** Sin trampas de resta en ℕ, división ni hipótesis vacías (lo comprobé con una instancia concreta). |
| Prima κ general (Conjetura 2 de Coffman), PRUEBA §8 | **Correcta** (prueba en papel, no en Lean). El W_n coincide con el D_n de la tesis. |
| Teorema G (§9.1) | **Correcto** (en papel). La terminología "skip-free" del abstract es imprecisa. |
| Bi-estacional, Conjetura 2 de Alencenovič–Grigutis (AG) (s₀=0<s₁) | **Correcta** (en papel, más chequeo numérico exacto). |
| Conjetura 1 de AG impresa con el signo mal | **Confirmado.** D₀ = −(1+a+b+s₀)/s₀ < −1 siempre; la versión con signo invertido (Teorema B1) vale. |
| Autoría y declaración de IA en la nota | **Correctas.** |
| Citas | Correctas en lo esencial. A la de AG le faltan volumen y páginas, y la de Coffman tiene el año pendiente (`\VER`). |

No encontré errores matemáticos. Lo que sigue son observaciones menores y cosas por corregir en los textos.

## 1. ¿Es el mismo D_n que el del paper? (arXiv:2102.06987v3)

- Paper, ecs. (5)–(6) (p. 2–3): x₀=1, x₁=0, y₀=0, y₁=1 y f_n = h₀⁻¹(f_{n−2} − Σ_{i=1}^{n−1} h_{n−i} f_i), n ≥ 2. Ec. (8): D_n = det[[x_n, y_n],[x_{n+1}, y_{n+1}]] = x_n y_{n+1} − x_{n+1} y_n. Conjetura 1 (p. 4): para todo n ∈ ℕ₀, 1 ≤ D_{2n} ≤ D_{2n+2} y D_{2n+3} ≤ D_{2n+1} ≤ −1. La única hipótesis del modelo es h₀ > 0 (p. 2); κ = 2.
- PRUEBA.md l. 11–21: idéntico. Nota l. 57–66: idéntico.
- Lean l. 25–26: `EsSol` dice h₀ f(n+2) = f(n) − Σ_{i∈[1,n+2)} h(n+2−i) f(i), que es (5)–(6) con n+2 en lugar de n. Dentro de la suma i ≤ n+1, así que n+2−i ≥ 1: **no hay truncamiento de la resta en ℕ**. l. 30: `D n = x n * y (n+1) - x (n+1) * y n` ✔. En `sol` (l. 255–258), con i : Fin (n+1) se usa h(n+1−i) y sol(i+1), con n+1−i ≥ 1 ✔. `sol_esSol` muestra que `sol` cumple `EsSol` (l. 261–272), y los valores iniciales se chequean en l. 285 ✔.
- Hipótesis (l. 279–280): `0 ≤ h k`, `0 < h 0`, `∀ n, Σ_{k<n} h k ≤ 1`. Son más débiles que pedir una pmf, así que el teorema generaliza al del paper. La división por h 0 en `sol` es inocua porque h 0 > 0.
- **Compilación:** `lake env lean proyectos/03-determinantes-ruina-discreta/lean/DeterminantesRuina.lean` termina sin errores ni warnings, y `#print axioms` da `[propext, Classical.choice, Quot.sound]` ✔.
- **Las hipótesis no son vacías.** El `example` de l. 288–291 sólo verifica h ≥ 0 y h₀ > 0, **no** la hipótesis de sumas parciales. Por eso compilé aparte (en un scratch, sin tocar el archivo) una copia del archivo más:
  - `hc k = if k < 3 then 1/3 else 0`, con la prueba de las **tres** hipótesis (incluida `∀ n, Σ_{k<n} hc k ≤ 1`);
  - `theorem inst (n) : 1 ≤ D (xGJ hc) (yGJ hc) (2n) ∧ … := grigutis_jankauskas' hc …` (el axioma de salida es el estándar);
  - `xGJ hc 2 = 3 ∧ yGJ hc 2 = −1`, `D (xGJ hc) (yGJ hc) 1 = −3`, `D … 2 = 6`, todo por `simp`. Son los mismos valores que da el paper (x₂ = 1/h₀, y₂ = −h₁/h₀, D₁ = −1/h₀) y que mi script en racionales (D₀..D₄ = 1, −3, 6, −12, 24).
  
  Todo compila. **Sugerencia menor:** reemplazar el `example` de l. 288–291 por uno que pruebe también `hsum`.

## 2. PRUEBA.md, línea por línea

- **l. 23–29 (Teorema), §2–§5 (primera prueba).** Revisé el Lema 1 (l. 60–75): la cadena 0 ≤ σ ≤ σ+τ ≤ Σ_{k≥2}h_k ≤ 1−h₀−h₁ es correcta. Revisé también el Lema 2 (a)–(d) (l. 87–107). En (c) con u = N, e₂P_{N,N} = e₂ = r(N+1) ✔, y en (d) i = u+2−k ∈ [1,u] ✔. En §5, l. 123, vale r(1) = e₂P_{0,N} porque la segunda fila de S₀ es e₁ ✔. Además M_N A_N = I ⇒ D_N = 1/det A_N = (−1)^N/∏β_j ✔.
- **l. 136 (Obs. 2):** D₂ = (1−h₂)/h₀² ✔ (lo verifiqué numéricamente).
- **l. 137 (Obs. 3), menor:** "Si h₁>0, todas las desigualdades de la conjetura son estrictas" es falso para 1 ≤ D₀, que es igualdad (D₀ = 1). Las demás sí son estrictas, porque 1−σ_j ≥ h₀+h₁ > h₀.
- **l. 138 (Obs. 4):** está marcada como numérica y no demostrada. Bien.
- **l. 141, inconsistencia interna:** dice que "la escritura detallada del caso general queda como pendiente", pero §8 (l. 202–226) ya la tiene. Hay que actualizar esa frase.
- **§7 (l. 148–200), la prueba formalizada.** Revisé (I1) y (I2): la sustitución de h₀x_{j+2} y h₀y_{j+2} es correcta, y el término i = j+1 se cancela en (I1) y da −h₁D_j en (I2). La identidad de Cramer (l. 185) es una identidad polinomial (Lean `idc`, l. 154–156) ✔. De ahí c_{i,j+1} = c_{i,j}α_j + d_{i,j} y d_{i,j+1} = c_{i,j}β_j ✔. En la conclusión, r_j = (1−σ_j)/h₀ ≥ 1 sale de σ_j ≤ 1−h₀−h₁ ✔. Coincide paso a paso con `inv_all`, `D_succ` y `grigutis_jankauskas`.
- **§8 (κ general, l. 202–226).** Lo comparé con la tesis de Coffman (§2.2). Allí D_n = det de la matriz con filas (x_m^{(0)},…,x_m^{(k−1)}), m = n..n+k−1, con x^{(r)}_n = 1{n=r} para n < k y h₀x_n = x_{n−k} − Σ_{i=1}^{n−1}h_{n−i}x_i. Es **exactamente** el W_n de l. 204–208. La conjetura de Coffman es (i) no singularidad, (6) 0 < D_n ≤ D_{n+1} si k es impar, (7) 0 < D_{2n} ≤ D_{2n+2} y (8) 0 > D_{2n+1} ≥ D_{2n+3} si k es par, y coincide con l. 212. En la prueba (l. 214–224), la cota σ_j+Στ ≤ Σ_{k=κ}^{j+κ−1}h_k es correcta. La actualización de coordenadas da suma c⁽⁰⁾Q + Σ_{r≥1}c⁽ʳ⁾ ≤ 1. El paso del determinante (llevar v_j de la última fila a la primera con κ−1 transposiciones) da W_{j+1} = (−1)^{κ−1}((1−σ_j)/h₀)W_j ✔. Coffman pide k ≥ 2; el caso κ = 1 es un extra.
- **§9.1 (Teorema G, l. 230–248).** Es la misma prueba con h_{j+κ−i} → P(j,i). La cota 1−σ_j ≥ Σ_{r=1}^{κ}P(j,j+r) + Στ ≥ P(j,j+κ) > 0 es correcta ✔.
- **§9.2 (l. 250–276).**
  - El núcleo P(u,k) (l. 254) coincide con la ec. (2) de AG (p. 3).
  - Revisé la no negatividad: P(u,1) = s_{u+3}−x_{u+3}y₀−x_{u+2}y₁ = Σ_{i≤u+1}x_iy_{u+3−i} ≥ 0 y P(u,2) = Σ_{i≤u+1}x_iy_{u+2−i} ≥ 0 ✔.
  - Las sucesiones α..γ del Teorema 2 de AG (tabla p. 5 y recurrencias) son e⁽⁰⁾−e⁽³⁾/s₀, etc., con a = S(2)+X̄(2)y₀+X̄(1)y₁ y b = S(1)+X̄(1)y₀ ✔, y concuerdan con (7) de AG.
  - Revisé el cálculo D_n = W_n·det[ρ_n,t_α,t_β,t_γ] = −W_nL(ρ_n)/s₀: L(t_α) = L(t_β) = L(t_γ) = 0, L(t_δ) = 1 y det[t_δ,t_α,t_β,t_γ] = −1/s₀ ✔.
  - La desigualdad L(ρ_{n+1}) ≥ π_nL(ρ_n) (l. 266–268) es correcta: usa π_n ≤ Q_n, 0 ≤ c⁽⁰⁾ ≤ ρ_n y L ≥ 0. ρ_{n+1}(u) = ρ_n(u) − c⁽⁰⁾_{u,n}(1−Q_n) también vale para u = n y u > n.
- **l. 276 (signo de la Conjetura 1 de AG): confirmado.** Miré la imagen de la p. 6 de arXiv:2104.14771v1. Dice textualmente "1 ⩽ D_{2n} ⩽ D_{2n+2} and −1 ⩾ D_{2n+1} ⩾ D_{2n+3}". Con la tabla de la p. 5, D₀ = det[[−1,1,0],[−1,0,1],[−1−1/s₀,−a/s₀,−b/s₀]] = −(1+a+b+s₀)/s₀ < −1, porque a, b ≥ 0 y s₀ > 0. Lo recalculé a mano y en racionales.
- **§9.3 (l. 278–282).** El D̄_n de (9) es 2×2 y c = s₁+X̄(1)y₀ ✔. **Erratas del paper que conviene mencionar:** en la p. 6, la recurrencia de ᾱ_n dice α_{n−3} en lugar de ᾱ_{n−3}, y la de δ̄_n dice 1/s₀ (que es 0) en lugar de 1/s₁. Ninguna de las dos afecta a D̄_n, porque δ̄ no entra. En mi script corregí la primera.
- **l. 284, inconsistencia:** dice "30 pares, n ≤ 10", pero `exp04_log.txt` y la nota (l. 211–212) dicen 40 pares con n ≤ 12. Hay que unificar.

## 3. Chequeo propio (`experimentos/revision.py`, racionales exactos, semilla 20261202)

1. GJ: probé 509 leyes con N ≤ 18: aleatorias, con h₀ chico y masa en los impares, 100 defectivas, y adversariales (h₀ = 1/1000, Z = 0, sin masa impar, saltos grandes, geométrica truncada). **0 fallas** de la Conjetura 1 y 0 fallas de D_{j+1} = −D_j(1−σ_j)/h₀ con 1−σ_j ≥ h₀. Control: con h = (1/2, 0, 2), que viola Σh ≤ 1, la conclusión falla (D₂ = −4), o sea que la hipótesis hace falta y el chequeo no es trivial.
2. κ = 1..5, 40 leyes cada uno: W₀ = 1, signo ((−1)^{κ−1})^n y |W_n| no decreciente. **0 fallas.**
3. Teorema G con κ = 1..4: 30 núcleos aleatorios **que dependen de u**, defectivos. **0 fallas.**
4. Bi-estacional, construido desde las definiciones de AG tal como están impresas:
   - s₀ > 0 y ES < 4, 40 pares: D₀ = −(1+a+b+s₀)/s₀ en 40/40, la Conjetura 1 impresa **falla en 40/40**, y la versión con signo invertido vale en 40/40.
   - s₀ = 0 < s₁ y ES < 4, 40 pares: la Conjetura 2 y D̄₀ = (1+a+c)/c valen en 40/40.

## 4. La nota (`nota/determinantes_ruina.tex`)

- **Autoría (l. 24–26):** Amadeo Rodríguez Ribas; Facultad de Ciencias Económicas, Universidad de Buenos Aires, Buenos Aires, Argentina; ORCID 0009-0006-9363-9605 ✔. No hay mail personal (busqué "@" en todo el proyecto). **Declaración de IA (l. 214–217):** presenta a la IA como herramienta y el autor asume la responsabilidad ✔. Lo mismo vale para PRUEBA.md l. 3 y Lean l. 3.
- **Matemática:** el Teorema 1 (l. 74–86), los Lemas 2–3 y la prueba coinciden con PRUEBA §7 y con Lean. La l. 125 dice que (α_j, β_j) son las coordenadas de (x_j, y_j) en la base {v_{j+1}, v_{j+2}}. Lo verifiqué: c_{j,j+1} = α_j y d_{j,j+1} = −D_j/D_{j+1} = β_j ✔.
- **l. 43–44, menor:** "any skip-free-upward killed chain" no es preciso. En la jerga usual "skip-free upward" quiere decir saltos de +1, mientras que el Teorema G pide saltos hacia arriba ≤ κ y P(u,u+κ) > 0 en todo u. Conviene escribir "killed chain with upward jumps bounded by κ".
- **l. 183–191:** el Corolario para AG está sólo esbozado ("A short computation"). Para enviarla, conviene incluir el argumento de PRUEBA §9.2 (la identidad para ρ_{n+1} y la desigualdad) y mencionar las erratas de la p. 6 de AG.
- **l. 198 y l. 225:** quedan marcadores `\VER{…}` sin resolver (versión publicada de AG y año de la tesis). Es un borrador, pero hay que cerrarlos antes de cualquier envío. No pude ver la versión publicada de AG, así que el cuidado de l. 276/l. 198 sigue en pie.
- **Citas** (las verifiqué en Crossref):
  - GJ2022: Results Math. **77**, no. 5, art. 204 (2022), doi:10.1007/s00025-022-01736-y ✔.
  - GS2020: Symmetry **12**(12), 2111 (2020), doi:10.3390/sym12122111 ✔.
  - AG2022: Comm. Statist. Theory Methods **52**(17), 6161–6178 (2023; online 2022-01-20), doi:10.1080/03610926.2022.2026962. La nota pone sólo "(2022)" y conviene agregar volumen y páginas.
  - Coffman: el título y el director coinciden con el PDF de VU. El PDF no muestra el año, y la tesis cita arXiv 2021, así que el año es 2021 o posterior.
- **l. 37–38 y 69–72:** describen bien lo que se sabía antes, según el paper (Prop. 7, Thm 2, Thm 3).

## 5. Novedad (chequeo rápido, no exhaustivo)

Una búsqueda web no encontró ninguna prueba previa. La tesis de Coffman, en §2.1, dice "some progress has since been made, for example in [3]", donde [3] es el mismo GJ. No revisé el texto completo de Grigutis, AIMS Math. 2023 (doi:10.3934/math.2023260), que trata la expresión exacta de φ. Conviene mirarlo antes de afirmar la novedad en un envío.

## 6. Pendientes sugeridos (ninguno es bloqueante para la corrección matemática)

- [ ] PRUEBA.md l. 137: aclarar que D₀ = 1 es igualdad.
- [ ] PRUEBA.md l. 141: borrar la frase "queda como pendiente".
- [ ] PRUEBA.md l. 284: unificar 30/n≤10 con 40/n≤12.
- [ ] Lean l. 288–291: que el `example` pruebe también `hsum`, o agregar la instancia `inst` de arriba.
- [ ] Nota: completar la cita de AG (vol. 52, pp. 6161–6178), cerrar los dos `\VER`, cambiar "skip-free", desarrollar la prueba del Corolario y mencionar las erratas de la p. 6 de AG.
- [ ] Revisar Grigutis (AIMS Math. 2023) para la novedad.
- [ ] Lo de §8, §9 y B1/B2 no está en Lean. La nota no dice que lo esté (l. 203 sólo afirma el Teorema 1) ✔.
