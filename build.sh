#!/usr/bin/env bash
set -euo pipefail
python3 quicksand_model.py
pdflatex -interaction=nonstopmode quicksand_canada.tex
pdflatex -interaction=nonstopmode quicksand_canada.tex
