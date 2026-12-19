# -*- coding: utf-8 -*-
"""Teste de conformidade da CoppeTeX.

BUG: (desconformidade, 4.1.1.2b) autores com o mesmo sobrenome saiam desambiguados com o prenome ANTES do sobrenome ("Orlando Braga, 1987"), e a desambiguacao valia para o documento inteiro, mesmo quando os anos eram diferentes (#139).

A 4.1.1.2(b) do Manual UFRJ/SiBI: quando houver autores com o mesmo sobrenome e
a MESMA data, acrescentam-se as iniciais dos prenomes, e se a coincidencia
persistir, o prenome por extenso -- na forma "(Sobrenome, I., ano)" e
"(Sobrenome, Prenome, ano)". Sem coincidencia de ano, nao se acrescenta nada.
E tambem o que manda a NBR 10520:2023, 6.1.5. Quem decide e o ufrj.cbx, e nao o
biblatex: a opcao uniquename=minyearfull, que faria isso, so existe desde a 3.20
e era erro em todo documento no TeX Live 2023.

Cobra-se, nas chamadas:
  (Braga, Orlando, 1987) (Braga, Osvaldo, 1987)  -- iniciais iguais no mesmo ano
  (Braga, O., 1966) (Braga, P., 1966)            -- iniciais bastam
  (Braga, 1970)                                  -- ano sem coincidencia
  (Lima, A.; Souza, 2001) (Lima, B.; Souza, 2001) -- so o nome que difere
  (Lima, 2001)                                   -- outro grupo de autores
  (Dias, 2002a) (Dias, 2002b)                    -- mesma pessoa: letra no ano
  (Reis, A. et al., 2004) (Reis, B. et al., 2004) -- com et al.
  Braga, O. (1966)                               -- autor no texto
"""
from medidas import Documento, relatar, compacta

OBRAS = (
    ("b1", "Braga, Orlando", "1987"), ("b2", "Braga, Osvaldo", "1987"),
    ("b3", "Braga, Oscar", "1966"), ("b4", "Braga, Pedro", "1966"),
    ("b5", "Braga, Rui", "1970"),
    ("c1", "Lima, Ana and Souza, Caio", "2001"),
    ("c2", "Lima, Bia and Souza, Caio", "2001"), ("c3", "Lima, Ana", "2001"),
    ("d1", "Dias, Eva", "2002"), ("d2", "Dias, Eva", "2002"),
    ("f1", "Reis, Ana and Um, A and Dois, B and Tres, C", "2004"),
    ("f2", "Reis, Bia and Seis, A and Sete, B and Oito, C", "2004"))
BIB = "\n".join(r"""@book{%s,
  author = {%s},
  title = {Obra %s},
  location = {Recife},
  publisher = {Editora Exemplo},
  year = {%s},
}""" % (k, autor, k, ano) for k, autor, ano in OBRAS)
ESPERADAS = ["(Braga, Orlando, 1987)", "(Braga, Osvaldo, 1987)",
             "(Braga, O., 1966)", "(Braga, P., 1966)", "(Braga, 1970)",
             "(Lima, A.; Souza, 2001)", "(Lima, B.; Souza, 2001)",
             "(Lima, 2001)", "(Dias, 2002a)", "(Dias, 2002b)",
             "(Reis, A. et al., 2004)", "(Reis, B. et al., 2004)",
             "Braga, O. (1966)"]
CHAMADAS = " ".join(r"\citep{%s}" % o[0] for o in OBRAS) + r" \citet{b3}"

problemas = []
with Documento(corpo=r"\chapter{Um}Chamadas: " + CHAMADAS + ".",
               bib=BIB) as d:
    if not d.ok:
        relatar(["nao compilou: %s" % d.erros_do_log()])
    pg = d.pagina_com("Chamadas:")
    texto = compacta(d.texto(pg))
    trecho = texto[texto.find("Chamadas:"):texto.find("Chamadas:") + 420]
    for esperada in ESPERADAS:
        if esperada not in texto:
            problemas.append("faltou %s" % esperada)
    if problemas:
        problemas.append("saiu: %r" % trecho)

relatar(problemas)
