# Revisión 2 — Proyecto 15, Teorema 11 (Conjetura 4.2 corregida: C1− > C1+ para todo λ > 0 y todo entero k ≥ λ+1)

Fecha: 2026-12-03. Alcance: PRUEBA.md §5–§8 (l. 43–108), `exp05`–`exp12`.

Script: `experimentos/revision_2.py`, con la salida en `experimentos/revision_2_salida.txt`.
- El código es propio y no importa ningún `exp*`.
- Las dos verificaciones por intervalos están reimplementadas con otra fórmula (Φ simplificada) y con otro encierro de r (sumas parciales, no $e^\lambda x!/\lambda^x-s$).

**Veredicto general: el Teorema 11 está bien probado.** No encontré huecos lógicos. Hay tres observaciones menores (O1–O3), y una sugerencia de simplificación (la forma cerrada de Φ) que vuelve la cola w ≥ 8 una línea.

**Sobre `exp12_log.txt` (aviso del coordinador).** La modificación del árbol de trabajo **no es mía**:
- Mis scripts sólo escriben `revision_*_salida.txt`.
- Nunca corrí `exp12`.
- El texto que apareció ("x=53: OK (55165 cajas); min cota inferior …") no tiene el formato de mis scripts: parece la salida de otro proceso intercalada en el archivo (modificado a las 01:07:53).

No lo restauré, porque no es mío. Hay que restaurarlo con `git checkout -- proyectos/15-stein-poisson-colas/experimentos/exp12_log.txt` una vez que se sepa qué proceso lo escribió.

---

## (a) Teorema 5, el borde λ = n, k = n+1 (l. 43–51)

| Afirmación | Línea | Veredicto |
|---|---|---|
| Ramanujan define θ_n por P(Y ≤ n−1) + θ_nπ_n = 1/2, y Szegő (1928) y Watson (1929) prueban 1/3 < θ_n < 1/2 | 46 | **Correcto.** El enunciado clásico es $e^n/2=\sum_{k<n}n^k/k!+\theta_n\,n^n/n!$, y multiplicando por $e^{-n}$ queda la forma de la l. 46. Fuente secundaria cotejada: arXiv math/0411282, §6 ("Szegő and Watson later proved it independently"). Control numérico propio: θ_n ∈ (1/3, 1/2) para n ≤ 3000. |
| a = ½ + τm y b = ½ − τm, con τ = 1 − θ_n | 47 | **Correcto.** a = P(Y ≤ n) = P(Y ≤ n−1) + π_n. |
| G = n[¼ − τ²m² − 2nτm²] | 47 | **Correcto** (sympy). |
| G > 0 ⟺ ¼ > m²τ(τ+2n); Stirling da m² ≤ 1/(2πn); y "16/9 ≤ n(2π − 16/3)" | 48 | **Correcto** (sympy). Se usa τ < 2/3, es decir θ > 1/3. La desigualdad final vale para n ≥ 2 y no para n = 1, que por eso va aparte. |
| n = 1: ab − m(a−b) = (3e−8)/e² | 49 | **Correcto**, en forma exacta: a = 2/e, b = 1 − 2/e, m = 1/e. |
| El margen va de 0,021 a 0,0378 | 51 | **Confirmado:** el mínimo es 0,02096, en n = 1. |

**O1 (cita).** El Teorema 5 sólo usa la cota inferior θ > 1/3; la cota θ < 1/2 no se usa. Conviene dar la referencia completa de las dos fuentes:
- G. Szegő, J. London Math. Soc. 3 (1928) 225–232;
- G. N. Watson, "Theorems stated by Ramanujan (V)", 1929.

No verifiqué en el original la revista ni la paginación del artículo de Watson.

## (b) Lema 6 y Prop. 7 (l. 53–65)

| Afirmación | Línea | Veredicto |
|---|---|---|
| a′ = −m, b′ = m, m′ = mδ, r′ = 1 − rδ, s′ = −1 − sδ, (s/r)′ = −1/(mr²) | 55 | **Correcto.** Verificado contra derivadas numéricas en 50 dígitos; además r + s = 1/m. |
| H = G/(mb) = cs + λ² − λxs/r; la fórmula de H′ y la de Q = H′/(λs) | 56–58 | **Correcto.** El error relativo contra la derivada numérica es 1,6·10⁻⁴⁸ en 60 puntos al azar. |
| R_x = [λ₀, x], con λ₀ = [−(x+2) + √(5x²+8x+4)]/2 | 62, 92 | **Correcto.** λ₀ es la raíz y 0 < λ₀ < x. El complemento de R_x es exactamente la región de la Prop. 2. |
| "H decreciente en [λ₀, x] ⇒ H ≥ H(x) > 0" | 63–64 | **Correcto.** Como mb > 0, G tiene el signo de H. H(x) es G/(mb) evaluado en λ = x, que es el caso n = x del Teorema 5, con x ≥ 1 porque k ≥ λ+1 > 1. La observación de la l. 64 (λ = x real coincide con x entero) es exactamente lo que hace falta: la monotonía se usa con λ real, y el ancla está en el punto entero. |

## (c) Lemas 8 y 9 (l. 66–77)

| Afirmación | Línea | Veredicto |
|---|---|---|
| La recursión r_x = λ(1 + r_{x+1})/(x+1); L(d+L) = λ; L′ = −L/√(d²+4λ); L convexa | 67–68 | **Correcto.** $L''=2\lambda/(d^2+4\lambda)^{3/2}>0$ (sympy). |
| Subsolución: (x+1)L(d) ≤ λ(1 + L(d+1)) ⟺ λ(L(d) − L(d+1)) ≤ L²; por convexidad y L√(d²+4λ) = λ + L² | 69–72 | **Correcto.** Las dos identidades están verificadas con sympy. |
| Iteración: r_x − L_x ≥ Π λ/(x+i) · (r_{x+n} − L_{x+n}) → 0 | 73–74 | **Correcto.** Se usa r ≥ 0, L ≤ √λ, y que el producto tiende a 0 como un factorial. Vale para todo λ > 0, incluso λ > x. Numérico: el mínimo de r/L es 1,0 en la grilla (se alcanza en la cola). |
| Lema 9: s ≥ 1 + x/λ, y s ≥ λ√(π/(2x)) por la representación integral, usando log(1+u) ≥ u − u²/2 | 76–77 | **Correcto.** La representación integral es $s=\int_\lambda^\infty e^{\lambda-t}(t/\lambda)^x\,dt$, que sale de la fórmula de la Gamma incompleta. El término lineal (x/λ − 1)w ≥ 0 se descarta porque x ≥ λ. Numérico: el mínimo de s/(λ√(π/2x)) es 1,022. |

## (d) Cor. 10 y la reducción a Φ para x ≥ 96 (l. 79–81, 96–102)

| Afirmación | Línea | Veredicto |
|---|---|---|
| r ≤ λ/(x+1−λ) ≤ λ, así que los términos de Q que dependen de r decrecen en r, y Q ≤ S₂ | 79–81 | **Correcto.** $(x/r^2)(1-r/\lambda)$ es decreciente para $r<2\lambda$, y $L\le r\le\lambda$. En el término con $1/s$, el `max(0,·)` hace válida la cota con $s_{lo}$. Numérico: Q ≤ S₂ ≤ Φ y Q < 0 en 600 puntos con x ∈ [96, 2·10⁴]; el máximo de Q es −0,689. |
| Φ es S₂ con la cota gaussiana de s, escrita en w y ε | exp11 | **Correcto.** Sugerencia: **Φ tiene una forma cerrada mucho más simple.** Usando $\ell(v+\ell)=1$ (sympy), $$\Phi=-2-w^2+\rho\,(1+w\ell(v))+\sqrt{2\rho/\pi}\,\max\bigl(0,\;2\varepsilon-w+\rho\,\ell(v)\bigr),\qquad \rho=1+w\varepsilon,\ v=w+\varepsilon .$$ |
| x ≥ 96 ⇒ ε ≤ 0,12994 | 97 | **Correcto.** λ₀(96) = 59,2266, y λ₀ crece en x. |
| Φ < 0 en [0,8] × [0,0,13] por intervalos | 100 | **Confirmado con código propio:** forma simplificada, grilla inicial de 64×8 y bisección, 1140 cajas, peor cota superior −1,8·10⁻⁴. El máximo real en una grilla fina es −0,0443, en w ≈ 0,02 y ε = 0,13. El umbral está ajustado (Φ(0; 0,15) = −0,020), pero dentro del rango vale con margen. Cubre todo ε ∈ [0; 0,13] y w ∈ [0, 8]. |
| Cola w ≥ 8 | 101 | **Correcto, y más simple con la forma cerrada.** El argumento del max es $2\varepsilon-w+\rho\ell\le0{,}26+1{,}63-8<0$, porque $\ell\le1$. Entonces $\Phi=-2-w^2+\rho(1+w\ell)<-2-w^2+2\rho<0$, porque $w\ell<v\ell<1$. Las constantes del texto (0,13 + 0,255ρ − w y −2 − w² + ρ(0,51w + 0,065)) también son cotas válidas, pero no hacen falta. |
| ρ ≤ x/λ₀(x) ≤ 1,63 | 101 | **Correcto** (O2). λ₀(x)/x crece en x (lo probé y lo controlé hasta x = 3000), así que ρ ≤ 96/λ₀(96) = 1,62089. |

## (e) `exp12`, x ≤ 95 (l. 94–95)

- **Encierro por monotonía: correcto.**
  - $Fm=r(\lambda^2+cs)-\lambda xs$ es exactamente $G/m^2$, y Fm > 0 ⟺ G > 0 sin usar c > 0.
  - En $[u,v]$ vale $Fm\ge r(u)(u^2+c(v)s(v))-v\,x\,s(u)$, porque s decrece (suma finita de términos decrecientes), r crece (serie de potencias positiva), c decrece, y $c(v),s(v)>0$.
  - El código de `exp12` usa los extremos correctos de los intervalos: `ru.a`, `sv.a` y `su.b`.
- **Cobertura:** confirmada con código propio. Para cada x = 1..95, las cajas aceptadas cubren sin huecos desde un punto racional < λ₀(x) hasta x: 5816 cajas en 36 s.
  - Mi código encierra r con sumas parciales (cota inferior rigurosa) en lugar de $e^\lambda x!/\lambda^x-s$.
  - Así se juntan las regiones en λ₀: la Prop. 2 cubre λ ≤ λ₀ y las cajas empiezan antes de λ₀.
  - Incluye los x chicos (x = 1: [0,5616, 1]).
- No re-corrí `exp12` en sí, para no tocar su log.

## (f) Cobertura de todo (λ, k) con k ≥ λ+1

- **Por construcción.** Con k entero ≥ λ+1 > 1 vale x = k−1 ≥ 1 y λ ≤ x. Cada x cae en una de dos ramas:
  - **λ ≤ λ₀(x):** Prop. 2.
  - **λ ∈ [λ₀(x), x]:** si x ≤ 95, por `exp12`; si x ≥ 96, por monotonía más el Teorema 5.

  No hay otra región, y λ no entero está incluido.
- **Barrido independiente (F):** G > 0 en 3241 pares, entre ellos:
  - λ = x exacto y λ = x − 10⁻¹²;
  - λ = λ₀(x) y λ = x − ½;
  - λ al azar en (0, x] para x < 400;
  - x hasta 3·10⁴ con λ/x ∈ [0,62, 1];
  - el borde k = ⌈λ⌉ + 1 con λ = 0,001; 0,3; 0,999; 1,5; 2,0000001; 7,5 y 99,99.

  El margen relativo mínimo de (⋆) es 3,3·10⁻⁴, en λ muy chico. Control: λ = 3/2, k = 2 (k < λ+1) da G < 0.
- **O3.** En la l. 105, el Cor. 10 figura como "prueba en papel", pero su uso para x ≥ 96 depende de `exp11`. La lista de la l. 104–107 lo dice, pero convendría que el rótulo del Teorema 11 nombre los dos chequeos con intervalos. Ya lo hace: "asistido por computadora". Es menor.

## Resumen de veredictos
- (a) **Correcto.** La cita es correcta; agregar las referencias completas.
- (b) **Correcto.**
- (c) **Correcto.**
- (d) **Correcto.** Φ < 0 está re-verificado con intervalos propios, y la cola admite una prueba de una línea con la forma cerrada de Φ.
- (e) **Correcto.** Cobertura re-verificada con intervalos propios.
- (f) **Correcto.** Las tres regiones cubren todo k ≥ λ+1, y el barrido independiente no tiene fallas.
