# Proyecto 24: intentos

## Intento 0 (2026-12-03): fuente y novedad
- Se bajó y leyó el TeX de arXiv:2412.00655v2: §2–§4 y la Conclusión. Enunciado y cita literal en el README.
- Novedad: ningún trabajo que cite la fuente lo resuelve (según resúmenes). **Pendiente:** leer la tesis de Q. Ren (Waterloo, 2026), que podría tener fórmulas explícitas.
- Idea de reducción a asignaciones de capas de cuantil, anotada en el README como [C] y sin verificar.

## Intento 1 (2026-12-03): tesis de Ren y verificación de la fórmula de capas
- **Tesis de Ren** (PDF de UWSpace, leída con pdftotext):
  - cap. 3 = el paper; repite literalmente "not our focus in this chapter" para h_i cóncavas heterogéneas;
  - cap. 2 = el caso homogéneo (Thm 2.1: con h cóncava, las tres inf-convoluciones son ρ_h);
  - §6.2 (trabajo futuro) no lo trata.
  - **El caso abierto sigue abierto.**
- **`exp01`** (modelo de 6 celdas equiprobables; X con 3–4 átomos; h_i cóncavas lineales por tramos al azar, sin que ninguna sea el mínimo).
  - Fuerza bruta:
    - n = 2: todas las asignaciones contramonótonas, por un PL para cada orden de las celdas (720 PL);
    - n = 3: particiones jackpot y scapegoat, m en una grilla, y los pares.
  - Resultado: coincide con la fórmula de capas en todos los casos (diferencia 0 a precisión de máquina). Es estrictamente mayor que ρ_{min h_i} en la mitad, así que el caso no es trivial.
  - Hubo un error de signo en una restricción del PL de n = 2; se corrigió antes de la corrida registrada.
- **Ideas de prueba [C, a escribir]:**
  - **n ≥ 3, forma jackpot.** El costo es x_1 + Σ_k Δ_k Σ_i h_i(p_i(k)), con p_i(k) = P(X ≥ x_k, A_i). Los incrementos d_{i,k} ≥ 0 cumplen Σ_i d_{i,k} = P(X = x_k). El costo es cóncavo en d y el conjunto es un producto de símplices, así que el mínimo está en un vértice: cada átomo entero a un agente.
  - **m < x_1.** Agrega (x_1 − m)(Σ_i h_i(q_i) − 1) ≥ 0, porque h_i(q) ≥ q.
  - **Scapegoat.** Con las duales h̃_i (convexas) el costo es m − ∫ Σ h̃_i(r_i) y vale el mismo argumento de vértices. Falta probar que nunca le gana al jackpot (numéricamente nunca le ganó).
  - **n = 2.** Fijado el orden de una variable común Z, el PL tiene ΔX_1 ≥ max(0, ΔX). Su rayo de recesión es una dispersión que preserva la media, así que no baja el costo con h cóncavas. Hay que mostrar que el vértice ΔX_1 = max(0, ΔX) se reordena en una asignación de capas.
- **Siguiente:** escribir las pruebas; X general (no discreta) como límite; ¿hay una forma cerrada del mínimo sobre σ (programación dinámica sobre capas, envolvente)?

## Intento 2 (2026-12-03): estrés, refutación y fórmula exacta
- **`exp02`.** Pruebas de estrés de la Conjetura L.
  - Scapegoat < jackpot en 2 de 60 casos, así que la forma jackpot sola no alcanza.
  - Las particiones finas (12 cuentas) coinciden con los vértices (30/30).
  - La búsqueda local sobre órdenes de 12 celdas queda atrapada (costo cóncavo): no sirve como chequeo.
- **Representación para n = 2 [D].** X_1 = q_1(U), X_2 = −q_2(U), q = q_1 − q_2. Por Jordan, el costo mínimo para un q dado es C(q). Con X discreta, q es una sucesión finita de bloques; por concavidad en las longitudes queda una permutación de los átomos (Teorema 3).
- **`exp03`.**
  - C(q) coincide con el PL por orden (300/300).
  - En 7 de 150 casos el mínimo sobre permutaciones queda estrictamente por debajo de min(J, S). Las formas óptimas son "N" (una cima y un valle interiores).
  - Con K ≤ 5, la enumeración exhaustiva de secuencias de celdas (12 celdas, sin usar la reducción a bloques) confirma el valor.
- **`exp04`: contraejemplo exacto.** K = 4, h_1 por (1/3, 2/5), h_2 por (1/20, 3/40) y (4/5, 21/25), X ∈ {0, 22, 23, 24} con probabilidades (1/20, 7/12, 1/3, 1/30): □⁻ = 21.46 < min(J, S) = 21.478. Lo encontró una búsqueda en grilla en el scratchpad. También hay uno con K = 5 sacado de `exp03`.
- **`exp06`.** Con n = 3, el término de pares hace falta: un tercer agente h_3 = min(1, t/ε) no cambia J ni S (exacto), y con 3 agentes al azar el par gana en 1 de 60.
- **`exp05`.** Búsqueda en grillas gruesas (G = 10, 20) con K = 4, 5: no encontró contraejemplos (9000 intentos). Los contraejemplos piden h_i que se crucen con pendientes cercanas a 1.
- **Escrito en `PRUEBA.md`:** Teoremas 1, 1′, 2 y 3 [D], y Props. 4 y 5 [D].
- **Pendiente:** pares con X no discreta; programación dinámica para el mínimo sobre K! permutaciones; condiciones para que □⁻ = min(J, S).

## Intento 3 (2026-12-03): condiciones, X general y estructura (`PRUEBA_2.md`)
- **Programación dinámica exacta sobre subconjuntos** (`exp07`), O(2^K K²); validada contra fuerza bruta.
- **Un solo cruce de h_1 − h_2 no alcanza** para □⁻ = min(J, S):
  - `exp08`, con un cruce: 1 de 600 casos, verificado exacto en `exp09`;
  - `exp10`, h_i de dos tramos: 6 de 800;
  - contraejemplo limpio con K = 4 (`exp09_un_cruce_limpio.json`): diferencia 239/1800.
  - "Transformación cóncava" es el caso trivial h_2 ≥ h_1.
- **Formas de los órdenes óptimos:** siempre con ≤ 2 extremos interiores (V, Λ, N, И) [N]. Conjetura 3.2.
- **X general:**
  - cota inferior por discretización con desplazamiento aleatorio de la grilla (sumas de Riemann de la forma por niveles, coárea) [D];
  - igualdad si hay una uniforme independiente [D];
  - igualdad en general condicionada a pocos extremos (Lema 2.3, esbozo) [C].

## Intento 4 (2026-12-03): Conjetura 3.2 (≤ 2 extremos), revisiones y paquete
- **Revisiones aplicadas.**
  - `revision.md` sobre PRUEBA.md: equivariancia por traslación, sublinealidad en 3(e), realización en 1′, ρ_{h_2}(X) en la Prop. 4, el ejemplo N de 8 celdas del revisor, y "caso sin resolver" en el README.
  - `revision_2.md` sobre PRUEBA_2.md: inf_s en la Prop. 2.1, el resumen y el Cor. 2.4; versión continua a derecha en la forma por niveles.
- **`exp12`: búsqueda adversarial de un contraejemplo a la Conjetura 3.2.** Usa una programación dinámica con conteo de extremos y ascenso local, con K ≤ 14. Sin contraejemplo: M2 − M3 ≤ −5.7·10⁻³.
- **`exp13`: movidas de intercambio.**
  - Con K = 6, mover un bloque alcanza siempre.
  - Con K = 7, cada familia (bloque, inversión, segmento) falla sola en algunos órdenes; la unión, nunca.
  - No logré una prueba: el intercambio necesita varios tipos de movida.
- **La conjetura queda [C], con evidencia [N].** Se pasa al paquete, como indicó el coordinador.
- **Paquete:**
  - `nota/main.tex` (DRAFT en inglés, con su PDF y `refs.bib` desde los DOI);
  - `apunte/apunte_contramonotona_distorsiones.tex` (apunte en castellano, con su PDF).
