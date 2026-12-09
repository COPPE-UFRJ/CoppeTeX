# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.1 (branch ideando).

BUG: (recurso novo, sem defeito anterior) \\fonteautor, \\fonteadaptada, \\nota, tabelaibge e o alinhamento unico das ilustracoes, sem mexer no \\source.

Cobra:

1. \\fonteautor escreve "Fonte: Elaboracao propria."; com
   ilustracoes/fonteautor={Elaborado pelo autor.}, esse texto;
2. \\fonteadaptada[p.~3]{a} escreve "Fonte: Adaptado de Silva (2020, p. 3).";
3. \\nota{...} escreve "Nota: ..." DEPOIS da fonte, no mesmo corpo dela;
4. \\source continua o mesmo;
5. tabelaibge compila e mostra o conteudo;
6. ilustracoes/alinhamento=centro centraliza uma figura sem \\centering.
"""
from medidas import Documento, relatar, normaliza

BIB = r"""@book{a, author={Silva, Ana}, title={Livro}, publisher={Ed}, location={Rio}, year={2020}}"""
CORPO = r"""\chapter{Um}
\begin{figure}[h]\caption{Primeira}\rule{2cm}{1cm}\fonteautor\nota{Valores medios.}\end{figure}
\begin{figure}[h]\caption{Segunda}\rule{2cm}{1cm}\fonteadaptada[p.~3]{a}\end{figure}
\begin{figure}[h]\caption{Terceira}\rule{2cm}{1cm}\source{Outra fonte.}\end{figure}
\begin{table}[h]\caption{Quarta}\begin{tabelaibge}{lr}Item & Valor\\ \ibgemeio Aa & 1\\\end{tabelaibge}\end{table}
"""
problemas = []


def doc(setup=""):
    return Documento(pacotes=(r"\ufrjsetup{%s}" % setup) if setup else "",
                     corpo=CORPO, bib=BIB)


def regua_esq(d):
    pg = d.pagina_com("Primeira")
    fr = [f for f in d.fragmentos(pg) if "Primeira" in f.texto]
    return fr[0].esq if fr else None


with doc() as d:
    if not d.ok:
        relatar(["nao compilou: %s" % d.erros_do_log()])
    t = normaliza(d.texto())
    for trecho in ("Fonte: Elaboracao propria.", "Nota: Valores medios.",
                   "Fonte: Adaptado de Silva (2020, p. 3).", "Fonte: Outra fonte.",
                   "Item", "Valor", "Aa"):
        if normaliza(trecho) not in t:
            problemas.append("[padrao] faltou %r" % trecho)
    if t.find("fonte: elaboracao") > t.find("nota: valores"):
        problemas.append("a nota deveria vir depois da fonte")
    pg = d.pagina_com("Valores medios")
    fonte = [f for f in d.fragmentos(pg) if "Elabora" in f.texto]
    nota = [f for f in d.fragmentos(pg) if "Valores" in f.texto]
    if fonte and nota and abs(fonte[0].corpo - nota[0].corpo) > 0.3:
        problemas.append("a nota deveria ter o corpo da fonte: %s x %s"
                         % (fonte[0].corpo, nota[0].corpo))

with doc("ilustracoes/fonteautor={Elaborado pelo autor.}, ilustracoes/alinhamento=centro") as d:
    if not d.ok:
        relatar(["[chaves] nao compilou: %s" % d.erros_do_log()])
    if "fonte: elaborado pelo autor." not in normaliza(d.texto()):
        problemas.append("[ilustracoes/fonteautor] o texto deveria mudar")

relatar(problemas)
