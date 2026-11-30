# Proyecto Lean

Formalización de matemática actuarial en Lean 4 + Mathlib, con la idea de llegar a resultados nuevos y contribuir a la investigación. Las habilidades del flujo de investigación están en `.claude/skills/` (`investigacion-frontera` → `lean-formalizacion` → `redaccion-de-papers`, más las de datos y estadística).

**Ruta de trabajo: `PLAN.md`.** Leerlo al empezar cada sesión, junto con la bitácora del último día y la `BITACORA.md` del proyecto en curso.

## Estructura

```
Proyecto Lean/                 (es el repo git)
├── CLAUDE.md                  este archivo: reglas del proyecto
├── PLAN.md                    ruta por etapas (sujeta a cambios)
├── RiesgoVerificado/          biblioteca Lean: un archivo por etapa
├── bitacora/                  un archivo por día: AAAA-MM-DD.md
│   └── README.md              índice de días con una línea cada uno
├── proyectos/                 una carpeta por proyecto o demostración
│   ├── README.md              índice y estado de cada proyecto
│   ├── _plantilla/            copiar para arrancar uno nuevo
│   └── NN-nombre-corto/       BITACORA.md de investigación, datos/, nota/
├── linkedin/                  borradores de posts (Amadeo publica)
└── correspondencia/           mails enviados y adjuntos — PRIVADO, fuera de git
    └── AAAA-MM-DD_persona/
```

## Reglas

1. **Bitácora diaria, siempre.** Al terminar cualquier trabajo del día, agregar o actualizar `bitacora/AAAA-MM-DD.md` (formato abajo) y su línea en `bitacora/README.md`. Si el día ya tiene archivo, se suma una sección; no se reescribe lo anterior. Fechas absolutas, nunca "ayer" u "hoy".
2. **Una carpeta por proyecto o demostración** en `proyectos/`, numerada en orden de inicio (`01-`, `02-`…), nombre corto en minúsculas con guiones. Se crea copiando `_plantilla/` y se registra en `proyectos/README.md`.
3. Cada proyecto tiene su `README.md` con enunciado, estado, fuentes y decisiones. El código Lean vive dentro de la carpeta del proyecto.
4. Lo que se manda a otras personas va a `correspondencia/` con el texto del mail y los adjuntos tal como salieron.
5. Nada de archivos sueltos en la raíz.
6. **Git:** commit al terminar cada tarea del plan. `correspondencia/`, `.claude/`, `.venv/`, `.lake/` y los datos crudos pesados no se versionan. Antes de cualquier push o de crear un repo público, mostrarle a Amadeo qué se sube y pedirle el OK.
7. **LinkedIn:** al cerrar cada hito, dejar un borrador en `linkedin/` según `linkedin/README.md`. Nunca publicarlo: lo publica Amadeo.
9. **Autoría:** el trabajo es siempre de **Amadeo Rodríguez Ribas**. Afiliación: *Facultad de Ciencias Económicas, Universidad de Buenos Aires, Buenos Aires, Argentina*. **ORCID: 0009-0006-9363-9605**, que va en todo paper, nota, preprint, envío y metadato. La IA se usó para facilitar la investigación (explorar y probar ideas, buscar literatura) y para llevar las demostraciones a Lean. Así se escribe en notas, papers, mails, posts, PRs e issues; nunca se presenta a la IA como autora. En revistas de Springer se describe en la sección de métodos y se agrega una "AI use declaration" al final.
10. **Prioridad de investigación (desde 30/11/2026):** probar algo nuevo o resolver algo que no estaba probado, más que reformalizar resultados conocidos.
8. **Canales:** al cerrar cada hito, recorrer `CANALES.md` canal por canal (GitHub propio, formal-mathfin, actlib, Mathlib, Zulip, LinkedIn, cátedra, revistas, congresos, preprints) y anotar qué se manda y qué queda pendiente. Mantener `CANALES.md` al día: fechas límite, issues y PRs abiertos, respuestas. Los mails a personas se dejan como borrador en `correspondencia/` y los manda Amadeo.

## Formato de la bitácora

```markdown
# AAAA-MM-DD

## Qué hicimos
- ...

## Decisiones
- ...

## Pendientes
- [ ] ...

## Archivos tocados
- `ruta` — qué cambió
```
