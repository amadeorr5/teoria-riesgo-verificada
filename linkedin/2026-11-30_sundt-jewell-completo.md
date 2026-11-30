Estado: borrador. Es la continuación del post de arranque; si todavía no publicaste ese, conviene unir los dos en uno.

---

El teorema de Sundt y Jewell ya está verificado por computadora, completo.

Si la cantidad de siniestros cumple p(n) = (a + b/n)·p(n−1), entonces la distribución es Poisson, binomial negativa, binomial o la degenerada en cero, y no hay otra. Es la base de la recursión de Panjer. Ahora esa afirmación está demostrada en Lean 4, sin huecos, y la máquina chequeó cada paso.

Tres cosas que me dejó el proceso:

1. Lean te obliga a decir exactamente lo que suponés. Por ejemplo, "suma 1" tiene que incluir que la serie converja, porque en Lean una serie divergente "vale" 0. Y la binomial tiene que tener al menos un ensayo; si no, coincide con la degenerada y el "exactamente una" deja de ser cierto.

2. El caso a = 1 no sale con el criterio del cociente, que es lo que usaría cualquiera en papel. Terminó saliendo con una cota más simple, comparando con la serie armónica, que además cubre todos los casos a ≥ 1 de una vez.

3. La binomial negativa con parámetro real necesitó la serie binomial con exponente real, que Mathlib incorporó hace poco. Sin esa pieza, el resultado no se podía cerrar.

Hasta donde pude buscar (Lean, Rocq/Coq, Isabelle), es la primera formalización de este resultado. Está todo abierto: el código, los datos y una nota técnica en borrador.

Uso IA para escribir el código, y justamente por eso elegí Lean: lo que compila está verificado por la máquina, más allá de quién lo haya escrito.

Lo próximo: la recursión de Panjer, y llevar la binomial negativa a Mathlib.

https://github.com/amadeorr5/teoria-riesgo-verificada

#Actuaria #Lean4 #MétodosFormales #CienciaActuarial #Probabilidad
