# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.1.

BUG: \\hologo{LaTeX} num titulo de capitulo ou de secao parava a compilacao no TeX Live 2023: "Unknown logo `LATEX'". O titulo vai em caixa alta, e o \\MakeUppercase daquele nucleo punha em caixa alta tambem o NOME do logotipo. No nucleo atual sai certo, e por isso ninguem via (o coppe-max-exemplo tem tres titulos assim).

Cobra que o documento compile sem erro e que o logotipo saia no corpo e no
sumario, com o resto do titulo em caixa alta.
"""
from medidas import Documento, compacta, relatar

problemas = []
with Documento(pacotes="\\usepackage{hologo}\n", pre="\\tableofcontents\n",
               corpo="\\chapter{Truques de \\hologo{LaTeX}}Texto.\n"
                     "\\section{Por que o \\hologo{pdfLaTeX}}Texto.\n",
               passadas=3) as d:
    if not d.ok:
        problemas.append("nao compilou: %s" % d.erros_do_log())
    else:
        tudo = [compacta(d.texto(p)) for p in range(1, d.n_paginas() + 1)]
        for titulo in ("TRUQUES DE LATEX", "POR QUE O PDFLATEX"):
            n = len([t for t in tudo if titulo in t.upper()
                     and titulo.rsplit(" ", 1)[0] in t])
            if n < 2:
                problemas.append("%r saiu em %d folha(s); esperava o sumario e o "
                                 "corpo" % (titulo, n))

relatar(problemas)
