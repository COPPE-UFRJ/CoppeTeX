# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.1 (branch ideando).

BUG: (recurso novo, sem defeito anterior) o sumario grafa as secoes como o corpo (Manual 2.6) e cada aspecto -- negrito, italico, caixa, familia -- se desliga a parte pelo \\ufrjsetup, com aviso.

Compoe as linhas do sumario chamando o \\l@chapter, o \\l@section... direto
(o que o \\tableofcontents faz com o .toc), para nao depender do .toc:

1. padrao: o capitulo em negrito e caixa alta, a secao em caixa alta sem
   negrito, a subsubsecao em negrito e italico; nenhum aviso de sumario;
2. sumario/negrito=nao: o capitulo sem negrito, ainda em caixa alta;
3. sumario/caixa=nao: o capitulo como foi escrito ("Um capitulo");
4. sumario/italico=nao: a subsubsecao sem italico, ainda em negrito;
5. sumario/familia=nao, com fonte/titulos=lmodern: o sumario na familia do
   texto (sem serifa), o titulo no corpo continua com serifa;
6. qualquer `nao' gera o aviso que lembra a 2.6 do Manual.
"""
from medidas import Documento, relatar

LINHAS = (r"\makeatletter"
          r"\l@chapter{\numberline{1}Um capitulo}{3}"
          r"\l@section{\numberline{1.1}Uma secao}{4}"
          r"\l@subsubsection{\numberline{1.1.1.1}Uma subsub}{6}"
          r"\makeatother")
problemas = []


def doc(setup):
    return Documento(pacotes=r"\ufrjsetup{%s}" % setup, corpo=LINHAS)


def frag(d, alvo):
    pg = d.pagina_com(alvo)
    fr = [f for f in d.fragmentos(pg) if alvo in f.texto] if pg else []
    return fr[0] if fr else None


with doc("subsubsecao/destaque=negritoitalico") as d:
    if not d.ok:
        relatar(["[padrao] nao compilou: %s" % d.erros_do_log()])
    c, s, u = frag(d, "UM CAPITULO"), frag(d, "UMA SECAO"), frag(d, "Uma subsub")
    if not c or not c.negrito:
        problemas.append("[padrao] o capitulo no sumario deveria sair em negrito e caixa alta")
    if not s or s.negrito:
        problemas.append("[padrao] a secao no sumario deveria sair em caixa alta, sem negrito")
    if not u or not (u.negrito and u.italico):
        problemas.append("[padrao] a subsubsecao deveria sair em negrito e italico")
    if "nao grafa as secoes" in d.log:
        problemas.append("[padrao] nao deveria haver aviso de sumario")

with doc("subsubsecao/destaque=negritoitalico, sumario/negrito=nao, sumario/italico=nao") as d:
    if not d.ok:
        relatar(["[negrito/italico] nao compilou: %s" % d.erros_do_log()])
    c, u = frag(d, "UM CAPITULO"), frag(d, "Uma subsub")
    if not c or c.negrito:
        problemas.append("[sumario/negrito=nao] o capitulo deveria sair sem negrito e em caixa alta")
    if not u or u.italico:
        problemas.append("[sumario/italico=nao] a subsubsecao deveria sair sem italico")
    if "nao grafa as secoes" not in d.log:
        problemas.append("[sumario/negrito=nao] faltou o aviso da 2.6")

with doc("sumario/caixa=nao") as d:
    if not d.ok:
        relatar(["[caixa] nao compilou: %s" % d.erros_do_log()])
    if frag(d, "Um capitulo") is None or frag(d, "UM CAPITULO") is not None:
        problemas.append("[sumario/caixa=nao] o capitulo deveria sair como foi escrito")

with doc("fonte/titulos=lmodern, sumario/familia=nao") as d:
    if not d.ok:
        relatar(["[familia] nao compilou: %s" % d.erros_do_log()])
    c = frag(d, "UM CAPITULO")
    if not c or "Sans" not in c.fonte:
        problemas.append("[sumario/familia=nao] o sumario deveria sair na familia do texto: %r"
                         % (c.fonte if c else None))

relatar(problemas)
