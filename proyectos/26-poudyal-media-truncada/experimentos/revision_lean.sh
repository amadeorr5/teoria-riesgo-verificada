#!/bin/sh
# Revisión de lean/ConjeturaCompleta.lean (ver ../revision_lean.md). No modifica el original:
# (1) lo compila tal cual; (2) compila una copia temporal con revision_lean_extra.lean agregado al final
# (#print axioms de conjetura_1, num_eq, den_eq y el lema borde_constante). Correr desde la raíz del repo.
set -e
ORIG=proyectos/26-poudyal-media-truncada/lean/ConjeturaCompleta.lean
EXTRA=proyectos/26-poudyal-media-truncada/experimentos/revision_lean_extra.lean
TMP=$(mktemp -d)
sha256sum "$ORIG"
echo "== (1) original"; lake env lean "$ORIG" && echo "compila sin errores ni advertencias de sorry"
cat "$ORIG" "$EXTRA" > "$TMP/Copia.lean"
echo "== (2) copia + extra"; lake env lean "$TMP/Copia.lean"
rm -rf "$TMP"
