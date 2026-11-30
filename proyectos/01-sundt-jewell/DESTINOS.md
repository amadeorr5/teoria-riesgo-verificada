# Dónde mandar la Etapa 1 (verificado el 2026-11-30)

## Recomendación, en orden

### 1. PR a formal-mathfin — destino principal del código
- **Repo:** https://github.com/formal-applied-math/formal-mathfin
- **Por qué:**
  - es la biblioteca activa más grande de finanzas y seguros en Lean (872 archivos, 56 estrellas, 10 contribuidores, PRs fusionados la semana pasada);
  - ya tiene la carpeta `MathFin/Insurance/`, con Lundberg, Bühlmann y Cramér–Lundberg, y no tiene Sundt–Jewell;
  - el repo trae `AGENTS.md` y `CLAUDE.md`, así que trabaja con IA abiertamente.
- **Qué piden** (`CONTRIBUTING.md`):
  1. buscar primero lo que ya existe;
  2. **cada módulo nuevo se conecta con objetos de la biblioteca** mediante un teorema "puente". No aceptan módulos aislados;
  3. agregarse como contribuidor en `README.md` en el primer PR;
  4. arrancar por issues etiquetados `good first issue`.
- **Trabajo previo:**
  - portar de Lean v4.36 a su toolchain, v4.35.0;
  - agregar el puente: nuestra `poisson b n` es igual a `(poissonMeasure b).real {n}` de Mathlib, y nuestra `negBinomial` se conecta con su `integral_integral_pow_poissonMeasure_gammaMeasure_eq_negBinomial` (mezcla Poisson–Gamma);
  - ubicarlo en `MathFin/Probability/Laws/` (las leyes) o en `MathFin/Insurance/`, según su `layers.py`.
- **Primer paso concreto:** abrir un issue que diga "Propuesta: caracterización de Sundt–Jewell de la clase (a,b,0)", con link a nuestro repo, y preguntar dónde va. **Mostrárselo a Amadeo antes de abrirlo.**

### 2. PR a actlib — alternativa más chica
- **Repo:** https://github.com/bjoernkjoshanssen/actlib
- **Por qué:** es actuarial, tiene un solo autor contactable (Kjos-Hanssen, Universidad de Hawái) y acepta PRs: fusionó uno el 12/11 y hay otro abierto.
- **Contras:**
  - Lean v4.33 y depende de `leancert`: habría que portar a una versión más vieja;
  - es menos estructurado y con menos alcance que formal-mathfin.
- Kjos-Hanssen publica en arXiv y es un buen candidato para avalar (*endorsement*) una futura subida a arXiv.

### 3. Anuncio en el Zulip de Lean
- **Canal:** `#mathlib4` (o el que corresponda), con el anuncio de la formalización y la pregunta sobre la **binomial negativa en Mathlib**, que es la Etapa 2.
- **Mostrarle el mensaje a Amadeo antes de mandarlo.**

### 4. La nota técnica: dónde NO y dónde sí
- ***Annals of Formalized Mathematics*: no por ahora.**
  - Su alcance excluye "formalizaciones de resultados conocidos sin aporte nuevo".
  - Acepta resultados conocidos si el paper cuenta lo que se aprendió formalizando.
  - Para entrar, la nota tendría que crecer: el argumento uniforme para a ≥ 1, las hipótesis que Lean obligó a explicitar, la serie binomial real como pieza faltante y, mejor todavía, sumar la recursión de Panjer y la clase (a,b,1).
  - **Es un buen destino para la versión ampliada, al cerrar la Etapa 3.**
- **arXiv:** desde enero de 2026 los autores nuevos necesitan el aval de alguien que ya publique en la categoría; el correo institucional ya no alcanza. Desde octubre de 2026 hay además un tope de 2 envíos por mes. Hace falta un avalador.
- **Revistas actuariales** (ASTIN, IME, SAJ): no, porque el teorema es de 1981 y no hay matemática nueva.
- **Congresos:**
  - Actuarial Research Conference 2027: la sede y la convocatoria todavía no están publicadas. Revisar en marzo de 2027. En 2026 la fecha límite fue el 1/5.
  - JoCo 2027 (IAA, Luxemburgo): la convocatoria cerró el 6/11/2026.
  - All Actuaries Summit 2027 (Sídney): cerró el 16/10/2026.
  - ITP 2027: todavía sin sede; la fecha límite probablemente sea en febrero de 2027.
- **Mientras tanto:** mostrarle la nota a la profesora de Estadística Actuarial (cátedra de FCE-UBA), como primer lector del área.
