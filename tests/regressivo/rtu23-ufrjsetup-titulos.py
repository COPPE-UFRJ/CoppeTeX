# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.1 (branch ideando).

BUG: (recurso novo, sem defeito anterior) \\ufrjsetup muda a forma e o destaque dos titulos, a remissao e a fonte menor, e recusa o que nao conhece.

Cobra:

1. capitulo/forma=numeroacima: o indicativo do capitulo e o titulo saem em
   linhas diferentes (no padrao, na mesma);
2. secao/destaque=negrito: o titulo da secao sai em negrito (no padrao, nao);
3. subsecao/destaque=italico: o titulo da subsecao sai em italico e sem negrito;
4. remissao=secao: o \\autoref de um capitulo escreve "Secao";
5. fonte/menor=11pt: a nota de rodape sai maior que no padrao;
6. um valor invalido vira aviso no .log e o documento compila;
7. uma chave desconhecida e erro;
8. capitulo e secao com o mesmo destaque: aviso de gradacao.
"""
from medidas import Documento, relatar, normaliza

problemas = []
CORPO = (r"\chapter{Zeugma}\label{cap:um}\section{Alfasec}"
         r"\subsection{Betasub}Ver \autoref{cap:um}.\footnote{Nota de prova.}")


def doc(setup):
    return Documento(pacotes=r"\ufrjsetup{%s}" % setup if setup else "",
                     corpo=CORPO)


def pagina_do_capitulo(d):
    return d.pagina_com("ZEUGMA")


def frag(d, pg, alvo):
    return [f for f in d.fragmentos(pg) if alvo in f.texto]


with doc("") as d0, doc("capitulo/forma=numeroacima") as d1:
    for nome, d in (("padrao", d0), ("numeroacima", d1)):
        if not d.ok:
            relatar(["[%s] nao compilou: %s" % (nome, d.erros_do_log())])
    p0, p1 = pagina_do_capitulo(d0), pagina_do_capitulo(d1)
    l0 = [l for l in d0.texto(p0).splitlines() if "ZEUGMA" in l]
    l1 = [l for l in d1.texto(p1).splitlines() if "ZEUGMA" in l]
    if not l0 or not l0[0].strip().startswith("1"):
        problemas.append("[padrao] indicativo e titulo deveriam estar na mesma linha: %r" % l0)
    if not l1 or l1[0].strip().startswith("1"):
        problemas.append("[numeroacima] o titulo nao deveria trazer o indicativo na linha: %r" % l1)
    # destaque padrao da secao: sem negrito
    s0 = frag(d0, p0, "ALFASEC")
    if s0 and s0[0].negrito:
        problemas.append("[padrao] a secao nao deveria sair em negrito")
    # fonte menor padrao
    n0 = frag(d0, p0, "Nota de prova")
    c0 = n0[0].corpo if n0 else None

with doc("secao/destaque=negrito, subsecao/destaque=italico, remissao=secao, fonte/menor=11pt") as d:
    if not d.ok:
        relatar(["[destaques] nao compilou: %s" % d.erros_do_log()])
    p = pagina_do_capitulo(d)
    s = frag(d, p, "ALFASEC")
    if not s or not s[0].negrito:
        problemas.append("[secao/destaque=negrito] a secao deveria sair em negrito")
    b = frag(d, p, "Betasub")
    if not b or not b[0].italico or b[0].negrito:
        problemas.append("[subsecao/destaque=italico] a subsecao deveria sair em italico, sem negrito: %r" % b)
    if "secao 1" not in normaliza(d.texto(p)):
        problemas.append("[remissao=secao] o \\autoref do capitulo deveria escrever 'Secao 1'")
    n = frag(d, p, "Nota de prova")
    if c0 is None or not n or not n[0].corpo > c0 + 0.5:
        problemas.append("[fonte/menor=11pt] a nota deveria crescer: padrao %s, agora %s"
                         % (c0, n[0].corpo if n else None))
    if "mesmo destaque" not in d.log:
        problemas.append("capitulo e secao em negrito deveriam gerar o aviso de gradacao")

with doc("capitulo/forma=redondo") as d:
    if not d.ok:
        problemas.append("[valor invalido] deveria compilar com aviso: %s" % d.erros_do_log())
    elif "invalido para a chave" not in d.log:
        problemas.append("[valor invalido] faltou o aviso no .log")

with doc("capitulo/cor=azul") as d:
    if not any("desconhecida" in l or "is unknown" in l
               for l in d.log.splitlines()):
        problemas.append("[chave desconhecida] deveria ser erro")

relatar(problemas)
