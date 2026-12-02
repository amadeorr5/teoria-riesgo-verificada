**Estado:** borrador (lo revisa y publica Amadeo; esperar a confirmar los enunciados Lean del punto de control)

---

¿Siempre existe la forma "más segura" de juntar riesgos?

Si conozco la distribución de cada riesgo por separado pero no cómo dependen entre sí, una pregunta natural es si hay una dependencia que haga a la suma lo menos riesgosa posible para **todas** las medidas convexas a la vez: varianza, primas stop-loss, expectiles. Eso es un mínimo en orden convexo.

Se sabe que no siempre existe (Bernard, Jiang y Wang, 2014), pero los ejemplos conocidos usan distribuciones "raras", con huecos. Con densidades decrecientes, en cambio, existe.

Lo nuevo:
🔹 Encontré tres distribuciones **unimodales** en {0,…,5} (y otras estrictamente unimodales en {0,…,6}) para las que **no existe** la suma mínima. La unimodalidad no alcanza.
🔹 La prueba es un certificado finito de números racionales (dualidad de transporte óptimo) y está **verificada en Lean 4**, junto con la teoría que lo hace válido: de las primas stop-loss a todas las funciones convexas.
🔹 El mismo método certifica que el mínimo **sí** existe en otros casos, por ejemplo con tres binomiales.
🔹 En miles de casos resueltos de forma exacta no apareció ningún contraejemplo con distribuciones log-cóncavas (binomial, Poisson, binomial negativa), ni con distribuciones decrecientes, ni con marginales iguales. Quedan como conjeturas.

Usé IA para explorar ideas, buscar literatura y pasar las demostraciones a Lean. El núcleo de Lean verifica cada paso, lo haya escrito quien lo haya escrito.

#CienciaActuarial #Lean4 #FormalVerification #RiskManagement #Probabilidad
