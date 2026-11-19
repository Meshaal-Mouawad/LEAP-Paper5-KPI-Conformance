# Build the retrospective manuscript

Run `pdflatex -interaction=nonstopmode -halt-on-error main.tex` twice from this directory. If a full BibTeX distribution is installed, `latexmk -pdf main.tex` can regenerate the bibliography from `references.bib`; an updated `main.bbl` is supplied for environments without BibTeX. The source uses standard LaTeX packages and includes four original/evidence-grounded vector figure PDFs.

The source archive does not distribute typeface files. Figure 4 may be re-plotted from `reference_counts.json` and `build_reference_figure.py` with system fonts. The PDF master is the approved source for the manuscript.

C14 is preserved separately as the original completed-task baseline. This C15 revision changes only first-use project attribution, source terminology, author disclosure grammar, and the short citation venue label. All recorded scientific quantities and figures remain unchanged.
