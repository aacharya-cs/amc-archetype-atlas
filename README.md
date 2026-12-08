# The AMC Archetype Atlas

*A Finite Catalogue of the Patterns That Actually Appear*: a proof-heavy AMC 10/12
recognition trainer. 85 archetypes across six chapters (Counting and Probability, Number
Theory, Algebra, Geometry, Trigonometry, Complex Numbers), each with a trigger, theory,
worked examples, 30+ original practice problems ("isomorphs") and a confusable-with note,
plus a hyperlinked answer key: 2,621 problems in all, every answer code-verified.

**Read online:** https://aacharya-cs.github.io/amc-archetype-atlas/AMC-Archetype-Atlas.pdf (opens in the browser)<br>
**Download:** https://github.com/aacharya-cs/amc-archetype-atlas/releases/latest/download/AMC-Archetype-Atlas.pdf

Every push to `main` is built by CI, and the new PDF replaces the one on the **Latest build**
release and on the GitHub Pages site, so both links always serve the current book.

## Building locally

The LaTeX source is in [`book/`](book/) (see [`book/README.md`](book/README.md)). With TeX Live 2023+:

```bash
cd book && make        # -> book/amc-archetype-atlas.pdf
```

---

## Legacy: the original Markdown pipeline

The `*.md` chapter files and Python tools in the repository root are the original pandoc
source, kept for provenance. The LaTeX in `book/` is now the source of truth; the notes
below describe the old pipeline.

A proof-heavy AMC-12 recognition trainer by Ayan Acharya. Thesis: AMC problems
6–20 map to a bounded set of **85 archetypes**. Each archetype has a 5-part
schema (Trigger, Theory, Worked examples, Isomorphs = practice problems,
Confusable-with) plus an answer key.

**Current state:** 85 archetypes across 6 chapters, **2,621 isomorphs** (every
archetype at 30+), **319 pages**. Every answer is code-verified (sympy). No
competition problem is reproduced (see "Originality / collisions" below).

---

## Build

Requires **pandoc** and a **TeX Live** install with `pdflatex`. The preamble
(`preamble.tex`) loads: `amsmath, amssymb, amsthm, xcolor, tikz, mdframed,
titlesec, fancyhdr, newunicodechar, eso-pic`, plus **`lmodern`** (the one
package not always present in a base TeX Live — install with
`apt-get install -y --no-install-recommends lmodern`, or the
`texlive-fonts-recommended` bundle).

```bash
bash build.sh        # NOT ./build.sh — it is not marked executable
```

This runs `preflight.py` (sanity checks) then pandoc → `amc-archetype-atlas.pdf`.
The preamble lives in `preamble.tex` and is passed with pandoc's `-H`, **not** as
a YAML `header-includes` block — pandoc parses header-includes as Markdown and
mangles `%` and `$`. Do not move it into the front matter.

Chapter build order is fixed in `build.sh`:
`00-front → 01-counting → 01-number-theory → 02-algebra → 03-geometry →
04-trigonometry → 05-complex`. (Both `01-` files are intentional; the number is
a sort key, not a uniqueness constraint.)

---

## File structure of a chapter

Each archetype is a `## <Archetype Name>` section containing a
`\begin{trigger}…\end{trigger}` block, theory, a `### Worked examples` section,
and a `### Isomorphs` section. Isomorphs are numbered `1.`, `2.`, … and the list
**ends at** the line `**Confusable with.**`.

Answers live in a single `## Answers to Isomorphs` section per chapter, one
**blank-line-separated paragraph per archetype**:

```
**<Archetype Name>.** (1) $answer$ --- optional note. (2) $answer$ --- note. …
```

Answer LaTeX is always wrapped in `$…$`. The ` --- note` is optional per entry.

---

## Authoring tools

- **`integrate.py <bank.json> <chapter.md>`** — appends problems to archetypes.
  Bank format: `{"<Archetype Name>": [[question, answer_latex, note], ...]}`.
  It finds each archetype's `### Isomorphs`, numbers the new problems after the
  existing max, and extends the matching `**Name.**` answer-key paragraph. It
  wraps a bare answer in `$…$` automatically.
- **`normalize.py <chapter.md>`** — idempotent brace normalizer. **Run it after
  every edit, before building.** Safe to re-run.
- **`progress.py <chapter.md>`** — reports how many archetypes are at 30+, the
  total isomorph count, and lists any archetype below 30.
- **`preflight.py <files…>`** — build-time sanity checks (invoked by `build.sh`).
- **`dupscan.py`** — internal duplicate detector. Flags within-archetype pairs
  that share BOTH question and answer (true duplicates), not mere variations.
  Reads the chapter files in the current directory. No arguments.
- **`extscan.py <corpus.pdf>`** — external collision scanner. Shingles a supplied
  AMC corpus PDF and flags any new problem sharing a long verbatim token run.
  **You must supply your own corpus PDF** — it is copyrighted and is NOT included
  in this package. Requires `pdftotext` (poppler-utils).

Typical loop: write a verified JSON bank → `integrate.py` → `normalize.py` →
`bash build.sh` → `progress.py` to confirm counts.

---

## Hard-won gotchas (read before editing)

1. **Markdown inside LaTeX environments renders literally.** pandoc passes
   `\begin{env}…\end{env}` through verbatim, so `**bold**` / `*italic*` show up
   as literal asterisks inside `theorem`/`example`/`definition`/`proof`/`trigger`
   blocks. **Inside** those envs use `\textbf{…}` / `\emph{…}`. **In prose**
   (outside any env) use Markdown `**`/`*` and plain `"…"` quotes.
2. **Never write TeX-style `` ``…'' `` quotes in prose.** A double backtick opens
   a Markdown inline code span, which swallows the rest of the sentence (raw
   `\emph`, `$…$`, etc. then leak into the PDF). Use plain `"…"`.
3. **Escaping `%`:** a bare `%` inside a LaTeX env deletes to end of line — escape
   it `\%`. In plain prose pandoc auto-escapes `%` (safe).
4. **Every answer must be code-verified.** The project standard is a sympy check
   of each numeric answer before it enters a bank. String answers
   (yes/no/impossible/multi-answer) bypass the auto-checker — verify by hand.
   Known sympy traps: `Integer.is_square`/`.factorial()` are not methods (use
   `sqrt(Integer(n)).is_integer`, `factorial(n)`); `solve` undercounts conjugate
   equations like `z**2 == conjugate(z)` (4 roots, it says 2) — verify manually;
   sign-change solution counters miss tangent roots.
5. **Originality is load-bearing.** The copyright page states no competition
   problem is reproduced. Keep new problems original; run `extscan.py` against the
   corpus after adding any.
6. **Verify cevian / mass-point geometry with coordinates**, not by hand — the
   hand-reasoning has been wrong before (a "3:1" that was really 9:1).
