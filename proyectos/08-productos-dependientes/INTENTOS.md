# Intentos — 08 productos dependientes

## Intento 1 (2026-12-02): el caso de signos ±1
- LP sobre los 2^d patrones de signo. Conjeturé la fórmula δ = max(0, max_{|S| impar}(1 − g(S))) y la probé: la cota inferior sale de 1 − |TΔS| ≤ 1{impar}, y la construcción con un átomo en S más el politopo par (Jeroslow).
- Verificación: 3000 casos LP contra fórmula, 0 diferencias (`exp01`).

## Intento 2 (2026-12-02): densidades lineales con falla de paridad
- LP multimarginal discretizado (`exp02`). Reproduce los BRA del paper.
- Signos nivel a nivel con módulos comonótonos: muy por debajo del óptimo. El óptimo rompe la comonotonía.
- Estructura de "tres patas" (dos coordenadas comonótonas y una antimonótona) → conjetura para el caso continuo.

## Intento 3 (2026-12-02): conjetura de tres patas con θ = −1, y su refutación
- Patas (Q(U), Q(U), Q(1 − U/2)), U ~ U[0, 2/3]. Valor exacto 3√2/2·arcsin√(2/3) − 16√3/15 ≈ 0,1790117 (`exp03`).
- El potencial dual queda determinado por las patas y viola la desigualdad (≈ −8,6·10⁻⁴ cerca de la unión). No es óptimo.
- Dos fases (patas hasta u = s más LP en el bloque negativo, con valor exacto de un plan válido): M₃ ≥ 0,179024 (`exp04`). Refutación [N].
- Conjetura refinada [C]: en el bloque negativo, la estructura de Wang–Wang (producto constante más una cola). Certificación pendiente.

## Intento 4 (2026-12-02): valor exacto con θ = −1 (Teorema 2)
- Las patas son la "cola" de Wang–Wang en escala log|x|. El bloque central, con cuantiles [s, 1 − s/2], es log-mezclable con producto −κ, κ = α²|β|. s* sale de la condición de media en el borde: s* ≈ 0,552437, M₃ ≈ 0,1790246689.
- φ' se arma a trozos (pata, −κ/x, pata) y es continua en α y β. Los mínimos de g = Σφ − xyz son críticos, y con ψ = xφ' el sistema se reduce a ψ(x) = ψ(y) = ψ(z) = xyz. Se clasifican todos los puntos críticos: patas, superficie del bloque y (1,1,1). Entonces g ≥ 0.
- Verificación por intervalos en `exp05`. Primal = dual con 40 dígitos.
- θ general (`exp06`): la misma forma coincide con el LP para θ = −0,9 y −0,7. Para θ ≥ −0,5 no hay raíz: cambia el régimen.

## Intento 5 (2026-12-02): correcciones de la revisión, θ general y marginales distintas
- Revisión (revision.md): Wang–Wang citado como Thm 2.4 y Cor. 2.9 (más la Obs. 2.3); dos coordenadas nulas descartadas explícitamente; `exp05` con encierros de α y β por intervalos; márgenes dependientes de la subdivisión; novedad suavizada.
- **Tres regímenes con θ idénticas (Teorema 3).**
  - (C) θ ≥ −1/3: M₃ = 1/4, por Hölder más paridad nivel a nivel.
  - (B) −2/3 ≤ θ ≤ −1/3: patas más un bloque simétrico [−β, β] con β = 2/(3|θ|) − 1, todo [D] sin cuentas. g(1,1,1) > 0 sale por la diagonal.
  - (A) θ ≤ −2/3: la forma del Teorema 2, certificada por intervalos en cajas de θ hasta θ₁ = −0,66686 (`exp07`).
- **Corolario 4 [D].** Los módulos son U[0,1] para todo θ, así que M₃ ≤ 1/4. Vale M₃ = 1/4 si y sólo si Σθ ≥ −1 y θj + θk − θi ≤ 1. Los dos ejemplos del paper quedan fuera.
- El LP no distingue los casos que violan la condición por poco (déficit de orden 10⁻⁵).
- Errores propios: (i) una versión de `exp07` quedó corriendo en segundo plano y pisó la salida, así que corté esos procesos; (ii) la cota de g(1,1,1) por suma inferior fallaba cerca de θ = −1/3 (donde g(1,1,1) → 0), y la reemplacé por el argumento analítico de la diagonal.

## Intento 6 (2026-12-02): revisión 2, franja y ejemplos del paper
- Revisión 2: KKT de borde (sólo quedan esquinas pares), igualdad en la condición de media, alcance por compacidad, continuidad en w, BCRV citado (Thm 3.1, Cor 3.1, Prop 3.2). Crédito a Blier-Wong y Chen (Teorema 1, Ej. 1, ec. (24)) por el Corolario 4 y (C). θ_c corregido a −0,66687.
- **Lema de la franja.** Los signos del régimen A se siguen de α/β > 4(1+|β|). Con E ≤ E₀(5) + 0,966|x₀| < 0 en [−0,67, −2/3) hay raíz con α/β > 5 (`exp11`). La franja (θ_c, −2/3) queda cerrada; el límite de α/β es la raíz 8,5774 de E₀.
- **Ejemplos del paper (Teorema 5, [N]).**
  - (−0,99; −0,98; −0,97): patas generales con r_i = −ρ l_i más un bloque log-mezclable, M₃ ≈ 0,18454 (`exp09`).
  - (0,99; −0,99; 0): tres patrones de paridad con módulos desiguales, M₃ ≈ 0,239855 (`exp10`). Queda una cola final sin describir (aporte < 10⁻⁸).
  - Primal y dual coinciden con el LP en los dos casos.
- Error propio: `exp09` en su primera versión rehacía la continuación en cada llamada y no terminaba (timeout). La reescribí con el camino calculado una sola vez.

## Intento 7 (2026-12-02): hacia [D] en el Teorema 5
- Wang–Wang 2016 cotejado en el preprint (julio de 2015): Thm 3.2 (densidades decrecientes, soportes acotados, mezclables si y sólo si vale (2.2)); el comentario siguiente extiende a densidades crecientes; la necesidad es el Thm 2.1(a). El lado izquierdo de (2.2) vale automáticamente con densidades crecientes.
- **5.1 (θ = −0,99; −0,98; −0,97) certificado (`exp12`).** Krawczyk con forma centrada en ρ, 577 cajas; monotonías por la función implícita; corchete de ρ_T; g(1,1,1) ≥ 1,041. Pasa a [D, N].
  - Dos tropiezos: (i) sin la forma centrada, la dependencia en F_j(−ρ l_j) cerca de ρ = 1 inflaba G(m, R) y Krawczyk no cerraba; (ii) para el corchete de ρ_T hizo falta Krawczyk en ρ puntual.
- **5.2 (θ = 0,99; −0,99; 0), cola final (`exp13`).** Por simetría el camino es una sola ecuación y termina exactamente en p1 = n2 = p3 = 0. Queda una cola de masa 0,0025 con signos (−,+,−). Conjetura: módulos comonótonos (el LP fino del resto es consistente).
- **Trabado:** φ₁' tiene un pliegue cóncavo en n₁* y ψ₁ deja de ser inyectiva cerca de 0, así que la clasificación por niveles no se aplica en la cola. Falta un argumento local.

## Intento 8 (2026-12-02): 5.2 cerrado; la "cola" era un error de estructura
- Al preparar el Krawczyk del camino de 5.2 (pedido (a)), apareció que |n₁| − p₁ cambia de signo en B ≈ 0,2475, antes del final "en P = 0" de exp13. Pasado ese punto, el cuarto patrón (−,+,−) tendría producto mayor que P, así que el dual del camino largo no era factible. La cola y su pliegue cóncavo eran un artefacto de seguir el camino de más.
- **Estructura correcta:** patas hasta el cruce exacto B_c = 49/198, A_c = 49/99, donde los seis módulos valen β = 1/99 = (1 − θ₁)/θ₁. Después, bloque [−β, β]³ con módulos comonótonos y paridad par (Corolario 4 reescalado, θ' = (0,01; −0,01; 0)), que aporta β⁴/4. Es el régimen (B) del Teorema 3 con θ distintas.
- Dual: φ' = P/x en las patas y x|x| en el bloque, continuo, con AM-GM en el bloque. La clasificación de críticos queda cualitativa.
- `exp14_krawczyk_ej1.py`: Newton por intervalos para A(B) (128 cajas), h_A < 0 y h_B > 0, |n₁| < p₁ en el interior (con bisección del signo de r' en los extremos), g(−1,1,−1) > 0, cruce en `Fraction`. **5.2 pasa a [D, N].** M₃ = 0,23985476, el mismo número que antes: la diferencia con la estructura vieja es ≈ 2·10⁻¹⁰.
- No hizo falta el argumento de intercambio ni el dual C¹ del pedido (b): con la estructura bien puesta no hay cola.
- Mapa de fases (pedido (c)): sólo un comienzo [C]. En la familia (t, −t, 0) el cruce da β = (1 − t)/t, y β < 1 si y sólo si t > 1/2, que es justo el borde del Corolario 4. Conjetura de tres fases en TEOREMA.md.
- Tropiezos: la caja [0, 10⁻³] era demasiado ancha para el signo de r' (Q₁' ≈ 200 cerca de −1), así que pasé a bisección. La cota de g(−1,1,−1) por intervalos es floja (0,194 contra 0,430 por cuadratura), pero alcanza.

## Intento 9 (2026-12-02): correcciones de la revisión 3 (franja y 5.1)
- Franja: λ(s) estrictamente decreciente, así que s₅ es único; E ≥ E₀(λ) da E → +∞ directo.
- 5.1: caso ρ = 0 bien rotulado (el punto de pata sale de p = 0 con exactamente un cero; (l_i,0,0) no es crítico).
- `exp12`: chequeo de pegado (Krawczyk en la envolvente de cajas vecinas, 576/576) y la caja que cruza ρ = 0 incluida en (d): g(1,1,1) ≥ 1,0413.
- Valor: M₃ = 0,1845335 (primal = dual en 14 dígitos según la revisión); el dual 0,184542 de `exp09` era error de interpolación.

## Intento 10 (2026-12-02/03): la familia (t, −t, 0) y el mapa de fases
- **Teorema 6 [D], sin intervalos.** En las coordenadas a = |n₁|, b = p₁, la ecuación del camino factoriza como (a+b)/2 · H con H una elipse. Todo sale de signos de H_a, H_b y de D = f₁(b)(−H_a) − f₁(−a)H_b:
  - φ creciente, b > a adentro si y sólo si φ'(1) = (4−3t)/(t+2) < 1 ⇔ t > 1/2;
  - A creciente;
  - la esquina (−1,1,−1) por comparación punto a punto de las dos partes de ∫φ₁'.
- Forma cerrada de M₃(t) (racional más arctan √7(2t−1)/5), por la parametrización racional de la elipse desde (1,1). Verificada a 30 dígitos.
- Corrección menor: M₃(0,99) = 0,2398547335; mi trapecio anterior daba 0,23985476.
- **Mapa de fases.**
  - Cambiar el signo de dos coordenadas deja una sola desigualdad del Corolario 4 violada, así que todo depende de σ = Σθ < −1.
  - [D] Si σ < −2, todo acoplamiento tiene P(X₁X₂X₃ < 0) ≥ (−σ−2)/4 (Bonferroni). Si σ ≥ −2, hay acoplamientos con producto ≥ 0 c.s. (Teorema 1 en los signos).
  - [D] El β de la fase 2 depende sólo de σ: β = 2/|σ| − 1, porque la ecuación final es simétrica en i.
  - [N] Fase 2 con θ asimétricas (`exp17`, 6 casos): el camino vuelve a ρ = 1 en (−β,−β,−β); valor contra LP a ≤ 4·10⁻⁵; min g ≥ −2·10⁻⁶.
  - El LP de `exp16` es demasiado grueso para ver la masa negativa de la fase 3.
- Tropiezo: en `exp17` la constante del dual tenía el signo cambiado (g = −2 en las esquinas); corregido.

## Intento 11 (2026-12-03): fase 2 general y tramo positivo de la fase 3
- **Cantidad conservada:** la masa fuera de [l_i, r_i] es la misma en las tres coordenadas, K = 1 − S = (1+ρ)a_i/2 − θ_i(1−ρ²)a_i²/4. Con eso, α_i a_i = κ − D_i y γ_i r_i = ρ(κ + D_i) quedan afines en D_i.
- Parametrizando por S, las tasas de masa tienen fórmula cerrada m_i = (μ + y_i)/(x_i + y_i). Consecuencias:
  - m_i < 1 siempre;
  - m_j > 0 equivale a Σ f(u_i; u_j) > 1, con f − 1 = −ρ(u−v)(1+u)/(…), así que sólo puede fallar si u_j (equivalentemente θ_j) es el mínimo estricto;
  - μ > 0 al salir si y sólo si σ < −1.
- **Teorema 7 [D]** (fase 2, todas θ ≤ 0 o dos iguales): el camino llega al cruce porque ρ → 0 y a → 0 son imposibles con σ > −2, y ρ = 1 fuerza K = β. La esquina (1,1,1) sale de I = −∫Π dρ > 0, por partes.
  - El caso con una θ positiva y las otras dos distintas queda [D módulo C]: 80/80 numéricos con m_j > 0.
- **Proposición 8:** en la fase 3, el tramo P > 0 llega a ρ = 0 [D]. El tramo ρ < 0 y el bloque quedan [N]: 60 casos, raíz única ρ_T ∈ [−0,139, −0,077], densidades crecientes.
- Tropiezo: el primer barrido de la fase 3 muestreaba uniforme en S y perdía la raíz de E en dos casos con σ ≈ −2,01, donde el bloque tiene masa ~10⁻³. Lo arreglé con muestreo geométrico al final del camino.

## Intento 12 (2026-12-03): revisión 4, Lema C y fase 3 completa
- Revisión 4 (O1–O5 y el argumento global (i)–(iii)) aplicada en §7–8. Corrección propia en la Proposición 8: el rango de ρ_T salía del punto de muestra antes del cambio de signo; refinado, es [−0,1442, −0,1169].
- **Lema C [D, intervalos].** La condición C se reduce a una desigualdad en dos variables Φ(w, t) < 1. Ingredientes:
  - el cambio τ = θa, con 1 − f = ρ(τ−τ_v)(1+ρτ)/((1−τ_v)(1−wτ)(2−wτ));
  - la restricción θ_i + θ_k < 0 escrita en las τ, que no depende de κ;
  - una cota lineal de w por la masa: w(1+w)/2 ≤ S ≤ 1 − β ≤ 2(1−θ_i)/(2−θ_i).

  Sin la cota de w la desigualdad puntual falla (sup ≈ 1,0066). Con una cota del orden de √(1−t) tampoco alcanza. `exp19` la certifica. **El Teorema 7 vale en toda la fase 2.**
- **Teorema 9 [D, intervalos]: fase 3 completa.**
  - En la fase 3 todas las θ son negativas, y a ≤ 1/2 desde ρ = 0, así que u ∈ [−1/4, 0].
  - `exp20` certifica, en ρ ∈ [−1/5, 0]: m ∈ (0,1), ρ sigue bajando y |P| crece.
  - E ≥ E₀ > 0 si |ρ| ≤ 0,1165, y E(−1/5) < 0, así que ρ_T ∈ (−1/5, −0,1165).
  - La esquina (1,1,1) sale de I = ∫Π dρ + κ_b log(1/|ρ_T|) > 0, que reproduce el 0,5420947 de la revisión 3.

## Intento 13 (2026-12-03): borrador de la nota
- `nota/main.tex` y `nota/main.pdf` (9 páginas, en inglés, compilado con pdflatex de MiKTeX). Lleva la marca BORRADOR, pendiente de la lectura de Amadeo.
- Contenido:
  - el problema de Blier-Wong y Chen;
  - el teorema principal: diagrama de fases en σ, con plan y dual en cada fase;
  - la forma cerrada de (t, −t, 0);
  - θ idénticas;
  - los dos ejemplos del paper;
  - la lista de certificados por intervalos (exp05, exp07, exp11, exp12, exp14, exp19, exp20);
  - los puntos abiertos: σ = −2, bordes |θ_i| = 1, unicidad de ρ_T, Lean.
- Créditos:
  - el Corolario 4 y la fase 1 son de Blier-Wong y Chen (Thm 1, Ej. 1, ec. (24));
  - θ = 0 y la Prop. 3.2 son de BCRV;
  - Wang–Wang 2011 (Cor. 2.9); Wang–Wang 2016 (Thm 3.2 con su comentario, y Thm 2.1(a));
  - Jeroslow.
- Hay una sección de métodos y una "AI use declaration". Las referencias sin cotejar en la fuente van marcadas [VERIFY]: los datos de revista de BCRV, los nombres de pila de Blier-Wong y Chen, y las páginas y el título exacto de Wang–Wang 2011.
- El Lema C y el Teorema 9 están marcados "under review" (ronda 5).

## Intento 14 (2026-12-03): revisión 5 aplicada, referencias de la nota y apunte
- Revisión 5 (2655b15) aplicada en TEOREMA.md:
  - R1: tabla de fases alineada con §10.
  - R2: el Teorema 7 vale en toda la fase 2 por el Lema C.
  - R3: la Proposición 8 remite al Teorema 9.
  - R4: una sola versión con la resta de arcotangentes, también en el docstring de exp15b (que además tenía al revés la orientación G(m0) − G(1)).
  - R5:
    - θ_i + θ_k ≤ (σ+1)/2 < 0;
    - la monotonía de def en τ, demostrada: la derivada logarítmica es suma de cuatro términos ≥ 0, el primero > 0.
  - R6: el supremo de Φ es ≈ 1,0197, con w ≈ 0,542.
  - R7: la cota de d log K/dρ sale de las cotas inferiores certificadas de Σp − 2.
- Wang–Wang 2016, Teorema 3.2, recotejado en el preprint del 23/07/2015: admite distribuciones distintas con soportes acotados propios, así que vale para θ distintas.
- Nota:
  - se quitó el "under review";
  - refs.bib exportado de doi.org (Crossref) y de arxiv.org/bibtex, sin [VERIFY]; latexmk con bibtex, sin cajas desbordadas.
  - Corrección: en "Joint mixability" el orden de autores es Bin Wang, Ruodu Wang (la nota lo tenía al revés).
- `apunte/apunte_productos_dependientes.tex` y `.pdf` (13 páginas, en español):
  - herramientas: clases de Fréchet, politopo de paridad, dualidad, mezclabilidad;
  - por qué gobierna σ, las patas, el teorema, la forma cerrada, θ idénticas y los ejemplos;
  - 4 figuras TikZ y 8 ejercicios con solución;
  - libros con capítulos cotejados en Crossref.
