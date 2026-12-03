# Revisión 2 — Teorema 6 (thm:e2), Proposición 7 y Lema 9

Fecha: 2026-12-03. Revisión independiente del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605). Revisé `TEOREMA.md` en su estado actual (commits c9b5072 y 46a4972) y `nota/main.tex` (thm:e2, líneas 140–154). La `revision.md` anterior no cubre estos resultados.

Script propio: `experimentos/revision_2.py`. No importa `diad.py` ni los `exp*`. Salida: `experimentos/revision_2_salida.txt` (**TODO OK, 29 chequeos**). Todo en aritmética exacta.

## Resumen

- **El Teorema 6 es correcto.** Hay un desliz en la línea 179: "3 unos" debe decir 4. Confirmado.
- **El Teorema 6 se puede fortalecer.** La parte de orden 3 vale **sin** pedir Δe₂ = 0. Hay pares en los que esa versión dice algo nuevo, y en uno de ellos verifiqué el testigo exacto.
- **El Lema 9 es exacto tal como se usa** (núcleo de 4 sumandos). Tal como está enunciado, para n genérico, **le faltan términos**: falla si alguna mezcla tiene ≥ 5 sumandos. Doy la forma corregida y la verifiqué.
- **El Teorema 6 no depende del Lema 9.** Usa la Proposición 7 y el Lema 5. El Lema 9 sólo se usa en §5.3, para la cola del núcleo.
- **Barrido exhaustivo.** Profundidad ≤ 6, largo ≤ 8: 37 vectores y 1332 pares ordenados, con dominancia exacta hasta 2⁹. No hay ningún par que viole el teorema.

## Veredictos por afirmación

| # | Afirmación (línea de TEOREMA.md) | Veredicto | Detalle |
|---|---|---|---|
| 1 | Lema 5 (l. 145–151): descomposición por niveles, a_i = 2θ_iε, cocientes i.i.d. con ley Y independientes de los colocados, fórmula exacta con Q y q | **Correcto** | S ≥ u ⇔ H′+c > v, o H′+c = v y p₀ ≥ u₀. Se usa en R3 y R5, siempre contra el cálculo exacto directo. |
| 2 | Prop. 7 (l. 155–163): desarrollo a tercer orden con resto O(ε⁴) uniforme en u₀ | **Correcto** | Los pesos de P(\|𝒜\|=k) están bien. El término k=1, c=1 tiene coeficiente 3e₃(a) (porque P(T_i = 2^m) = a_i), pero se anula exactamente porque q₁(v) = 0. La lista de acarreos de la l. 162 no es exhaustiva (falta, por ejemplo, cuatro sumandos iguales a 2^{m−1}). Igual vale P(c ≥ 1 \| 𝒜) = O(ε²), con constante que depende de n, que es lo que se usa. R3: (D − desarrollo)/ε⁴ queda acotado en 5 pares, m = 6..12, en los dos umbrales. |
| 3 | Fórmula de D con 4ε²Δe₂ g + 8ε³Δe₃ h₃ (l. 166) | **Correcta** | e_k(a) = (2ε)^k e_k(θ) y e₁ es igual en los dos vectores. R3: D/ε² y D/ε³ convergen a la predicción, con 6 cifras en m = 12. |
| 4 | g(t) = p²γ(f), con γ = 2^{J+2} − 4 (l. 169) | **Correcta** | R2: exacta en todo t ∈ (2^{L−1}, 2^L], L = 4..10. La cota J ≤ L−1 es automática. |
| 5 | h₃(t) = p³(24·2^{−⌈log₂η⌉} − 40) ≥ 8p³ en f ∈ (3/2, 2] (l. 170) | **Correcta** | R2: exacta en 508 umbrales. |
| 6 | Teorema 6, orden 2 (l. 179): v = 2^{L−1}+2^{L−3}+2^{L−4}+2^s | **Correcto, con un desliz** | Dice "v−c tiene **al menos 3 unos**". Debe decir **4**: los tres bits altos más al menos un bit de 2^s − c > 0. Con 3 unos, v−c *sería* una suma de 3 potencias, y la Prop. 7 no aplicaría. R3: el popcount mínimo de v−c (0 ≤ c ≤ n < 64) es exactamente 4. Además t = v+1 ≤ 2^{L−1}+2^{L−2}, así que γ = 4 y D = 16Δe₂p²ε² + O(ε³). La nota (l. 145) lo dice bien: "not a sum of at most three powers of two". |
| 7 | Teorema 6, orden 3 (l. 180) | **Correcto** | Popcount de v−c ≥ 5, fase ≈ 1,906 ∈ (3/2, 2], g(t) = 0 exacto y h₃ = 8p³. |
| 8 | Enunciado: si Δe₂ = 0, entonces Δe₃ ≥ 0 (l. 176; nota, l. 141) | **Correcto, pero se puede fortalecer** | En el umbral de orden 3, g(t) = 0 **exactamente** (γ = 0 en (3/2, 2]). Entonces D = 8ε³Δe₃h₃ + O(ε⁴) cualquiera sea Δe₂. Por lo tanto **la dominancia implica Δe₃ ≥ 0 sin hipótesis sobre e₂**. La prueba de la l. 180 ya lo demuestra, y basta borrar "si además". La versión fuerte no es vacía: θ = (1/2, 1/8, (1/16)⁶) y φ = (1/4)⁴ tienen Δe₂ = 5/256 > 0 y Δe₃ = −5/2048 < 0. R4 da D < 0 **exacto** en u = 976·2^{m+1}, m = 3, 4, 5, con D/ε³ → 8Δe₃h₃. Es un testigo exacto de que S_θ ≤st S_φ falla, aunque θ ≻ φ (mayoriza) y Δe₂ > 0. En el barrido (largo ≤ 6) no aparece ningún par así. Además, en el rango no hay ningún par con Δe₂ = 0, así que la cláusula de igualdad del enunciado actual no tiene casos ahí. |
| 9 | "En los 168 pares que dominan, la condición e₂ se cumple siempre" (l. 182) | **Consistente** | R1, mi barrido (profundidad ≤ 6, largo ≤ 8, hasta 2⁹, red 1/64): 496 pares dominan. Ninguno tiene Δe₂ < 0 ni Δe₃ < 0. Los 666 pares con Δe₂ < 0 fallan todos dentro del rango. |
| 10 | (1/2,1/4,1/8,1/8) contra (1/4)⁴: Δe_k ≥ 0 y no domina (l. 182) | **Correcto** | R1. |
| 11 | "El Teorema 6 es una consecuencia demostrada de la Conjetura 6" (l. 182) | **Correcto en el fondo; redacción confusa** | Lo que se quiere decir es que el Teorema 6 prueba una consecuencia de la Conjetura 6 (por la Schur-concavidad de las e_k). Sugiero esa redacción. |
| 12 | Lema 9 (l. 217–223), identidad de redondeo | **Correcto si todo \|M_j\| ≤ 4; incompleto en general** | Con k ≥ 1 quedan \|R\| ≤ n−1 sumandos colocados, cada uno ≤ 2^m. Si \|R\| ≥ 4, puede haber c ≥ 2, y entonces el término c = 1 necesita también S_R < 2^{m+2}. La fórmula correcta reemplaza Σ_k q_k(v−1)F_{k,1}(u₀) por Σ_k Σ_{c≥1} q_k(v−c) F_{k,c}(u₀), con F_{k,c} = Σ_jβ_jΣ_{\|T\|=k}(Π_T a)·P(todos los R ≤ 2^m, c2^{m+1}+u₀ ≤ S_R < (c+1)2^{m+1}). R5: el lema literal da diferencia exacta 0 en 30 casos del núcleo (\|M\| = 4). Con la mezcla (2,2,1,1,1,1) − (4,1,1,1,1) falla en 25 de 30 casos (por ejemplo m=3, v=11, u₀=4: diferencia −15/2097152). La forma corregida da 0 en los 30. **Corrección sugerida:** agregar la hipótesis "\|M_j\| ≤ 4" (que el núcleo cumple) o usar la suma sobre c. El resto de la prueba (c = 0, el término k = 0 se anula porque v > c) es correcto. |

## Respuesta a lo que pidió la auditoría
- **Enunciado y prueba del Teorema 6:** correctos (afirmaciones 6–8). Las únicas correcciones son la de la l. 179 y, opcionalmente, el fortalecimiento.
- **Lema 9:** correcto en el uso que se le da, incompleto como enunciado general (afirmación 12). El Teorema 6 no lo usa.
- **Chequeo exacto en vectores diádicos:** ningún par viola el teorema (afirmación 9).
- **"3 unos" en TEOREMA.md:179:** confirmado, debe decir 4.

## Sugerencias para la nota (thm:e2)
- Enunciar la parte de orden 3 sin la hipótesis de igualdad: "If $S_\theta\st S_\varphi$, then $e_2(\theta)\le e_2(\varphi)$ and $e_3(\theta)\le e_3(\varphi)$". En el esbozo (l. 153), borrar "when $\Delta e_2=0$" y agregar "since $g(t)=0$ at this threshold".
- Si se quiere mostrar que esa versión no es vacía, se puede citar el par (1/2, 1/8, (1/16)⁶) contra (1/4)⁴.

## Archivos
- `revision_2.md` (este archivo)
- `experimentos/revision_2.py`
- `experimentos/revision_2_salida.txt`
