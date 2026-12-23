"""Build the supplementary PDF from its Markdown sources; no scientific evaluation.

Requires Pandoc and a locally installed Tectonic. Paths may be given explicitly.
Cached TeX resources are used unless --allow-downloads is supplied for initial
setup. Intermediate files stay in a temporary folder.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

PREAMBLE = r'''\documentclass[10pt,a4paper]{article}
\usepackage[OT1]{fontenc}
\renewcommand{\rmdefault}{cmr}\renewcommand{\sfdefault}{cmss}\renewcommand{\ttdefault}{cmtt}
\usepackage[margin=20mm]{geometry}
\usepackage{amsmath,amssymb,graphicx,longtable,booktabs,array,calc,etoolbox}
\usepackage{float,needspace}
\usepackage[colorlinks=true,linkcolor=blue,urlcolor=blue]{hyperref}
\setcounter{secnumdepth}{-1}
\renewcommand{\thefigure}{S\arabic{figure}}
\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.12}
\AtBeginEnvironment{longtable}{\small}
\setlength{\emergencystretch}{3em}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\providecommand{\pandocbounded}[1]{#1}
\hypersetup{pdftitle={Vehicles: Supplementary material},pdfauthor={Santiago Tejada-Orozco, Mario Soto-Ramos, Angel A. Juan, Elena Perez-Bernabeu}}
\begin{document}
\begin{center}
{\Large\bfseries Integrating Road Safety into Last-Mile Distribution Planning:\\[4pt]
A Multi-Objective Optimization Approach Using Open Data from Barcelona}\par\medskip
{\large Supplementary material}\par\medskip
Santiago Tejada-Orozco, Mario Soto-Ramos, Angel A. Juan and Elena Perez-Bernabeu
\end{center}
\tableofcontents\clearpage
'''


def compile_sources(root, pandoc):
    chunks = []
    for path in sorted((root / 'docs').glob('S[0-9][0-9]-*.md')):
        text = path.read_text(encoding='utf-8')
        number = int(path.name[1:3])
        text = re.sub(r'^(# S\d+\.[^\n]*)', rf'\1 {{#supp:S{number}}}', text, count=1)
        # Render the two existing figures from their vector originals.
        def figure(m):
            block = m.group(0)
            image = re.search(r'<img src="([^"]+)"', block).group(1)
            caption = re.search(r'<figcaption>(.*?)</figcaption>', block, re.S).group(1)
            caption = re.sub(r'^Figure S\d+\.\s*', '', caption)
            ident = re.search(r'id="([^"]+)"', block).group(1)
            return f'\n![{caption}]({image.replace(".png", ".pdf")}){{#{ident} width=95%}}\n'
        text = re.sub(r'<figure\b.*?</figure>', figure, text, flags=re.S)
        # Place table titles before their data, reserving room for compact tables.
        def table_title(m):
            block, caption = m.group(1), m.group(2)
            rows = len(block.strip().splitlines()) - 2
            reserve = 2 * rows + 12 if rows <= 14 else 6
            return f'\\Needspace{{{reserve}\\baselineskip}}\n\n{caption}\n\n{block}'
        text = re.sub(r'(?m)(^\|[^\n]*\n(?:^\|[^\n]*\n)+)\n+((?:\*\*)?Table S\d+\.[^\n]*)',
                      table_title, text)
        text = re.sub(r'(?m)(^## [^\n]+\n\n)(?=\|)',
                      lambda m: '\\Needspace{24\\baselineskip}\n\n' + m.group(1), text)
        # Resolve source-relative links for the PDF at repository root.
        def link(m):
            label, dest = m.group(1), m.group(2)
            if re.match(r'^https?://|^#', dest): return m.group(0)
            target = (path.parent / dest).resolve()
            if target.suffix == '.md' and target.parent == (root / 'docs').resolve():
                return f'[{label}](#supp:S{int(target.name[1:3])})'
            return f'[{label}]({target.relative_to(root).as_posix()})'
        text = re.sub(r'(?<!!)\[([^\]]*)\]\(([^)]+)\)', link, text)
        text = text.replace('../figures/', 'figures/')
        # Caption anchors also cover the nine electronic-table descriptions.
        text = re.sub(r'(?m)^(\*\*)?Table S(\d+)\.', lambda m:
                      f'\\hypertarget{{table-s{m.group(2)}}}{{}}\n\n' + m.group(0), text)
        # Flow sections continuously; reserve a full page for the nine-panel figure.
        prefix = '\\clearpage\n\n' if number == 7 else '\\Needspace{6\\baselineskip}\n\n'
        chunks.append(prefix + text)
    result = subprocess.run([pandoc, '--from=markdown+tex_math_dollars+raw_tex+raw_html',
                             '--to=latex', '--wrap=none'], input='\n\n'.join(chunks),
                            capture_output=True, encoding='utf-8', check=True)
    body = result.stdout
    body = body.replace(r'\begin{figure}', r'\begin{figure}[H]')
    # Allow long serialized field/file names to wrap without changing their text.
    def wrap_code(m):
        code = m.group(1)
        code = code.replace(r'\_', r'\_\allowbreak{}')
        code = code.replace('/', r'/\allowbreak{}').replace('.', r'.\allowbreak{}')
        return r'\texttt{' + code + '}'
    body = re.sub(r'\\texttt\{((?:\\.|[^{}])*)\}', wrap_code, body)
    # Preserve Catalan/French place names with portable TeX accent commands.
    for char, tex in {'ó': r"\'{o}", 'í': r"\'{i}", 'á': r"\'{a}",
                      'é': r"\'{e}", 'ú': r"\'{u}", 'ç': r'\c{c}',
                      'à': r'\`{a}', 'è': r'\`{e}', 'ñ': r'\~{n}',
                      'ü': r'\"{u}'}.items():
        body = body.replace(char, tex)
    return '% Generated by reproducibility/build_pdf.py from docs/S01-S11.\n' + PREAMBLE + body + '\n\\end{document}\n'


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--pandoc', default='pandoc')
    parser.add_argument('--tectonic', default='tectonic')
    parser.add_argument('--allow-downloads', action='store_true',
                        help='Allow Tectonic to fetch missing standard TeX resources')
    args = parser.parse_args(); root = args.root.resolve()
    source = compile_sources(root, args.pandoc)
    with tempfile.TemporaryDirectory(prefix='vehicles-supp-') as tmp:
        work = Path(tmp)
        (work/'supplementary.tex').write_text(source, encoding='utf-8', newline='\n')
        (work/'figures').mkdir()
        for figure in (root/'figures').glob('*.pdf'):
            shutil.copyfile(figure, work/'figures'/figure.name)
        run = subprocess.run([args.tectonic, *([] if args.allow_downloads else ['--only-cached']), '--keep-logs', '--outdir', tmp,
                              'supplementary.tex'], cwd=work, capture_output=True,
                             encoding='utf-8', errors='replace')
        print(run.stdout); print(run.stderr)
        if run.returncode: raise SystemExit(run.returncode)
        shutil.copyfile(Path(tmp)/'supplementary.pdf', root/'supplementary.pdf')
    print(root/'supplementary.pdf')


if __name__ == '__main__': main()
