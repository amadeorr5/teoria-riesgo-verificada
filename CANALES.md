# Canales de difusión y publicación

Lista viva de todos los lugares donde se publica, comparte o envía lo que hace el proyecto.
**Al cerrar cada hito, recorrer esta lista y decidir canal por canal:** qué se manda, qué queda pendiente y qué no aplica. Lo decidido se anota en la bitácora del proyecto.

Regla general: **nada sale sin el OK de Amadeo.** Claude prepara borradores; Amadeo aprueba y, en el caso de los mails y LinkedIn, envía o publica él.

## 1. Código

| Canal | Qué va | Estado / próximo paso |
|---|---|---|
| **GitHub propio**: https://github.com/amadeorr5/teoria-riesgo-verificada | Todo el código, los datos derivados y las notas. Push al cerrar cada tarea. | Activo |
| **formal-mathfin**: https://github.com/formal-applied-math/formal-mathfin | Resultados terminados, portados a su versión de Lean y con el puente a sus objetos (ver su `CONTRIBUTING.md`) | Issue [#665](https://github.com/formal-applied-math/formal-mathfin/issues/665) abierto el 30/11/2026 (Sundt–Jewell). Esperar respuesta y después hacer el PR. |
| **actlib**: https://github.com/bjoernkjoshanssen/actlib | Alternativa más chica (Lean v4.33, depende de `leancert`) | Sin usar. Su autor (Kjos-Hanssen) podría avalar una subida a arXiv. |
| **Mathlib**: https://github.com/leanprover-community/mathlib4 | Piezas generales: binomial negativa (Etapa 2), Poisson compuesta (Etapa 4) | Antes de cada PR, consultar en el Zulip |

## 2. Comunidad

| Canal | Qué va | Estado |
|---|---|---|
| **Zulip de Lean**: https://leanprover.zulipchat.com | Consultas de diseño antes de los PRs a Mathlib; anuncio de resultados terminados | Sin usar. **Mostrarle cada mensaje a Amadeo antes de mandarlo.** |
| **LinkedIn** (cuenta de Amadeo) | Un post por hito, con borradores en `linkedin/` | Dos borradores de la Etapa 1 pendientes de publicar |

## 3. Personas (privado: los textos van en `correspondencia/`, fuera de git)

| Persona | Para qué | Estado |
|---|---|---|
| Profesora de Estadística Actuarial (FCE-UBA) | Primera lectora del área; contacto con investigadores | Mail del 30/11 enviado. Borrador de la nota de Sundt–Jewell **sin enviar** (lo manda Amadeo). |

## 4. Revistas

Detalle y verificación en `proyectos/01-sundt-jewell/DESTINOS.md`. La lista ampliada se completa con el relevamiento de revistas en curso.

| Revista | Para qué tipo de trabajo | Nota |
|---|---|---|
| *Annals of Formalized Mathematics* (https://afm.episciences.org) | Formalización **con aprendizaje matemático**, no solo replicar un resultado conocido | No acepta formalizaciones "sin aporte". Apuntar con Etapas 1 + 3 juntas. |

## 5. Congresos y eventos

| Evento | Fecha límite | Estado |
|---|---|---|
| Actuarial Research Conference 2027 | Sin publicar (en 2026 fue el 1/5) | Revisar en marzo de 2027 |
| ITP 2027 | Sin publicar (probablemente febrero de 2027) | Revisar en enero de 2027 |
| CPP 2027 | Revisar | — |
| JoCo 2027 / All Actuaries Summit 2027 | Cerrados | — |

## 6. Preprints

| Canal | Requisito | Estado |
|---|---|---|
| arXiv (math.PR, q-fin.RM, cs.LO) | Desde enero de 2026, los autores nuevos necesitan el aval de alguien que ya publique en la categoría. Tope de 2 envíos por mes. | Buscar avalador (Kjos-Hanssen, mantenedores de formal-mathfin, alguien de la facultad) |
| Zenodo | Sin aval; da DOI | Alternativa si no se consigue aval. **Ojo:** algunas revistas no aceptan manuscritos ya depositados; verificarlo antes. |
