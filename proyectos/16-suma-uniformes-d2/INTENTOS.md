# Intentos — Proyecto 16

## Intento 1 (03/12/2026): verificación primal y forma de los certificados
- Primero se hizo un LP primal en g (relajación nodal) sobre todas las escaleras de 1/8, 1/12 y 1/16, más búsqueda local en 1/40 y 1/48. No hay violaciones; los márgenes están en `exp01_m12.txt`, `exp01_m16.txt` y `exp02_m48.txt`.
- La primera idea de prueba fue sumar certificados de un escalón. El paper ya dice que falla con cinco umbrales. Mirándolo como emparejamiento, cada η_q necesita un ξ ≥ 2η_q y otro ξ ≥ 1 + η_q. Los ξ_{r+q} ≥ 1 + η_q cubren la segunda condición, pero ξ_q ≥ 2η_q no vale en general, porque ξ_q sólo garantiza 2η_{⌈q/2⌉}.
- Después se buscaron certificados de pocas bisagras (exp04/05). Con m = 8 alcanzan dos bisagras. La búsqueda con Nelder–Mead no es confiable: falló en un caso cubierto por el Thm "gaps".
- **Resultado:** sin prueba. Queda la conjetura de las dos bisagras [C].
- **Próximo:**
  - reemplazar Nelder–Mead por un LP exacto en (a, b, c₁, c₂) con las bisagras t₁, t₂ en una grilla, para testear la conjetura en m = 12 y m = 16;
  - si se sostiene, buscar la fórmula de t₁ y t₂ en función de los umbrales.

## Nota sobre R26 (proyecto 14, no editado porque está en revisión)
- [N] Una recursión de renovación w_{j+1} = Σ_d c_d(λ) w_{j−d} con c_d(λ) = Σ_k β_{d,k} λ^k y β TP2 genérico **no** preserva la MLR en λ (peor caso −0,99 en 3000 muestras). Para el caso uniforme +h hay que usar la forma específica de los coeficientes, c_d = colas de Poisson; no alcanza con un argumento genérico de composición TP2.
