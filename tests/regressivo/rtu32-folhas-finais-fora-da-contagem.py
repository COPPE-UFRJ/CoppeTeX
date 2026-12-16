# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.0.4.

BUG: as folhas que a classe poe depois da ultima pagina do autor -- a folha adicional, com folhaadicionalnofim, e a folha final da unidade, que na COPPE e o aviso do Registro -- nao tem folio e nao deviam contar, mas o contador de paginas nao voltava depois delas. O total de folhas (LastPage), que a ficha de rascunho imprime, saia com uma folha a mais para cada uma.

Cobra que o total seja o mesmo, e igual a ultima folha numerada, sem folha
final nenhuma, com o aviso, com a folha adicional no fim e com as duas; que as
folhas finais continuem saindo, sem folio; e que a ficha de rascunho imprima
esse total.
"""
import re

from medidas import Documento, normaliza, relatar

problemas = []
CORPO = ("\\chapter{Um}Total:\\pageref{LastPage}.\\semusodeia\n"
         "\\chapter{Dois}\\label{fim}Ultima:\\pageref{fim}.\n")

for opcoes, extras in (("semaviso", 0), ("aviso", 1),
                       ("semaviso,folhaadicionalnofim", 1),
                       ("aviso,folhaadicionalnofim", 2)):
    with Documento(opcoes="dsc,rascunhoficha," + opcoes, corpo=CORPO, passadas=2) as d:
        if not d.ok:
            problemas.append("[%s] nao compilou: %s" % (opcoes, d.erros_do_log()))
            continue
        folhas = [normaliza(d.texto(p)) for p in range(1, d.n_paginas() + 1)]
        tudo = " ".join(folhas).replace(" ", "")
        total = re.search(r"total:(\d+)", tudo)
        ultima = re.search(r"ultima:(\d+)", tudo)
        if not total or not ultima:
            problemas.append("[%s] nao achei o total ou a ultima folha" % opcoes)
            continue
        if total.group(1) != ultima.group(1):
            problemas.append("[%s] o total de folhas e %s, e a ultima numerada e %s"
                             % (opcoes, total.group(1), ultima.group(1)))
        ficha = re.search(r"([ivxlc]+),(\d+)p\.", tudo)
        if not ficha:
            problemas.append("[%s] nao achei o total na ficha de rascunho" % opcoes)
        elif ficha.group(2) != ultima.group(1):
            problemas.append("[%s] a ficha diz %s folhas, e a ultima numerada e %s"
                             % (opcoes, ficha.group(2), ultima.group(1)))
        depois = folhas[[i for i, f in enumerate(folhas)
                         if "ultima:" in f.replace(" ", "")][0] + 1:]
        if len(depois) != extras:
            problemas.append("[%s] esperava %d folha(s) final(is); sairam %d"
                             % (opcoes, extras, len(depois)))
        for f in depois:
            if re.match(r"\d+\s", f):
                problemas.append("[%s] folha final com folio: %r" % (opcoes, f[:40]))

relatar(problemas)
