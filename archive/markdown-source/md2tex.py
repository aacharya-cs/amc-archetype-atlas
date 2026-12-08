#!/usr/bin/env python3
"""One-shot converter: the pandoc-Markdown sources of the Atlas -> native LaTeX.

Usage (from the repo root):
    python3 book/tools/md2tex.py

Writes book/frontmatter/howto.tex and book/chapters/*.tex.  After conversion the
.tex files are the source of truth; this script is kept only for provenance.

Pipeline per chapter:
  1. Pre-process the Markdown: parse the answer key into per-problem entries.
  2. Run pandoc (markdown -> latex) for inline/block conversion.
  3. Post-process into semantic macros defined in atlas.sty:
       \\archetype{key}{Title}, isomorphs list, confusable box, answerset, \\ans{n}.
"""
import re, subprocess, sys, os, unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'book')

CHAPTERS = [
    # file, output name, theme colour, emblem index
    ('01-counting.md',      'counting',      'atlasblue',  0),
    ('01-number-theory.md', 'number-theory', 'atlasteal',  1),
    ('02-algebra.md',       'algebra',       'atlasplum',  2),
    ('03-geometry.md',      'geometry',      'atlasamber', 3),
    ('04-trigonometry.md',  'trigonometry',  'atlasgreen', 4),
    ('05-complex.md',       'complex',       'atlasred',   5),
]

def slug(s):
    s = s.replace('–', '-').replace('—', '-')
    s = re.sub(r'\$[^$]*\$', lambda m: re.sub(r'\\[a-zA-Z]+|[{}^_\\]', '', m.group()), s)
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()
    return s

def pandoc(md):
    r = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'latex',
                        '--top-level-division=chapter', '--columns=82'],
                       input=md, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    if r.stderr.strip():
        print(r.stderr, file=sys.stderr)
    return r.stdout

def brace_arg(s, i):
    """s[i] == '{'; return (content, index after closing brace)."""
    assert s[i] == '{', s[i:i+40]
    depth = 0
    for j in range(i, len(s)):
        c = s[j]
        if c == '\\':
            continue
        if c == '{' and s[j-1] != '\\':
            depth += 1
        elif c == '}' and s[j-1] != '\\':
            depth -= 1
            if depth == 0:
                return s[i+1:j], j+1
    raise ValueError('unbalanced')

# ---------------------------------------------------------------- answers

def split_answers(par, expected=None):
    """'**Name.** (1) a. (2) b.' -> (name, [(1,'a.'),(2,'b.')])"""
    m = re.match(r'\*\*(.+?)\.\*\*\s*', par, re.S)
    name, body = m.group(1), par[m.end():]
    entries, pos, k = [], 0, 1
    starts = []
    while True:
        pat = re.compile(r'(?:^|(?<=\s))\(%d\)\s' % k)
        mm = pat.search(body, pos)
        if not mm:
            break
        starts.append((k, mm.start(), mm.end()))
        pos, k = mm.end(), k + 1
    for idx, (k, s, e) in enumerate(starts):
        end = starts[idx+1][1] if idx + 1 < len(starts) else len(body)
        entries.append((k, body[e:end].strip()))
    return name, entries

# ---------------------------------------------------------------- post-processing

UNICODE = {'—': '---', '–': '--', '…': '\\ldots{}', '→': '$\\to$', '✓': '\\cmark{}',
           '✗': '\\xmark{}', '×': '$\\times$', '³': '\\textsuperscript{3}',
           '²': '\\textsuperscript{2}'}

def common_cleanup(t):
    t = re.sub(r'\\label\{[^}]*\}', '', t)
    t = t.replace('\\tightlist\n', '')
    t = re.sub(r'\\def\\labelenum[i]+\{[^\n]*\}\n', '', t)
    t = re.sub(r'\n*\\begin\{center\}\\rule\{0\.5\\linewidth\}\{0\.5pt\}\\end\{center\}\n*', '\n\n', t)
    t = re.sub(r'\$\$(.+?)\$\$', lambda m: '\\[' + m.group(1).strip() + '\\]', t, flags=re.S)
    # inline math \( .. \) -> $ .. $
    t = re.sub(r'\\\((.+?)\\\)', lambda m: '$' + m.group(1) + '$', t, flags=re.S)
    for k, v in UNICODE.items():
        t = t.replace(k, v)
    t = t.replace('\\begin{quote}', '\\begin{keyidea}').replace('\\end{quote}', '\\end{keyidea}')
    # compact `\item\n  text` -> `\item text`
    t = re.sub(r'\\item\n\s+', r'\\item ', t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t

def section_title(t, i):
    """t[i:] starts with \\section{...}; return (title_tex, plain_title, end)"""
    j = t.index('{', i)
    title, end = brace_arg(t, j)
    plain = title
    if title.startswith('\\texorpdfstring'):
        a, k = brace_arg(title, len('\\texorpdfstring'))
        b, _ = brace_arg(title, k)
        plain = b
    return title, plain, end

def convert_chapter(fname, outname, colour, emblem):
    md = open(os.path.join(ROOT, fname)).read()
    head, _, ans_md = md.partition('\n## Answers to Isomorphs\n')
    # ---- answers
    answers = {}
    for par in re.split(r'\n\s*\n', ans_md.strip()):
        par = par.strip()
        if not par:
            continue
        name, entries = split_answers(par)
        answers[name] = entries
    # ---- body through pandoc
    head = re.sub(r"\A\s*\\newpage\s*", "", head)
    body = pandoc(head)
    body = common_cleanup(body)

    # chapter heading + lead line
    m = re.match(r'\s*\\chapter\{(.+?)\}\n\n(.+?)\n\n', body, re.S)
    ch_title, lead = m.group(1), m.group(2).replace('\n', ' ')
    rest = body[m.end():]
    out = [f'% !TEX root = ../main.tex\n',
           f'\\chaptertheme{{{colour}}}{{{emblem}}}\n',
           f'\\chapter{{{ch_title}}}\\label{{ch:{outname}}}\n',
           f'\\chapterlead{{{lead}}}\n\n']

    # sections
    pieces = re.split(r'(?=\\section\{)', rest)
    md_heads = re.findall(r'^## (.+)$', head, re.M)
    assert len(md_heads) == len(pieces) - 1, (len(md_heads), len(pieces))
    intro = pieces[0]
    out.append(intro.strip() + '\n\n')
    seen = []
    for p, plain in zip(pieces[1:], md_heads):
        title, _, end = section_title(p, 0)
        title = re.sub(r'\s*\n\s*', ' ', title)
        content = p[end:]
        if plain == 'Foundations':
            out.append('\\foundations\n' + content.rstrip() + '\n\n')
            continue
        if plain.startswith('Beyond the AMC'):
            sub = re.sub(r'^Beyond the AMC:\s*', '', title)
            out.append(f'\\beyondtheamc{{{sub}}}\n' + content.rstrip() + '\n\n')
            continue
        key = slug(plain)
        plain = plain.strip()
        seen.append((key, plain))
        # confusable paragraph (may have been swallowed into the last list item)
        mc = re.search(r'\\textbf\{Confusable with\.\}\s*', content)
        assert mc, plain
        conf = content[mc.end():]
        if '\\end{enumerate}' in conf:
            conf, tail = conf.split('\\end{enumerate}', 1)
            content = content[:mc.start()].rstrip() + '\n\\end{enumerate}' + tail
        else:
            content = content[:mc.start()]
        conf = re.sub(r'\n[ \t]+', '\n', conf.strip())
        # isomorphs list
        mi = re.search(r'\\subsection\{Isomorphs\}\s*\\begin\{enumerate\}(.*?)\\end\{enumerate\}', content, re.S)
        assert mi, plain
        items = mi.group(1)
        n_items = len(re.findall(r'^\\item\b', items, re.M))
        assert '\\begin{enumerate}' not in items, plain
        content = (content[:mi.start()] + '\\subsection{Isomorphs}\n\\begin{isomorphs}' +
                   items.rstrip() + '\n\\end{isomorphs}' + content[mi.end():])
        content = content.rstrip() + '\n\n\\begin{confusable}\n' + conf + '\n\\end{confusable}\n'
        # match answers
        ent = answers.get(plain)
        if ent is None:
            sys.exit(f'no answers for {plain!r}; have {list(answers)}')
        if len(ent) != n_items:
            print(f'WARNING {plain}: {n_items} isomorphs, {len(ent)} answers', file=sys.stderr)
        out.append(f'\\archetype{{{key}}}{{{title}}}\n' + content.lstrip('\n'))
        out.append('\n')
    missing = set(answers) - {p for _, p in seen}
    if missing:
        sys.exit(f'answers without archetype: {missing}')

    # ---- answer key: one pandoc run over a marker-tagged markdown document
    amd = []
    for key, plain in seen:
        amd.append(f'ZZSET{key}ZZ\n')
        for k, txt in answers[plain]:
            amd.append(f'ZZANS{k}ZZ {txt}\n')
    atex = common_cleanup(pandoc('\n'.join(amd)))
    atex = re.sub(r'ZZSET(.+?)ZZ\n*', lambda m: ('\\end{answerset}\n\n' if m.start() else '') +
                  f'\\begin{{answerset}}{{{m.group(1)}}}\n', atex)
    atex = re.sub(r'ZZANS(\d+)ZZ\s*', r'\\ans{\1} ', atex)
    atex = re.sub(r'\n\n(?=\\ans\{)', '\n', atex)
    atex = atex.rstrip() + '\n\\end{answerset}\n'
    out.append('\\begin{answerkey}\n\n' + atex + '\n\\end{answerkey}\n')

    text = ''.join(out)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = text.replace('\\textbackslash mathbb\\{C\\}', 'C')
    path = os.path.join(OUT, 'chapters', outname + '.tex')
    open(path, 'w').write(text)
    tot = sum(len(v) for v in answers.values())
    print(f'{outname:15} {len(seen):3} archetypes {tot:5} answers -> {os.path.relpath(path, ROOT)}')

def convert_front():
    md = open(os.path.join(ROOT, '00-front.md')).read()
    md = re.sub(r'\A---\n.*?\n---\n', '', md, flags=re.S)
    t = common_cleanup(pandoc(md))
    t = re.sub(r'\\chapter\*\{(.+?)\}\s*\\addcontentsline\{toc\}\{chapter\}\{.+?\}',
               r'\\frontchapter{\1}', t)
    t = re.sub(r'\\section\*\{(.+?)\}\s*\\addcontentsline\{toc\}\{section\}\{.+?\}',
               r'\\section*{\1}', t)
    t = re.sub(r'\n\\newpage\s*\Z', '\n', t)
    path = os.path.join(OUT, 'frontmatter', 'howto.tex')
    open(path, 'w').write('% !TEX root = ../main.tex\n' + t)
    print('front matter ->', os.path.relpath(path, ROOT))

if __name__ == '__main__':
    os.makedirs(os.path.join(OUT, 'chapters'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'frontmatter'), exist_ok=True)
    convert_front()
    for c in CHAPTERS:
        convert_chapter(*c)
