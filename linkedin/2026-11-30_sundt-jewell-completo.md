Estado: publicado el 2026-11-30 (perfil de Amadeo, actividad reciente). Salió sin la imagen: LinkedIn oculta el botón de adjuntar cuando genera la vista previa del link a GitHub.

---

Terminé el primer resultado de un proyecto personal: formalizar teoría del riesgo en Lean, un lenguaje donde escribís una demostración y la computadora verifica cada paso.

El teorema de Sundt y Jewell (1981) ya está verificado por computadora, completo. Si la cantidad de siniestros cumple p(n) = (a + b/n)·p(n−1), entonces la distribución es Poisson, binomial negativa, binomial o la degenerada en cero, y no hay otra. Es la base de la recursión de Panjer, que se usa para calcular la distribución del costo total de una cartera.

Antes de escribir una línea revisé si alguien ya lo había hecho: Mathlib, las bibliotecas actuariales de Lean (actlib, formal-mathfin), Rocq e Isabelle. Hasta donde pude buscar, es la primera formalización de este resultado.

Tres cosas que me dejó el proceso:

1. Lean te obliga a decir exactamente lo que suponés. "Suma 1" tiene que incluir que la serie converja, porque en Lean una serie divergente "vale" 0. Y la binomial tiene que tener al menos un ensayo; si no, coincide con la degenerada y el "exactamente una" deja de ser cierto.

2. El caso a = 1 no sale con el criterio del cociente, que es lo que usaría cualquiera en papel. Salió comparando con la serie armónica, que además cubre todos los casos a ≥ 1 de una vez.

3. La binomial negativa con parámetro real necesitó la serie binomial con exponente real, que Mathlib incorporó hace poco. Sin esa pieza no se podía cerrar.

También lo quise ver con datos: 170 mil pólizas de auto francesas de un año (freMTPL2freq). El gráfico de k·p(k)/p(k−1) contra k es una recta cuya pendiente estima a. Da a ≈ 0,038 (IC 95 %: 0,028 a 0,046): binomial negativa, y la Poisson se rechaza con holgura.

Usé IA para explorar ideas, buscar literatura y pasar las demostraciones a Lean. Justamente por eso elegí Lean: lo que compila está verificado por la máquina, más allá de quién lo haya escrito.

El código, los datos y la bitácora están abiertos, y la nota técnica está enviada a una revista. Lo próximo: un problema abierto sobre dependencia entre conteos de siniestros.

https://github.com/amadeorr5/teoria-riesgo-verificada

#Actuaria #Lean4 #MétodosFormales #CienciaActuarial #Probabilidad

[Imagen: proyectos/01-sundt-jewell/datos/figuras/diagnostico_ab0.png]
