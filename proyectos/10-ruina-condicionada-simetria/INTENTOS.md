# Intentos — 10 ruina condicionada, simetría en p y q

## Intento 1 (2026-12-02): lectura del marco exacto
- Leí la fuente de arXiv:1812.00687 y el PDF publicado (MCAP 27:54, 2025, CC-BY). La Conjetura 2.9 figura igual en los dos.
- Marco: {0,…,N}, p(i), q(i) > 0, p + q ≤ 1, absorción en 0 y en N; W_{0:i:N} = T condicionado a X_T = N.

## Intento 2 (2026-12-02): prueba
- La transformada h del radar funciona. Además hay una prueba más elemental: al intercambiar p y q, cada trayectoria ganadora se multiplica por r^{N−i}. Eso da r^i w'(n, i) = r^N w(n, i), y de ahí la ley condicional sale idéntica.
- Vale igual para B, la duración condicionada a perder (factor r^{−i}).

## Intento 3 (2026-12-02): Lean
- `lean/Simetria.lean`: w definida por la recursión del primer paso.
  - `escala`, por inducción en n;
  - `ley_condicional_simetrica`, con `tsum_mul_left`;
  - `nucleo_h_transformada`, con `field_simp`.
- Hubo dos errores menores: un comentario de documentación colgado y un `ring` sobrante tras `field_simp`. Corregidos, el archivo compila sin `sorry` y con axiomas estándar.

## Intento 4 (2026-12-02): recíprocas
- Cadenas condicionadas iguales ⇔ r constante (N ≥ 3) [D], en dos líneas.
- Ley de W:
  - N = 3 simbólico: la simetría desde un arranque ⇔ r(1) = r(2) [D].
  - El primer intento simbólico para N = 4, 5 con `solve` era demasiado pesado; lo corté.
  - Con N = 4 e i = 1, los coeficientes exactos dan simetría ⇔ r(1) = r(3) y [r(2) = r(1) o p(1) = p(3)]. **Hay simetría con r no constante** desde i = 1 y desde i = 2, pero no desde i = 3 (`exp04`, exacto).
  - Conjetura [C]: la simetría para todo i ⇔ r constante. Respaldo numérico en `exp05`.

## Intento 5 (2026-12-02): Lean para B
- Agregué `v` (perder en el paso n), `escala_perder` (r^i v' = v) y `ley_perder_simetrica`. Compilan sin `sorry`; hubo que corregir el orden de un `rw`.

## Intento 6 (2026-12-02): novedad
- OpenAlex: ningún trabajo que cite el paper resuelve la conjetura.
- No leí Beyer–Waterman (1977) ni Lengyel (2009); hay que ver si su método para p constante es el mismo conteo de trayectorias.

## Intento 7 (2026-12-02): correcciones de la revisión (`revision.md`, c3cd387)
- Atribución: el argumento de la transformada h y la afirmación de la recíproca para las cadenas son de Beyer–Waterman (1977). La identidad en funciones generadoras (p y q constantes) es de Lengyel (2009, Teo. 6). TEOREMA §3 y §4 y el README quedan reescritos con lo que es nuestro.
- Lean: dejé documentadas en comentarios las dos salvedades: `rho` sin sumabilidad ni positividad, y `rhoF` no ligada a `rho`. No cambia ningún enunciado.

## Intento (2026-12-03): empaquetado
- Nota corta en inglés `nota/main.tex` (DRAFT), con el método atribuido a Beyer–Waterman (1977) y la identidad en funciones generadoras a Lengyel (2009, Teo. 6). Apunte de estudio `apunte/apunte_ruina_condicionada.tex`.
- Se rechequeó el ejemplo con N = 4 con fracciones exactas: los cocientes w/w' valen 3/4 desde i = 1, 3/2 desde i = 2, y 1/2, 1/2, 57/89, … desde i = 3.
