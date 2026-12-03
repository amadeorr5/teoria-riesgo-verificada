# Cuarta revisión independiente (Proyecto 07), 2026-12-02

**Alcance:** `TEOREMA.md` en el estado de 74d4fa0, que incluye c83cadc y af2a5b7:
- §9, Lema 5′ y lo que §9 marca como probado;
- la autocorrección de §7 (l. 244) y de `INTENTOS.md`, Intentos 7–8 (l. 51–68).

Revisión en papel, sin script nuevo: todo lo numérico que importa ya está cubierto por `revision_3.py`.

**Veredicto global:**
- El Lema 5′ es correcto, salvo que **le falta la hipótesis Δ > 0**. Sin ella el enunciado es falso, aunque la corrección es trivial.
- §9 etiqueta bien lo demostrado y lo numérico, con un matiz en el ítem 1.
- El Teorema 6 no depende de los conteos de grilla retirados.

## 1. Lema 5′ (TEOREMA l. 272–277): **correcto si se agrega Δ > 0**

Revisé la prueba paso a paso.

1. **ρ y κ.** El Lema 5 da P_Z = P_X en (t₀, ∞) (más precisamente, P(Z > t) = P(X > t) para t ≥ t₀). Entonces σ = ρ − κ, con ρ = P_Z|_{(−∞,t₀]} y κ = P_X|_{(−∞,t₀]}, tiene momentos 0..d−1 nulos y m_d(σ) = Δ. ✓

   La observación de que en t₀ mismo las masas pueden diferir es correcta, y es la razón para trabajar en (−∞, t₀] cerrado.
2. **Q.** Q(z) = (t₀−z)^e Π_{x<t₀, x∈supp κ}(z−x)² es ≥ 0 en (−∞, t₀] y tiene grado 2r + e ≤ d−1. Como ρ y κ tienen los mismos momentos hasta d−1, ∫Q dρ = ∫Q dκ. ✓

   Q se anula en supp κ: los átomos x < t₀ por los cuadrados, y el átomo en t₀, si e = 1, por el factor (t₀−z). Así ∫Q dκ = 0. ✓
3. **Soporte de ρ.** De ∫Q dρ = 0 con Q ≥ 0 en el soporte de ρ, se sigue que ρ vive en los ceros de Q en (−∞, t₀]. Esos ceros son exactamente supp κ:
   - si e = 0, κ no tiene átomo en t₀, Q(t₀) > 0, y ρ tampoco puede tener masa en t₀;
   - si e = 1, t₀ ∈ supp κ.

   ✓ Hace falta que e = 1 *si y sólo si* κ tiene un átomo en t₀. El texto lo dice ("más, quizá, uno en t₀"), pero conviene hacerlo explícito.
4. **Vandermonde.** ρ y κ viven en los mismos r + e puntos distintos, con r + e ≤ d − 1 − r ≤ d − 1. La matriz de Vandermonde de los momentos 0..d−1 en esos nodos tiene rango columna completo, así que los pesos coinciden y ρ = κ. ✓
5. **Contradicción.** De ρ = κ sale m_d(σ) = 0, es decir Δ = 0. **Eso sólo contradice algo si Δ > 0.** El enunciado (l. 272) no lo exige, a diferencia del Lema 5 original.
   - Contraejemplo al enunciado literal: X = Y = ½δ₀ + ½δ₂, con n = 5 y t₀ = 1. Entonces D ≡ 0, κ = ½δ₀, r = 1, e = 0 y 2r + e = 2 ≤ 3. Sin embargo Z = X cumple la cadena.
   - **Corrección:** agregar "y Δ > 0" a la hipótesis. Con Δ = 0 se tiene X ≤_{n-cx} Y, y Z = X sirve siempre.

Comprobaciones de los casos particulares:
- r = 1, e = 0 recupera el Lema 5 (para n ≥ 4, 2 ≤ d−1).
- r = e = 0 da Q ≡ 1 y ρ = 0, que es el segundo caso del Lema 5.
- La exigencia n ≥ 4 es coherente.

## 2. Lo que §9 etiqueta como probado

| Ítem | Etiqueta | Veredicto |
|---|---|---|
| 1. Teorema 4 (l. 270) | [D] | **Correcto**, con un matiz: la frase "ningún certificado de Farkas en ℝ" es más general que el teorema de §6.1, que trata certificados de la forma allí escrita, con finitos términos. La prueba se extiende sin cambios a μ y ν medidas finitas positivas con los momentos necesarios. Conviene decir "ningún certificado de la forma de §6.1". |
| 2. Lema 7 (l. 271) | [D] | **Correcto** (revisado en la ronda 3). La equivalencia es para Z con valores en [−M, b] y supp X ∪ supp Y ⊂ [−M, b], como dice §8. |
| 3. Lema 5′ (l. 272–277) | [D] | **Correcto si se agrega Δ > 0** (§1). |
| 4. Consecuencia (l. 278) | sin etiqueta | **Correcta**, con Δ > 0. Un toque con d par y 2r + e ≤ d−1 (más X ≤_{n-wcx} Y y Δ > 0) sería un contraejemplo para ese n impar, así que toda prueba del caso impar tiene que excluirlo. "Con d impar sí existen (Teorema 6, r = 1, e = 0)" es correcto. |
| 5. Evidencia (l. 279–282) | [N] | **Bien etiquetada como numérica.** El texto ya reconoce que el resultado de `exp14` (40 de 40 infactibles con Bernstein) no es concluyente. La infactibilidad por grilla con r = 1, e = 0 también es sólo numérica, porque Y está restringida a una grilla de soporte. |
| 6. Rutas (l. 283–286) | sin etiqueta | Son propuestas; no afirman nada. |
| §8, l. 263 | [C] | Ya está marcada [C] y remite al Lema 5′ para el caso 2r + e ≤ d−1. Resuelve la objeción de la ronda 3. Falta agregar ahí también Δ > 0. |

El encabezado de §9, "problema abierto", es correcto: nada en §9 prueba ni refuta el caso impar n ≥ 5.

## 3. Autocorrección (TEOREMA §7, l. 244; INTENTOS l. 51–68)

**El Teorema 6 no depende de los conteos retirados: confirmado.**
- La prueba de §7 (pasos 1–5) es exacta.
- En la ronda 3 la verifiqué sin ninguna grilla:
  - P y P′ con signos exactos;
  - la identidad para ω y los momentos, en forma simbólica;
  - D ≥ 0 con conteo exacto de raíces por trozos, tanto en la versión continua (d = 3, 5, 7) como en la discreta (n = 4..12), calculando D directamente a partir de las leyes.
- Los conteos de "toques" retirados (`exp10`/`toque2`) sólo aparecían como comentario en §7 y en el Intento 7, nunca como premisa.
- La corrección de l. 244 y del Intento 7 (l. 52) es adecuada: dice qué estaba mal (D ≥ 0 sólo en la grilla de t) y que no sostiene nada.

**Inconsistencia de redacción a aclarar:** los textos describen de forma distinta en qué n aparecían los artefactos.
- La versión retirada del Intento 7 decía 0/60 con n = 5 y 0/40 con n = 7, y que aparecían "sólo con n par".
- El Intento 7 corregido (l. 52) dice que aparecían "para n par".
- El Intento 8 (l. 64) dice "para todo n".
- §7, l. 244, dice "en n = 4, 5, 6 por igual".
- §9, ítem 5, dice que con r = 1, e = 0 y n = 5 la relajación por grilla es **infactible**.

Probablemente las búsquedas son distintas (`toque2` con e = 0 frente a `exp13` con e = 1), pero el texto no lo dice. Sugiero indicar, en cada caso, qué búsqueda y qué (r, e) produjeron los artefactos. No cambia ninguna conclusión.

## Veredictos por afirmación

- **Lema 5′:** correcto, **agregando la hipótesis Δ > 0**. El enunciado actual (l. 272) es falso sin ella; el contraejemplo trivial es X = Y.
- **§9 etiqueta como [D] sólo lo probado:** sí. Matices: Δ > 0 en el ítem 3, y el alcance de "ningún certificado" en el ítem 1.
- **§8, l. 263:** ya es [C] y remite al Lema 5′. Correcto, salvo que falta Δ > 0.
- **Autocorrección de §7 e INTENTOS:** adecuada. **El Teorema 6 no depende de los conteos retirados.** Queda la inconsistencia de redacción sobre en qué n aparecían los artefactos.
