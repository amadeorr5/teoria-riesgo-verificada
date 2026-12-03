#!/bin/bash
# Uso: bash exp75_lote.sh ETIQUETA:"x;y" ...  -> un archivo exp75_c4_<ETIQUETA>.txt por clase (R5, maxpts 5, prof 40)
PY="/c/Users/amade/scratch/Personal/Proyecto Lean/.venv/Scripts/python.exe"
for a in "$@"; do
  et="${a%%:*}"; cl="${a#*:}"
  PYTHONIOENCODING=utf-8 "$PY" -u exp75_c4_R5.py 5 40 "$cl" > "exp75_c4_${et}.txt" 2>&1
done
