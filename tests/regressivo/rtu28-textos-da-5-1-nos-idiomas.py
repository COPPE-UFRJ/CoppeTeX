# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.1 (branch ideando).

BUG: (recurso novo, sem defeito anterior) os textos novos da 5.1 existem nos cinco idiomas e seguem o idioma do TRABALHO, e nao o da obra citada.

Cobra, em cada idioma, \\grifonosso, \\traducaonossa, \\fonteautor e
\\folhadeapendices no idioma do trabalho.
"""
from medidas import Documento, relatar, normaliza

BIB = r"""@book{a, author={Silva, Ana}, title={Livro}, publisher={Ed}, location={Rio}, year={2020}, langid={english}}"""
ESPERA = {
    "brazilian": ("grifo nosso", "traducao nossa", "elaboracao propria", "apendices"),
    "english": ("emphasis added", "our translation", "prepared by the author", "appendices"),
    "spanish": ("enfasis nuestro", "traduccion nuestra", "elaboracion propia", "apendices"),
    "french": ("nous soulignons", "notre traduction", "elabore par l", "appendices"),
    "italian": ("corsivo nostro", "traduzione nostra", "elaborazione propria", "appendici"),
}
CORPO = (r"\chapter{Um}\citep[\grifonosso]{a}; \citep[\traducaonossa]{a}."
         r"\begin{figure}[h]\caption{X}\rule{1cm}{1cm}\fonteautor\end{figure}"
         r"\appendix\folhadeapendices\chapter{A}Texto.")
problemas = []
for lang, trechos in ESPERA.items():
    with Documento(opcoes="dsc," + lang, corpo=CORPO, bib=BIB) as d:
        if not d.ok:
            problemas.append("[%s] nao compilou: %s" % (lang, d.erros_do_log()))
            continue
        t = normaliza(d.texto())
        for tr in trechos:
            if normaliza(tr) not in t:
                problemas.append("[%s] faltou %r" % (lang, tr))
relatar(problemas)
