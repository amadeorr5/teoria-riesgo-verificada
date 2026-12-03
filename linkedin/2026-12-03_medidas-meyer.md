Estado: borrador (escrito por Claude; lo revisa y decide Amadeo). No publicar antes de que Amadeo lea la nota.

---

¿Cuánta aversión al riesgo "respeta" una medida de riesgo?

Un preprint reciente sobre medidas de riesgo de Meyer (arXiv:2509.24747) deja abierta esta pregunta. Si una medida de capital es consistente con las preferencias de todos los agentes al menos tan aversos como una utilidad v, ¿es siempre consistente con algún orden de aversión constante (CARA)?

La respuesta es sí, y con un número explícito: la máxima aversión absoluta de v, sup R_v. En un espacio sin átomos, ser consistente con v equivale exactamente a ser consistente con el orden CARA de ese nivel. Si la aversión de v no está acotada, sólo queda la medida del peor caso.

La idea central es una ruina del jugador que termina en finitos pasos. La cash-aditividad permite llevar cualquier comparación local al punto donde v es más aversa. Una cadena de pasos chicos, cada uno aceptable para todos esos agentes, llega en finitos pasos a una lotería que domina estocásticamente a la que se quiere comparar. Así no hace falta ninguna continuidad de la medida.

También aprendimos que la hipótesis "sin átomos" no es un detalle: en un espacio de dos estados el resultado falla.

Estado: demostrado en papel, con chequeos numéricos y una revisión interna independiente. No está formalizado en Lean. La nota todavía es un borrador.

Usé IA (Claude) para explorar ideas, buscar literatura y hacer las cuentas; la responsabilidad del resultado es mía.

#MatemáticaActuarial #MedidasDeRiesgo #DominanciaEstocástica
