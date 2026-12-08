#!/bin/bash
# Build the atlas. Preamble lives in preamble.tex (NOT YAML header-includes),
# because pandoc parses header-includes as Markdown and mangles % and $.
set -e
python3 preflight.py 00-front.md 01-counting.md 01-number-theory.md 02-algebra.md 03-geometry.md 04-trigonometry.md 05-complex.md > /dev/null
pandoc 00-front.md 01-counting.md 01-number-theory.md 02-algebra.md 03-geometry.md 04-trigonometry.md 05-complex.md \
  -o amc-archetype-atlas.pdf --pdf-engine=pdflatex -H preamble.tex --toc --toc-depth=1 -N
