# Intentos — Proyecto 16

## Intento 1 (03/12/2026): verificación primal y forma de los certificados
- Primero se hizo un LP primal en g (relajación nodal) sobre todas las escaleras de 1/8, 1/12 y 1/16, más búsqueda local en 1/40 y 1/48. No hay violaciones; los márgenes están en `exp01_m12.txt`, `exp01_m16.txt` y `exp02_m48.txt`.
- La primera idea de prueba fue sumar certificados de un escalón. El paper ya dice que falla con cinco umbrales. Mirándolo como emparejamiento, cada η_q necesita un ξ ≥ 2η_q y otro ξ ≥ 1 + η_q. Los ξ_{r+q} ≥ 1 + η_q cubren la segunda condición, pero ξ_q ≥ 2η_q no vale en general, porque ξ_q sólo garantiza 2η_{⌈q/2⌉}.
- Después se buscaron certificados de pocas bisagras (exp04/05). Con m = 8 alcanzan dos bisagras. La búsqueda con Nelder–Mead no es confiable: falló en un caso cubierto por el Thm "gaps".
- **Resultado:** sin prueba. Queda la conjetura de las dos bisagras [C].
- **Próximo:**
  - reemplazar Nelder–Mead por un LP exacto en (a, b, c₁, c₂) con las bisagras t₁, t₂ en una grilla, para testear la conjetura en m = 12 y m = 16;
  - si se sostiene, buscar la fórmula de t₁ y t₂ en función de los umbrales.

## Intento 2 (03/12/2026): LP exacto para la conjetura de dos bisagras
- `exp06_bisagras_lp.py` usa un LP conservador con las bisagras en la grilla 1/(2m) (ver README).
- Resultado:
  - m = 8: las 120 escaleras certificadas;
  - m = 12, enumeración completa: las 2036 certificadas (134 necesitan dos bisagras);
  - m = 16, muestras al azar: todas certificadas.
- Se buscó una fórmula para la bisagra única con los rangos válidos en m = 8. No hay una regla simple: el rango depende de la estructura de los saltos.
- En una muestra de 1998 escaleras de 1/16 apareció **[4,8,10,12,13,14,15]/16**. Ningún φ con dos bisagras la certifica: la cota superior del margen, por Jensen y con bisagras en 1/256, da como máximo −0,0049 [N]. Con tres bisagras sí se certifica (+0,0106). **La conjetura de dos bisagras es falsa [N].** El Problema 5.1 no se ve afectado, porque la escalera cumple la cota con margen 0,066.
- **Próximo:**
  - medir cuántas bisagras hacen falta en función de r (¿r − 4? ¿⌈r/2⌉?);
  - hacer rigurosa la cota superior para bisagras fuera de la grilla, con una cota de Lipschitz en t;
  - buscar certificados con una bisagra por escalón al estilo del Thm "gaps", pero para saltos arbitrarios.

## Nota sobre R26 (proyecto 14, no editado porque está en revisión)
- [N] Una recursión de renovación w_{j+1} = Σ_d c_d(λ) w_{j−d} con c_d(λ) = Σ_k β_{d,k} λ^k y β TP2 genérico **no** preserva la MLR en λ (peor caso −0,99 en 3000 muestras). Para el caso uniforme +h hay que usar la forma específica de los coeficientes, c_d = colas de Poisson; no alcanza con un argumento genérico de composición TP2.
