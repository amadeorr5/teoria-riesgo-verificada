# Segunda revisión de R3 — §6 (caso algún m_j > 0) y correcciones de la primera ronda

**Fecha:** 2026-12-02. **Revisor:** referee adversarial independiente (IA usada como herramienta de revisión, a pedido de Amadeo).
**Objeto:** `R3_PRUEBA.md` en su versión actual (106 líneas; las referencias `l. N` son a esa versión). Primera ronda: `revision_R3.md`.
**Numérica:** escribí `experimentos/revision_R3_2.py`, que sólo usa mi propio código (`revision_R3.py`). No abrí `exp07`.

## Veredicto

**§6 es correcto.** Con §§0–5, que ya revisé en la primera ronda, R3_PRUEBA.md prueba la Conjetura 1 de Grigutis–Petkelis completa: la matriz reducida de (2.7) es κ×κ y no singular siempre que E S_N < 0, para cualquier m_j ∈ ℤ con D < 0. Encontré un solo defecto de redacción en §6 (l. 89, §2.2 abajo). La afirmación que justifica es verdadera y se prueba en dos líneas de álgebra. No hay huecos matemáticos.

## 1. Las seis correcciones de la primera ronda

| # | Pedido (`revision_R3.md` §5) | Estado |
|---|---|---|
| 1 | Alcance y l. 83 | **Aplicada.** l. 5 y l. 11 ya no dicen que m_j ≤ 0 haga falta, l. 83 remite a §6 y §6 cubre el caso. |
| 2 | Núcleo complejo (l. 24, l. 74) | **Aplicada.** l. 24 enuncia el teorema para π ∈ ℂ^κ, con la razón. l. 28 usa g_j: ℕ₀ → ℂ. l. 74 usa la aplicación ℂ-lineal ℂ^κ → ℂ^ρ. |
| 3 | U(ω) ≠ 0 en los ceros del borde (l. 54) | **Aplicada y correcta**: U(ω) = P'(ω)/B'(ω), por C¹ y cero simple de B. |
| 4 | Orden bien fundado (l. 32) | **Aplicada.** La inducción en el nivel y, y luego en la cadena de m = 0 de largo < N, está bien. |
| 5 | Precisar la errata del Lema 1 (l. 22) | **Aplicada**, con (3.10), la matriz y el Ejemplo 3. |
| 6 | Renumerar la segunda "## 5." | **Aplicada** (§5 Paso 4, §6 caso general, §7 verificación). |

## 2. §6 línea por línea

### 2.1 Sistema reducido (l. 87): correcto
- L_k = max(0, m_k + L_{k+1}) está bien definido. Como D < 0, la cota L_k = max(0, máximo de las sumas parciales de largo ≤ N) es un punto fijo. Además π^{(k)}_i = 0 para i < L_k, porque 𝓜_k ≥ L_k puntualmente.
- La cuenta Σ_k max(0, −m_k − L_{k+1}) = Σ_k (L_k − L_{k+1} − m_k) = κ es correcta.
- Ejemplo 1 del paper: las filas son R(π; α) restringidas, como dice l. 87. La fila impresa (p. 18) es la mía dividida por el prefijo G_{X₃+X₁}(α) ≠ 0.
- "ρ = κ por el Paso 4, que sólo depende de P": la mitad de Rouché (κ ≥ ρ) depende sólo de P. La otra mitad (ρ ≥ κ) sale de la caminata totalmente fusionada, que tiene el mismo P. Está bien.

### 2.2 Independencia del punto base (l. 89): correcto, pero la justificación está mal elegida
- **La identidad R_{ℓ−1} = G_{X_{ℓ−1}}R_ℓ − T_{ℓ−1}(G_{S_N} − 1) es verdadera.** Se ve directamente de la definición de R_ℓ: al multiplicar R_ℓ por G_{X_{ℓ−1}}, el término k = ℓ−1 de R_ℓ, que tiene prefijo G_{X_ℓ+⋯+X_{ℓ−2}}, queda con prefijo G_{S_N}. Los demás quedan con el prefijo que tienen en R_{ℓ−1}. Entonces G_{X_{ℓ−1}}R_ℓ = R_{ℓ−1} − T_{ℓ−1} + G_{S_N}T_{ℓ−1}. Es álgebra de series de Laurent, válida para cualquier vector c.
- **Defecto de redacción.** l. 89 la justifica "desenrollando como en el Paso 1, Ĝ_ℓ(G_{S_N} − 1) = R_ℓ". Eso usa las g_j del Paso 0, pero la biyección del Paso 0 **no vale** si algún m_j > 0: (R_j) en x < m_j es una restricción (g_j(x) = 0), no una definición, y para un π reducido arbitrario puede no haber familia (g_j). Hay que reemplazar esa frase por la cuenta directa de arriba. La afirmación no cambia.
- El resto está bien:
  - G_{X_{ℓ−1}}(α) ≠ 0 en los ceros, porque Π_k G_{X_k}(α) = 1.
  - El orden de anulación se conserva, porque G_{S_N} − 1 tiene orden exactamente μ_α y G_{X_{ℓ−1}} es analítico y no nulo en α (en el borde, μ = 1 y alcanza con valores).
  - R_{ℓ−1}(1) = R_ℓ(1).
- Numéricamente: H1 (la identidad en puntos s al azar, con c complejos al azar) da un residuo relativo ≤ 4·10⁻⁴⁰. H3b (en las raíces, las filas de base ℓ−1 son G_{X_{ℓ−1}}(α) por las de base ℓ) da ≤ 1·10⁻²⁵, que es la precisión de las raíces.

### 2.3 Fusión (l. 91–95): correcto
- **Z = X_{j−1} + X_j.** Es independiente, su soporte empieza en m_{j−1} + m_j con masa positiva, y la caminata sigue siendo periódica con la misma S_N. Correcto.
- **Mismos L_k para k ≠ j.** Como m_j > 0, la suma parcial que termina en j−1 es menor que la que termina en j, así que sacarla no cambia el máximo. Esto vale también para k = j−1, donde el L de Z es max(0, m_{j−1}+m_j, …) = L_{j−1} porque m_{j−1} < m_{j−1}+m_j. Correcto.
- **Rangos de Φ.** L_j = m_j + L_{j+1}, porque m_j + L_{j+1} ≥ m_j > 0. El rango de Φ es x ∈ [L_j, −m_{j−1}) y el dominio es y ∈ [L_{j+1}, −m_{j−1}−m_j), con x = y + m_j. Φ es triangular con diagonal p^{(j)}_{m_j} > 0. Si el rango es vacío, ambos lo son. Correcto.
- **T_Z = T_{j−1}∘Φ** (l. 93–94):
  - Escribí T en forma cdf, T_k = [G_{X_k}C_{k+1}]_{<0}. Esa forma es independiente de la forma con F_X de la matriz, y las dos coinciden (l. 38).
  - Los coeficientes de G_{X_j}C_{j+1} en grado x < −m_{j−1} usan sólo y ≤ x − m_j < −m_{j−1} − m_j, así que la truncación de C_{j+1} no los corta. Son (Φc)(x) si x ≥ L_j y 0 si x < L_j (incluido x < 0).
  - Los de grado ≥ −m_{j−1} no llegan a la parte negativa después de multiplicar por G_{X_{j−1}}.
  - Si también m_{j−1} > 0, los dos lados son 0. Correcto.
- **R^fus(c) = R_{j−1}(Φ̃c)** (l. 95): los prefijos coinciden porque G_Z = G_{X_{j−1}}G_{X_j}, T_j = 0 y los demás bloques son literalmente los mismos. Esto incluye el bloque anterior a Z, cuyo L es L_{j−1}. Correcto. Numéricamente, H2 da ≤ 6·10⁻⁴¹ y H3 (matriz original en base j−1 por Φ̃ igual a la fusionada en base Z, en las raíces) da ≤ 1·10⁻²⁵.
- **Núcleo(original) = Φ̃(núcleo(fusionado)).** Sale de la independencia de base aplicada a las dos caminatas, junto con que Φ̃ es biyectiva entre los dos espacios reducidos (ambos de dimensión κ). Correcto.

### 2.4 Inducción (l. 97): correcta
Cada fusión baja N en uno y conserva todas las hipótesis. Si N = 1, m₁ = D < 0. Termina en una caminata con todo m ≤ 0, donde L ≡ 0 y vale §§0–5. Probé cadenas de hasta 3 fusiones: después de resolver la caminata final y subir la solución por los Φ̃, coincide con la del sistema reducido original (error ≤ 3·10⁻¹¹, en doble precisión).

## 3. Numérica independiente (`experimentos/revision_R3_2.py`)

**Ejemplo 1 del paper** (m = (1, −3, 0), las tres leyes con soporte infinito, la Poisson truncada en grado 70):

| | Mi cálculo | Paper |
|---|---|---|
| E S₃ | −0,099841475 | 1/(e−1) − 15/22 |
| Raíz en el disco | −0,36479558 | −0,364796 |
| π^{(3)}_1, π^{(3)}_2 | 0,043998735 · 0,054613926 | 0,0439987 · 0,0546139, (4.2)–(4.3) |
| Contra iteración de valores | error 5·10⁻¹⁴ | |
| Identidades de §6 | ≤ 4·10⁻⁴⁰ (2 fusiones, m_final = (−2)) | |

**Batería** (94 caminatas con algún m_j > 0):
- 60 al azar, con N = 2..4, m_j ∈ {−3..2} y κ = 2..7.
- 22 adversariales:
  - varios m > 0 y positivos consecutivos: (2,2,−8), (1,1,1,−6), (1,−3,1,−3,1,−2);
  - bloques vacíos: (3,−2,−4), (1,0,−4), (0,1,−3);
  - m = 0 junto a m > 0.
- 12 con E S_N = −10⁻³ y −10⁻⁶.

Resultados:
- Raíces en D̄: κ en todos los casos.
- Máximos relativos: H1 3,6·10⁻⁴⁰, H2 5,6·10⁻⁴¹, H3 1,3·10⁻²⁵, H3b 1,2·10⁻²⁵.
- Cadena de fusiones contra el sistema reducido: 3,3·10⁻¹¹.
- Solución contra probabilidades verdaderas: 2,2·10⁻¹².
- σ_rel mínimo (equilibrado) de la matriz reducida: 7,7·10⁻². No hubo ningún caso singular.

## 4. Pedidos al autor
1. **l. 89:** reemplazar "desenrollando como en el Paso 1, Ĝ_ℓ(G_{S_N}−1) = R_ℓ" por la verificación algebraica directa de §2.2. Con algún m_j > 0 las g_j del Paso 0 pueden no existir, y la identidad no las necesita.
2. Opcional, l. 91: agregar la línea que explica por qué el L de Z coincide con L_{j−1}, que es el caso k = j−1 de "los mismos L_k".
3. l. 5 dice que §6 "todavía no fue revisado". Con esta revisión ya lo está.
