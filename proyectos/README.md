# Proyectos y demostraciones

Una carpeta por proyecto, numerada en orden de inicio. Para arrancar uno nuevo, copiar `_plantilla/` y registrarlo acá.

| # | Carpeta | Qué es | Estado |
|---|---|---|---|
| 01 | `01-sundt-jewell` | Las únicas distribuciones de la clase (a, b, 0) son la Poisson, la binomial y la binomial negativa | Completo (sin `sorry`); nota enviada al EAJ (EUAJ-D-26-00211) |
| 02 | `02-orden-convexo-minimo` | ¿Existe un mínimo en orden convexo para sumas de conteos de Panjer con dependencia libre? (problema abierto, Wang 2015 OP11) | Fases 1–4 (02/12): contraejemplos unimodales (el más chico en {0..5}) y existencia binomial, en Lean; nota de 5 p. en borrador; conjeturas C1–C3; falta el punto de control de Amadeo |
| 03 | `03-determinantes-ruina-discreta` | Conjetura de Grigutis–Jankauskas sobre los determinantes D_n (modelo de riesgo discreto, prima 2); radar R14 | Completo (sin `sorry`) el 02/12: D_N = (−1)^N/Πβ_j, prueba en papel y en Lean |
| 04 | `04-credibilidad-panjer` | Orden de credibilidad del modelo colectivo con frecuencia (a,b,0) / (a,b,1) y efecto aleatorio común (radar R9; Park–Kim–Bae–Ahn 2026, §7) | Demostrado en papel (02/12): caracterización exacta; BN falla siempre; contraejemplo y piezas algebraicas en Lean; en revisión |
| 05 | `05-pesos-san-petersburgo` | Pesos θ para los que X ≤_st Σθ_i X_i con loterías de San Petersburgo i.i.d. (radar R2; Vincent, arXiv:2507.16265, Obs. 6.2) | Demostrado en papel (02/12): Θ_n = pesos diádicos; X̄_k ≤_st X̄_ℓ ⇔ ℓ/k potencia de 2; casos en Lean; falta revisión |
| 06 | `06-apuestas-reactivas` | Apuesta reactiva: ¿para qué p vale N(z) ≤ 1? (radar R10; Guha Roy–Peres–Qin–Zuo, arXiv:2512.10754, Prop. 5.5) | En exploración (02/12): t* ≥ 1/24 (probado); p* < 0,4993 (punto flotante con factores de seguridad); conjetura sup N = lím N(2^k) ⇒ p* ≈ 0,4992 |
| 07 | `07-separacion-n-convexo` | Separación del orden n-convexo débil, n ≥ 4 (radar R13; Su–Guan–Zou–Hu, arXiv:2610.37025, Conj. 5.1) | Conj. 5.1 falsa para todo n par ≥ 4 (familia explícita, Teorema 6, sin revisar); n = 4, 6, 8 y 10 en Lean, sin `sorry`, con dos rondas de revisión; también la 5.2 en 4 casos y la corrección por soporte; con n = 5 y 7 no se encontraron contraejemplos, y con n impar no hay certificado de Farkas (02/12) |
| 08 | `08-productos-dependientes` | Cotas exactas de E[X₁⋯X_d] cuando falla la paridad y con marginales discretas (radar R16; Blier-Wong–Chen, arXiv:2604.22667) | En curso (02/12): caso de signos ±1 resuelto (Teorema 1); caso continuo con falla de paridad en exploración numérica |
| 09 | `09-afpo-orden-convexo` | Estática comparativa en orden convexo de las reglas AFPO (radar R21; Niakh, EAJ 2025, Conj. 5.3) | Conj. 5.3 refutada (02/12): contraejemplo exacto en Lean, falla para los dos participantes; obstrucción general y caracterización n = 2 (CRRA con igual σ) en papel; revisada, correcciones aplicadas |
| 10 | `10-ruina-condicionada-simetria` | Simetría en p y q de la ley de la duración condicionada en la ruina del jugador con q(i)/p(i) constante (radar R24; Lorek–Markowski, MCAP 2025, Conj. 2.9) | Conj. 2.9 demostrada (02/12), en papel y en Lean sin `sorry`, revisada; el método es de Beyer–Waterman (1977); lo nuevo es el cierre, el Lean y la recíproca (N = 3, contraejemplo con N = 4) |
| 11 | `11-bienestar-reaseguradores` | Monotonía del bienestar de los reaseguradores en el grado de competencia (radar R25; Liang–Xia–Zou, IME 119, 2024) | Afirmación demostrada (02/12), en papel y en Lean sin `sorry`; error en la fórmula (4.1) del paper; forma cerrada de f_i*; falta revisión |
| 12 | `12-supermodular-comonotono-d2` | Cota comonótona en orden supermodular en d = 2 sin media finita (radar R22; Côté–Wang, IME 128, 2026) | Pregunta abierta respondida: sí, vale (02/12); núcleo en Lean sin `sorry`; falta revisión |
| 13 | `13-dados-cargados-l1` | Distancia L¹ mínima de p∗q a la uniforme (radar R23; Metya–Mukherjee, Conj. 4.7) | Abierta; cota inferior 0,928/(2n−1) demostrada (02/12), en Lean sin `sorry`; sin contraejemplos para n ≤ 10 |
| 14 | `14-bonus-malus-mlr` | MLR de las estacionarias en bonus-malus con reglas no uniformes y varios siniestros (radar R26; Ágoston–Papp, ASTIN 2025) | Respondida en parte (02/12): vale con un siniestro efectivo; falsa con varios (K = 4); Lean sin `sorry`; uniforme +h es conjetura |
| 16 | `16-suma-uniformes-d2` | Suma de dos uniformes dependientes: ¿densidad ≤ 2 y orden convexo alcanzan? (radar R5; Chaudhary–Khandelwal, Problem 5.1) | En curso (03/12), reclamado por un prover |
| 02 | `02-recursion-panjer` (a crear) | Recursión de Panjer para la distribución del agregado | Planeado |
| 03 | `03-stop-loss-ruina` (a crear) | Prima stop-loss y probabilidad de ruina a partir de Panjer | Planeado |

Estados posibles: Planeado · Chequeo de novedad · En formalización · Compila con `sorry` · Completo (sin `sorry`) · Escrito / enviado.
