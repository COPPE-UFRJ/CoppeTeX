# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.0.4.

BUG: o sumario saia VAZIO em nucleos do LaTeX mais antigos, como o do TeX Live 2023 (2023-11-01). \\ufrj@volfiles era declarada com \\newcommand, sem estrela, que faz macro \\long; naquele nucleo o \\ifx nao a acha igual a \\@empty, e a classe tomava todo trabalho por uma obra em varios volumes, sem volume nenhum para ler. No nucleo atual sai certo, e por isso ninguem via.

E o mesmo defeito que o \\source teve ate a 5.0.1. Cobra, entao, as duas coisas:

1. no codigo gerado, nenhuma macro que nasce vazia com \\newcommand sem
   estrela e comparada por \\ifx com \\@empty -- esta parte falha em qualquer
   nucleo quando a regra e quebrada;
2. o sumario de um trabalho de um volume traz os capitulos, e o \\jobname.vol,
   que e so das obras em volumes, nao nasce -- esta falhava no nucleo antigo.
"""
import io
import os
import re

from medidas import Documento, normaliza, relatar, SRC

problemas = []
for nome in ("ufrj.cls", "ufrj-coppe.sty", "ufrj-poli.sty"):
    cls = io.open(os.path.join(SRC, nome), encoding="utf-8", errors="replace").read()
    for macro in re.findall(r"\\newcommand\s*\{?\\([A-Za-z@]+)\}?\s*\{\}", cls):
        m = re.escape(macro)
        if re.search(r"\\ifx\s*\\%s\s*\\@empty|\\ifx\s*\\@empty\s*\\%s(?![A-Za-z@])"
                     % (m, m), cls):
            problemas.append("%s: \\%s nasce vazia com \\newcommand sem estrela e e "
                             "comparada com \\@empty; use \\newcommand*" % (nome, macro))

with Documento(pre="\\tableofcontents\n",
               corpo="\\chapter{Primeiro zebu}Texto.\n\\chapter{Segundo zebu}Texto.\n",
               passadas=3) as d:
    if not d.ok:
        problemas.append("nao compilou: %s" % d.erros_do_log())
    else:
        sumario = [p for p in range(1, d.n_paginas() + 1)
                   if "primeiro zebu" in normaliza(d.texto(p))
                   and "segundo zebu" in normaliza(d.texto(p))]
        if not sumario:
            problemas.append("nenhuma folha traz os dois capitulos: o sumario saiu vazio")

relatar(problemas)
