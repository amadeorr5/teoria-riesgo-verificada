# Revisión — Proyecto 23: Lema Q′ (`LEMA_Q.md`)

Fecha: 2026-12-03. Revisión del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605), en el estado del commit eb5503a. Las líneas citadas son las de `LEMA_Q.md`.

**Alcance.** Reviso sólo `LEMA_Q.md`. De `PRUEBA.md` tomé el contexto (W, V, Lema C), pero no lo reviso: lo revisa otra persona en `revision.md`.

**Script.** `experimentos/revision_lema_q.py`, con salida en `experimentos/revision_lema_q_salida.txt` ("RESULTADO: TODO OK"). Es código propio: no importa `exp07`, `exp08` ni `exp10`. Las clases se enumeran por los conjuntos de bordes de los 2^L patrones. Los conteos (13, 17, 21, 27, 30, 37, 47 para L = 8…14; 102 y 116 para L = 19 y 20) coinciden con la sucesión conocida de cantidades de autocorrelaciones (OEIS A005434).

## Resumen

**El Lema Q′ queda demostrado para L ≥ 19.** Recalculé todas las desigualdades de la cadena y todas valen. Junto con `exp08` (que cubre L ≤ 18), Q′ vale para todo L.

Encontré dos detalles de redacción, y ninguno afecta el resultado:
- **l. 39–40.** El redondeo "ρ < 0,5264" no alcanza para la cota: con ρ = 0,5264, ρ²/(1−ρ) = 0,58509 > 0,585. La cota sí vale con el valor exacto ρ = 10/19, que da 0,584795. Hay que escribir ρ ≤ 10/19.
- **l. 77.** L⁵4^{−L} decrece desde L = 4, no desde L = 3: en L = 3, (1+1/L)⁵ = 4,21 > 4.

La numérica directa confirma la descomposición y deja mucho margen:
- **L = 8…14, todas las clases.** a_v = P(V = v) se calcula por suma directa. El error relativo frente a Kζ₀^{v+1} va de 5,6·10⁻⁵ (L = 8) a 1,5·10⁻⁸ (L = 14), siempre por debajo de la cota (v) evaluada en cada clase (de 198 a 837 veces).
- **L = 19 y 20, todas las clases.** La cadena evaluada con los valores reales da ε ≤ 1,1·10⁻⁷. El texto usa la cota 2,4·10⁻³.

## Veredictos por punto

### (1) Cota |c(w)| > 0,415 en |w| ≤ ρ (l. 39–42) — **correcta y demostrada para todas las clases, no muestreada** (con ρ = 10/19 exacto)

- **La clase de polinomios.** c(w) = Σ_{b∈B} w^{L−b} tiene coeficientes 0/1, término constante 1 (b = L) y exponentes distintos, que son los períodos L − b.
  - Si el período mínimo es ≥ 2, no hay término en w, y |c − 1| ≤ Σ_{k≥2} ρ^k. La cota vale para **todo** polinomio 1 + Σ_{k∈S} w^k con S ⊆ {2, 3, …}, que es una clase más grande que la de las autocorrelaciones. No usa la estructura de los períodos (Guibas–Odlyzko, Fine–Wilf), y por eso es demostración y no muestreo.
  - Con ρ = 10/19: ρ²/(1−ρ) = 100/(19·9) = 0,584795 < 0,585. Con el redondeo 0,5264 del texto, en cambio, da 0,585086 > 0,585 (salvedad 1).
- **Patrones constantes a^L.** Son los únicos con período 1 (comprobado: tener borde L−1 equivale a B = {1, …, L}, L ≤ 16). Para ellos c = (1−w^L)/(1−w), y |c| ≥ (1−ρ^L)/(1+ρ) = 0,6552 > 0,65 con L ≥ 19. Correcto.
  - Para L chico la cota de a^L no vale: en L = 2, |1+w| baja a 0,4737. Esto no importa, porque el lema sólo se usa con L ≥ 19.
- **Numérica.** Sobre todas las clases con período mínimo ≥ 2 y L ≤ 20, el mínimo de |c| en |w| = 10/19 es 0,723, en L = 3 con B = {1, 3}. La cota 0,415 tiene mucho margen.
- **Ceros dentro del disco.** Para Rouché hace falta |c| > 0 en todo |w| ≤ ρ, y no sólo en el borde. La cota |c − 1| < 1 vale en todo el disco, así que está bien.

### (2) Rouché en |x| = R = 1 + 1/L (l. 43–44) — **correcto**

- **Cadena de desigualdades.** |1−x| ≥ |x| − 1 = 1/L, y |Ĉ(x)| = 2^L |c(x/2)| ≥ 0,415·2^L. Entonces |(1−x)Ĉ(x)| ≥ 0,415·2^L/L, que vale 11 451,6 en L = 19 y crece con L. Además 11 451,6 > e > (1+1/L)^L = |x^L|. Correcto.
- **Conteo de ceros.** (1−x)Ĉ tiene un único cero en |x| < R, que es x = 1, porque Ĉ no se anula en |x/2| < ρ. Entonces D tiene un único cero ahí, y es simple porque se cuenta con multiplicidad.
- **Ubicación.** D(1) = 1 y D(1 + 2/μ) ≤ 1,0001 − 2 < 0 (Ĉ es creciente en x ≥ 1). Además 1 + 2/μ < R, porque 2/2^L < 1/L. Correcto.
- **Normalización.** Comprobé que los coeficientes de x^L/D(x), con Ĉ = Σ 2^b x^{L−b}, son exactamente P(W = t). Los comparé con un autómata KMP en 5 patrones (error 10⁻¹⁵), y también E W = Σ 2^b.
  - La variable x de `LEMA_Q.md` es la z de `PRUEBA.md` (serie de potencias en x). No es z = 1/x. Es coherente con Guibas–Odlyzko en p = 1/2: π_b = 2^{−b}.
- **Numérica.** En las 102 clases de L = 19 y las 116 de L = 20, D tiene exactamente una raíz en |x| < R. Es real, está en (1, 1 + 2/μ), coincide con la bisección de alta precisión, y D no se anula en |x| = R.
- **(ii), l. 46–50.** Correcto.
  - ζ₀ − 1 = ζ₀^L/Ĉ(ζ₀), porque D(ζ₀) = 0 da ζ₀^L = (ζ₀−1)Ĉ(ζ₀).
  - −D′ = Ĉ − Lζ^{L−1} + (ζ−1)Ĉ′, y las dos cotas valen.
  - 1,0001μ + 1,001L ≤ 1,0002μ, porque 1,001L ≤ 10⁻⁴·2^L desde L = 19.

### (3) Cambio de contorno y residuo (l. 29–33 y 52–57) — **correcto**

- **Planteo de la convolución.** F(z)²F(1/z) = Σ_{s,t} u(s) f(t) z^{s−t} converge en el anillo 1/ρ_F < |z| < ρ_F, donde ρ_F > 1 es el radio de F. El coeficiente de z^v es Σ_t u(t+v) f(t) = P(V = v). Entonces a_v = (1/2πi)∮_{|z|=1} F(z)²F(1/z) z^{−v−1} dz. Está bien planteado como serie de Laurent.
- **Polos en el anillo r < |z| < 1.**
  - F(1/z) = 1/D*(z), con D*(z) = z^L D(1/z). D*(0) = ±1 (es −1 si 1 ∈ B), así que no hay polo en 0. Los polos son los 1/ζ con D(ζ) = 0.
  - Por (2), el único con 1 < |ζ| < R es ζ₀, y D ≠ 0 en |ζ| = R, así que no hay polos sobre |z| = r.
  - F(z)² es analítica en |z| < ρ_F, y z^{−v−1} sólo tiene polo en 0, que queda fuera del anillo.
- **Orientación.** ∮_{|z|=1} − ∮_{|z|=r} = 2πi·Res. Por lo tanto a_v = Res_{β₀} G + E_v, con el signo correcto.
- **Residuo.** D*′(β₀) = −β₀^{L−2} D′(ζ₀), así que Res = F(β₀)² ζ₀^{v+1} ζ₀^{L−2}/(−D′(ζ₀)). Coincide con K. Además K > 0, porque F(β₀) > 0 y −D′(ζ₀) > 0.
- **Numérica.** Lo confirma la comparación directa del punto (6), sin usar la fórmula de residuos de `PRUEBA.md`.

### (4) Cadena de constantes (l. 61–77) — **correcta**; todas recomputadas

| Constante | Recomputada | Veredicto |
|---|---|---|
| ζ₀^L ≤ exp(L·2^{1−L}) | 1,0000725 < 1,0001 en L = 19 | correcta |
| Jensen: F(β₀) = E ζ₀^{−W} ≥ ζ₀^{−μ} ≥ e^{−1,0001} | x ↦ ζ₀^{−x} es convexa | correcta |
| K ≥ 0,3678²/(1,0002 μ) > 0,1352/μ > 0,0676·2^{−L} | e^{−2,0002}/1,0002 = 0,13528; μ < 2^{L+1} | correcta. Con valores reales: min K·2^L = 0,1250 en L = 19 y 20 |
| F(r) ≤ P(W ≤ T) + r^T ≤ ((L+1)L ln2 + 2)2^{−L} ≤ L²2^{−L} | P(W = t) ≤ 2^{−L} (cota de unión); ln(1+1/L) ≥ 1/(L+1); 265,4 ≤ 361 | correcta. Con valores reales: F(r) ≤ 0,021·L²2^{−L} |
| \|F\| ≤ e/(0,415·2^L/L − e) ≤ 6,56·L·2^{−L} en \|x\| = R | 6,5516 en L = 19, decrece en L | correcta. Con valores reales: ≤ 2,65 |
| \|E_v\| ≤ r^{−v} max\|F(z)\|²\|F(1/z)\| ≤ e·6,56·L⁵·8^{−L} | longitud del contorno 2πr | correcta |
| ε ≤ (e·6,56/0,0676)·L⁵4^{−L} < 264·L⁵4^{−L} | 263,79 | correcta |
| 264·19⁵·4^{−19} < 2,4·10⁻³ | 2,378·10⁻³ | correcta |
| L⁵4^{−L} decreciente "para L ≥ 3" | en L = 3 la razón es 1,053 > 1 | **debe decir L ≥ 4** (no afecta, se usa L ≥ 19) |

Nota sobre la l. 73: |E_v| ≤ e·L⁴4^{−L}·6,56·L·2^{−L} es e·6,56·L⁵·8^{−L}. Dividido por K ≥ 0,0676·2^{−L} da L⁵4^{−L}. Es consistente, aunque el texto no muestra el paso a 8^{−L}.

### (5) Cociente final < 1,01 (l. 79–81) — **correcto**

- E_v es real, y |E_v| ≤ εK ≤ εKζ₀^{v+1}, porque ζ₀^{v+1} ≥ 1.
- La razón entre el mayor y el menor ζ₀^{v+1} en [0, L] es ζ₀^L < 1,0001. Entonces 1,0001·(1+ε)/(1−ε) = 1,00491 < 1,01.
- **Aplicación al Lema C.** q_b/q_m ≤ (2·max a)/(2·min a). Los índices b y b−1 caen en [0, L] porque b ≥ 1. Encadena bien con el Lema C con ρ = 1,01 < 2,46.
- **Numérica.** En todas las clases de L = 19 y 20, el cociente evaluado con los valores reales de la cadena es ≤ 1,000036.

### (6) Numérica independiente — **todo dentro de las cotas**

**Método.** Para L = 8…14 y todas las clases:
- la ley de W sale de la recurrencia D·F = x^L (filtro IIR), truncada en 45μ, donde la cola es < 10⁻¹²;
- u = f*f se calcula por FFT;
- a_v = Σ_t f(t) u(t+v).

| L | clases | max \|a_v/(Kζ₀^{v+1}) − 1\| | cota de (v) con valores reales / error real | 264 L⁵4^{−L} | max/min a_v |
|---|---|---|---|---|---|
| 8 | 13 | 5,56·10⁻⁵ | ≥ 198 | 132 | 1,0327 |
| 9 | 17 | 1,44·10⁻⁵ | ≥ 261 | 59,5 | 1,0180 |
| 10 | 21 | 3,67·10⁻⁶ | ≥ 340 | 25,2 | 1,0099 |
| 11 | 27 | 9,32·10⁻⁷ | ≥ 435 | 10,1 | 1,0054 |
| 12 | 30 | 2,35·10⁻⁷ | ≥ 549 | 3,92 | 1,0029 |
| 13 | 37 | 5,91·10⁻⁸ | ≥ 682 | 1,46 | 1,0016 |
| 14 | 47 | 1,48·10⁻⁸ | ≥ 837 | 0,53 | 1,0009 |

- Los errores coinciden con los que reporta `exp10` (5,6·10⁻⁵, 3,7·10⁻⁶ y 2,4·10⁻⁷ en L = 8, 10 y 12), y el cociente 1,0029 en L = 12 coincide con `exp08`. Esto lo confirma con un método distinto: suma directa, no residuos ni aritmética racional.
- La cota uniforme 264·L⁵4^{−L} no dice nada para L ≤ 13 (es > 1). Es lo esperable: el lema se enuncia para L ≥ 19.

## Observaciones para el autor

- **O1 (l. 39).** Cambiar "ρ = R/2 ≤ (1+1/19)/2 < 0,5264" por "ρ ≤ 10/19", y escribir ρ²/(1−ρ) ≤ 100/171 < 0,585.
- **O2 (l. 77).** Cambiar "decreciente para L ≥ 3" por "para L ≥ 4".
- **O3 (l. 73).** Opcional: mostrar el paso intermedio e·6,56·L⁵8^{−L}.
- **O4 (l. 41).** Opcional: aclarar que la cota de a^L usa L ≥ 19, porque para L = 2 falla.
- **O5 (rótulo).** Con esta revisión, el Lema Q′ puede figurar como [D] revisado.
  - El corolario "ℓ(p) → ∞" depende además del Lema C y del resto de `PRUEBA.md`, que están en la otra revisión.
  - Para L ≤ 18, Q′ descansa en `exp08`, que no revisé.

## Veredicto global

| Punto | Veredicto |
|---|---|
| (1) Cota de c | Correcta y demostrada para todas las clases, con ρ = 10/19 exacto |
| (2) Rouché | Correcto |
| (3) Contorno y residuo | Correcto |
| (4) Constantes | Correctas, salvo el detalle de L ≥ 4 |
| (5) Cociente final | Correcto |
| (6) Numérica | Confirma todo con margen amplio |

**Lema Q′ para L ≥ 19: demostrado.**
