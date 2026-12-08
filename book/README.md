# The AMC Archetype Atlas: LaTeX edition

Native LaTeX source for the book. These `.tex` files are now the source of truth,
replacing the pandoc/Markdown pipeline in the parent folder.

## Build

    make            # runs latexmk (pdflatex, several passes) -> amc-archetype-atlas.pdf
    make clean

Requires TeX Live with: libertinus, newtx, beramono, microtype, tcolorbox, enumitem,
titlesec, fancyhdr, needspace, ragged2e, pifont, tikz, hyperref. Intermediate files go to `build/`.

## Layout

    main.tex              document skeleton (front matter, the six chapters)
    atlas.sty             all of the design: page, fonts, colour themes, environments
    frontmatter/          half-title, title page, copyright page, "How To Use This Book"
    chapters/*.tex        one file per chapter, each ending in its own answer key
    tools/md2tex.py       the one-shot Markdown -> LaTeX converter (kept for provenance)

## Writing conventions

Each chapter opens with

    \chaptertheme{atlasblue}{0}     % accent colour + emblem (0-5)
    \chapter{...}
    \chapterlead{...}

and an archetype is written as

    \archetype{some-key}{Title}     % new page, "Archetype N.k", sets the link key
    \begin{trigger} ... \end{trigger}
    \subsection{Theory}  ...  \subsection{Worked examples} ...
    \subsection{Isomorphs}
    \begin{isomorphs} \item ... \end{isomorphs}
    \begin{confusable} ... \end{confusable}

The chapter's answer key (at the end of the chapter file) holds one block per archetype:

    \begin{answerset}{some-key}
    \ans{1} ...
    \ans{2} ...
    \end{answerset}

The key has to match the `\archetype` key. Problem numbers and answer numbers
hyperlink to each other. Other environments: `theorem`, `lemma`, `proposition`,
`corollary`, `definition`, `example`, `proof`, `keyidea`. Use `\foundations` and
`\beyondtheamc{Title}` for the unnumbered sections.

Markdown no longer gets in the way, so `\textbf`/`\emph`, `%` (escape it as `\%`)
and TeX quotes work everywhere.
