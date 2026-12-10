# The AMC Archetype Atlas

*A Finite Catalogue of the Patterns That Actually Appear*: a proof-heavy AMC 10/12
recognition trainer. 97 archetypes across six chapters (Counting and Probability, Number
Theory, Algebra, Geometry, Trigonometry, Complex Numbers), each with a trigger, theory,
worked examples, 30+ original practice problems ("isomorphs") and a confusable-with note,
plus a hyperlinked answer key: 3,077 problems in all, every answer code-verified.

Each archetype also lists where it has appeared on recent contests (**Seen on the AMC**:
citations linked to the AoPS Wiki, never the problem text), and 96 original **companion
problems** accompany specific recent AMC 10 problems. The classification of the 2023-2025
AMC 10 A/B papers, the companion problems and their verification scripts are in
[`data/amc-classification.json`](data/amc-classification.json); `tools/amc_integrate.py`
merges them into the chapters (re-run it after adding more papers). Verification scripts
for the twelve archetypes added in the second round are in [`data/checks/`](data/checks/).

**Read online:** https://aacharya-cs.github.io/amc-archetype-atlas/AMC-Archetype-Atlas.pdf (opens in the browser)<br>
**Download:** https://github.com/aacharya-cs/amc-archetype-atlas/releases/latest/download/AMC-Archetype-Atlas.pdf

Every push to `main` is built by CI, and the new PDF replaces the one on the **Latest build**
release and on the GitHub Pages site, so both links always serve the current book.

## Building locally

With TeX Live 2023 or later:

```bash
make            # latexmk (pdflatex, several passes) -> amc-archetype-atlas.pdf
make clean
```

Intermediate files go to `build/`.

## Layout

    main.tex              document skeleton (front matter, the six chapters)
    atlas.sty             the design: A4 page, fonts, colour themes, environments
    frontmatter/          half-title, title page, copyright page, "How To Use This Book"
    chapters/*.tex        one file per chapter, each ending in its own answer key
    tools/                PDF compression and the Pages redirect, used by CI
    archive/              the original pandoc/Markdown source, kept for provenance only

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
