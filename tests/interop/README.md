# coop-writing interoperability regression

Tracks [coop-writing issue #71](https://github.com/xexeo/coop-writing/issues/71).
This opt-in test changes no class or distribution source. It is outside the normal smoke-test glob so an external package is not required for ordinary CoppeTeX tests.

Generate the class and unit style using the normal CoppeTeX build, then make the generated class, logos and coop-writing v1.9 source available on TEXINPUTS (or copy them to an isolated test directory). Use the upstream package, not an outdated installed copy.

Run each mode in a separate job, with at least two LaTeX passes (and biber if required by the class):

```powershell
pdflatex -halt-on-error -jobname=cw-editing '\def\CWTestMode{editing}\input{test_coop_writing.tex}'
pdflatex -halt-on-error -jobname=cw-publish '\def\CWTestMode{publish}\input{test_coop_writing.tex}'
pdflatex -halt-on-error -jobname=cw-submit '\def\CWTestMode{submit}\input{test_coop_writing.tex}'
```

Repeat using lualatex. Check the log for errors, verify the institutional contents and illustration lists visually against a control without coop-writing, and check PDF/A with veraPDF. Editing mode must show the three editorial lists; publication and submission modes must suppress them. The fixture asserts that loading the package does not replace institutional list commands or entry formatters. PDF appearance and conformance still require actual compilation and inspection.
