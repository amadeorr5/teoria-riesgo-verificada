#!/bin/bash
# Uso: bash exp76_lote.sh c ETIQUETA:"x;y" ...  -> exp76_c<c>_<ETIQUETA>.txt por clase (R5 perezosa, maxpts 5, prof 40)
PY="/c/Users/amade/scratch/Personal/Proyecto Lean/.venv/Scripts/python.exe"
c="$1"; shift
for a in "$@"; do
  et="${a%%:*}"; cl="${a#*:}"
  PYTHONIOENCODING=utf-8 "$PY" -u exp76_r5_perezoso.py "$c" 5 40 "$cl" > "exp76_c${c}_${et}.txt" 2>&1
done
