# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.0.1.

BUG: (pedido da COPPE, 2026-12-08, sem defeito anterior) o trabalho da COPPE nao trazia o aviso do Registro sobre a folha da Coleta CAPES; agora traz, e semaviso o tira.

PEDIDO DA COPPE (2026-12-08): o trabalho termina com uma folha que reproduz o
aviso do Registro -- a Folha Adicional da Coleta CAPES esta na pagina do
Registro e e preenchida pela Coordenacao do Programa. Sai por padrao no estilo
ufrj-coppe; semaviso ou nowarning, no estilo ou na classe, a tiram, e aviso a
devolve (vale a ultima). Os exames nao recebem o aviso, e a classe sem o
estilo da COPPE nao o conhece.

Cobra:

1. padrao: a ultima folha traz o aviso e o endereco do Registro;
2. \\usepackage[semaviso]{ufrj-coppe}, \\usepackage[nowarning]{ufrj-coppe} e
   \\documentclass[dsc,semaviso]{ufrj}: nenhuma folha traz o aviso;
3. \\usepackage[semaviso,aviso]{ufrj-coppe}: o aviso volta;
4. com folhaadicionalnofim, a folha adicional vem ANTES do aviso, e o aviso e
   a ultima;
5. dscexam: sem aviso.
"""
from medidas import Documento, PREAMBULO_PADRAO, normaliza, relatar

AVISO = "Folha Adicional com informações para a Coleta Capes"
URL = "registro.daac.coppe.ufrj.br"
FICHA = "Espaço reservado à ficha catalográfica"
CORPO = r"\chapter{Um}Texto."
problemas = []


def doc(classe="dsc", estilo=""):
    tex = (r"\documentclass[%s]{ufrj}" % classe + "\n"
           + (r"\usepackage[%s]{ufrj-coppe}" % estilo if estilo
              else r"\usepackage{ufrj-coppe}") + "\n"
           + PREAMBULO_PADRAO
           + "\\begin{document}\n\\maketitle\n\\frontmatter\n\\mainmatter\n"
           + CORPO + "\n\\end{document}\n")
    return Documento(tex=tex)


def avisos(classe="dsc", estilo=""):
    with doc(classe, estilo) as d:
        if not d.ok:
            problemas.append("[%s|%s] nao compilou: %s"
                             % (classe, estilo, d.erros_do_log()))
            return None, None, None
        return d.paginas_com(AVISO), d.n_paginas(), d


with doc() as d:
    if not d.ok:
        relatar(["nao compilou: %s" % d.erros_do_log()])
    n = d.n_paginas()
    pgs = d.paginas_com(AVISO)
    if pgs != [n]:
        problemas.append("o aviso deveria estar so na ultima folha (%d); esta em %s"
                         % (n, pgs))
    elif URL not in d.texto(n).replace("\r", "").replace("\n", "").replace(" ", ""):
        problemas.append("a folha do aviso nao traz o endereco do Registro")

for classe, estilo in (("dsc", "semaviso"), ("dsc", "nowarning"),
                       ("dsc,semaviso", ""), ("dscexam", "")):
    pgs, n, _ = avisos(classe, estilo)
    if pgs:
        problemas.append("[%s|%s] nao deveria haver aviso; esta em %s"
                         % (classe, estilo, pgs))

pgs, n, _ = avisos("dsc", "semaviso,aviso")
if pgs is not None and pgs != [n]:
    problemas.append("[semaviso,aviso] o aviso deveria voltar a ultima folha (%d); "
                     "esta em %s" % (n, pgs))

with doc("dsc,folhaadicionalnofim") as d:
    if d.ok:
        n = d.n_paginas()
        ficha, aviso = d.paginas_com(FICHA), d.paginas_com(AVISO)
        if ficha != [n - 1] or aviso != [n]:
            problemas.append("[folhaadicionalnofim] esperava a ficha na folha %d e o "
                             "aviso na %d; ficha em %s, aviso em %s"
                             % (n - 1, n, ficha, aviso))
    else:
        problemas.append("[folhaadicionalnofim] nao compilou: %s" % d.erros_do_log())

relatar(problemas)
