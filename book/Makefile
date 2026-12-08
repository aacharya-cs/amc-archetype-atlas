# Build the book:   make        -> amc-archetype-atlas.pdf
# Clean:            make clean
PDF = amc-archetype-atlas.pdf

all: $(PDF)

$(PDF): main.tex atlas.sty frontmatter/*.tex chapters/*.tex
	latexmk
	cp build/main.pdf $(PDF)

clean:
	latexmk -C
	rm -rf build

.PHONY: all clean
