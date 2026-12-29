# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.0.4, reforcado na 5.1.1 (#182).

BUG: o sumario saia VAZIO nos nucleos do LaTeX anteriores a 2025-11-01, como os do TeX Live 2023, do 2024 e do 2025 sem as ultimas atualizacoes. \\ufrj@volfiles era declarada com \\newcommand, sem estrela, que naqueles nucleos faz macro \\long mesmo sem argumentos; o \\ifx nao a acha igual a \\@empty, e a classe tomava todo trabalho por uma obra em varios volumes, sem volume nenhum para ler. No nucleo atual sai certo, e por isso ninguem via.

E o mesmo defeito que o \\source teve ate a 5.0.1. Cobra tres coisas:

1. no codigo gerado, TODA macro que nasce vazia leva a estrela, comparada ou
   nao com \\@empty -- a comparacao pode chegar depois, noutra parte do arquivo;
2. a lista de volumes e testada pelo conteudo (\\ifdefempty), e nunca por \\ifx;
3. o sumario de um trabalho de um volume traz os capitulos, e o \\jobname.vol,
   que e so das obras em volumes, nao nasce. O documento e compilado duas vezes:
   como e, e com \\ufrj@volfiles feita \\long a forca, que e o que o nucleo antigo
   fazia. A segunda falha em QUALQUER nucleo quando o teste volta a ser o \\ifx.
"""
import io
import os
import re

from medidas import Documento, PREAMBULO_PADRAO, normaliza, relatar, SRC

problemas = []
for nome in ("ufrj.cls", "ufrj-coppe.sty", "ufrj-poli.sty"):
    cls = io.open(os.path.join(SRC, nome), encoding="utf-8", errors="replace").read()
    for macro in re.findall(r"\\newcommand\s*\{?\\([A-Za-z@]+)\}?\s*\{\}", cls):
        problemas.append("%s: \\%s nasce vazia com \\newcommand sem estrela; use "
                         "\\newcommand*" % (nome, macro))
    if re.search(r"\\ifx\s*(\\ufrj@volfiles|\\@empty\s*\\ufrj@volfiles)(?![A-Za-z@])", cls):
        problemas.append("%s: \\ufrj@volfiles comparada por \\ifx; use \\ifdefempty, que "
                         "olha so o conteudo" % nome)

LONGA = "\n\\makeatletter\\long\\def\\ufrj@volfiles{}\\makeatother\n"
for caso, preambulo in (("como e", PREAMBULO_PADRAO),
                        ("com a lista de volumes \\long", PREAMBULO_PADRAO + LONGA)):
    with Documento(preambulo=preambulo, pre="\\tableofcontents\n",
                   corpo="\\chapter{Primeiro zebu}Texto.\n\\chapter{Segundo zebu}Texto.\n",
                   passadas=3) as d:
        if not d.ok:
            problemas.append("%s: nao compilou: %s" % (caso, d.erros_do_log()))
            continue
        sumario = [p for p in range(1, d.n_paginas() + 1)
                   if "primeiro zebu" in normaliza(d.texto(p))
                   and "segundo zebu" in normaliza(d.texto(p))]
        if not sumario:
            problemas.append("%s: nenhuma folha traz os dois capitulos: o sumario saiu "
                             "vazio" % caso)
        if os.path.exists(os.path.join(d.pasta, d.nome + ".vol")):
            problemas.append("%s: nasceu o %s.vol, que e so das obras em volumes"
                             % (caso, d.nome))

relatar(problemas)
