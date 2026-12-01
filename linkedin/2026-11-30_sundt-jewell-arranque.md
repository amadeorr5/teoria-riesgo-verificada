Estado: no se publica por separado; su contenido se unió al post publicado el 2026-11-30 (`2026-11-30_sundt-jewell-completo.md`).

---

Empecé un proyecto personal: formalizar teoría del riesgo en Lean, un lenguaje donde escribís una demostración y la computadora verifica cada paso.

El primer objetivo es el teorema de Sundt y Jewell (1981). Si la cantidad de siniestros cumple p(n) = (a + b/n) · p(n−1), entonces la distribución solo puede ser Poisson, binomial negativa o binomial (o la degenerada en cero). Es la base de la recursión de Panjer, que se usa para calcular la distribución del costo total de una cartera.

Antes de escribir una línea revisé si alguien ya lo había hecho. Busqué en Mathlib, en las bibliotecas actuariales de Lean (actlib, formal-mathfin), en Rocq y en Isabelle. La matemática se conoce desde 1965 (Katz) y 1981, pero no encontré ninguna formalización. Mathlib tampoco tiene todavía la binomial negativa.

También quise verlo con datos reales: 170 mil pólizas de auto francesas de un año (freMTPL2freq). El gráfico de k·p(k)/p(k−1) contra k es una recta cuya pendiente estima a. Da a ≈ 0,038, con un intervalo del 95 % entre 0,028 y 0,046. Eso es una binomial negativa, no una Poisson, y la Poisson se rechaza con mucha holgura. Un detalle que me gustó: si mezclás pólizas con distinta exposición, la sobredispersión aparente se duplica.

En Lean ya quedaron demostrados, sin huecos, los casos de la degenerada, la Poisson y la binomial. Para la binomial, la máquina obliga a que b = −a(m+1) con m entero: es la parte más linda de la prueba. Falta el caso de la binomial negativa, que necesita la serie binomial con exponente real. Uso IA para escribir el código, y justamente por eso elegí Lean: lo que compila está verificado por la máquina, más allá de quién lo haya escrito.

#Actuaria #Lean4 #MétodosFormales #CienciaActuarial #Probabilidad

[Imagen: proyectos/01-sundt-jewell/datos/figuras/diagnostico_ab0.png]
Código, datos y bitácora del proyecto: https://github.com/amadeorr5/teoria-riesgo-verificada
