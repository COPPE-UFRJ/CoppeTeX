# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.1 (branch ideando).

BUG: (recurso novo, sem defeito anterior) a errata, as folhas separadoras de apendices e anexos, as referencias por apendice e o arquivo da lombada.

Cobra:

1. errata entre o \\maketitle e o \\frontmatter: folha com "ERRATA", a
   referencia do trabalho e as quatro colunas, ANTES da folha de aprovacao;
2. errata depois do \\frontmatter: erro de ordem;
3. \\folhadeapendices e \\folhadeanexos: uma folha com "APENDICES"/"ANEXOS", e
   a linha no sumario;
4. apendices/referencias=separadas: a obra citada so no apendice sai na lista
   do apendice e NAO na geral;
5. \\lombada[3cm]: o arquivo <nome>-lombada.tex sai com o titulo e o ano.

O item 3 so confere o sumario quando ele sai com alguma linha: no TeX Live 2023
do container de desenvolvimento nem a 5.0.2 escreve o .toc (o r04 falha la
pelo mesmo motivo), e la o teste so cobra a folha.
"""
import os
import io
from medidas import Documento, relatar, normaliza, MODELO, PREAMBULO_PADRAO

BIB = r"""
@book{texto, author={Alves, Ana}, title={Obra do texto}, publisher={Ed}, location={Rio}, year={2020}}
@book{apend, author={Barros, Beto}, title={Obra do apendice}, publisher={Ed}, location={Rio}, year={2021}}
"""
problemas = []

ERRATA = r"\begin{errata}\erro{12}{3}{auteracao}{alteracao}\end{errata}"

tex = (r"\documentclass[dsc]{ufrj}\usepackage[semaviso]{ufrj-coppe}"
       r"\addbibresource{prova.bib}\ufrjsetup{apendices/referencias=separadas}\lombada[3cm]"
       + PREAMBULO_PADRAO +
       r"\begin{document}\maketitle" + ERRATA +
       r"\frontmatter\tableofcontents\mainmatter\chapter{Um}Texto \citep{texto}."
       r"\backmatter\printbibliography"
       r"\appendix\folhadeapendices\chapter{Primeiro}Ver \citep{apend}.\referenciasdoapendice"
       r"\annex\folhadeanexos\chapter{Doc}Doc.\end{document}")

with Documento(tex=tex, bib=BIB) as d:
    if not d.ok:
        relatar(["nao compilou: %s" % d.erros_do_log()])
    pe = d.pagina_com("ERRATA")
    pa = d.pagina_com("Aprovada por")
    if pe is None:
        problemas.append("[errata] nao saiu")
    else:
        t = normaliza(d.texto(pe))
        for trecho in ("folha", "linha", "onde se le", "leia-se", "auteracao",
                       "sobrenome, nome"):
            if trecho not in t:
                problemas.append("[errata] faltou %r" % trecho)
        if pa is not None and not pe < pa:
            problemas.append("[errata] deveria vir antes da folha de aprovacao")
    # Depois do sumario, que tambem traz APENDICES, ANEXOS e REFERENCIAS.
    psum = d.pagina_com("SUMARIO") or 0
    ps = d.pagina_com("APENDICES", depois_de=psum)
    if ps is None or len(normaliza(d.texto(ps)).split()) > 3:
        problemas.append("[\\folhadeapendices] deveria haver uma folha so com APENDICES")
    if d.pagina_com("ANEXOS", depois_de=psum) is None:
        problemas.append("[\\folhadeanexos] nao saiu")
    toc = normaliza(d.texto(d.pagina_com("SUMARIO")))
    if "1 um" in toc and ("apendices" not in toc or "anexos" not in toc):
        problemas.append("[separadoras] deveriam estar no sumario")
    pr = d.pagina_com("REFERENCIAS", depois_de=psum)
    geral = normaliza(d.texto(pr))
    if "alves" not in geral or "barros" in geral:
        problemas.append("[separadas] a lista geral deveria ter so a obra do texto")
    pap = d.pagina_com("Obra do apendice")
    if pap is None or pap < (ps or 0):
        problemas.append("[separadas] a obra do apendice deveria sair na lista do apendice")
    # O cache do harness guarda o PDF e o .log, e nao os arquivos ao lado: o
    # arquivo da lombada so existe na compilacao de verdade; o .log sempre diz
    # que ele foi aberto.
    lom = os.path.join(d.pasta, d.nome + "-lombada.tex")
    if (d.nome + "-lombada.tex") not in d.log.replace("\n", ""):
        problemas.append("[\\lombada] o arquivo da lombada nao saiu")
    elif os.path.exists(lom):
        L = io.open(lom, encoding="utf-8").read()
        if "Documento de prova" not in L or "2026" not in L or "3cm" not in L:
            problemas.append("[\\lombada] faltou titulo, ano ou largura: %r" % L[-300:])

tex2 = tex.replace(ERRATA, "").replace(r"\frontmatter", r"\frontmatter" + ERRATA)
with Documento(tex=tex2, bib=BIB) as d:
    if d.ok:
        problemas.append("[errata depois do \\frontmatter] deveria ser erro de ordem")

relatar(problemas)
