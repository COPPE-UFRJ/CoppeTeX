# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.1 (branch ideando).

BUG: (recurso novo, sem defeito anterior) as expressoes da NBR 10520:2023, a citacaolonga, o et al. configuravel e as notas de referencia com Ibid. e op. cit.

Cobra:

1. \\citep[p.~5, \\grifonosso]{a}: "grifo nosso" na chamada;
2. \\traducaonossa, \\grifodoautor, \\supressao ([...]) e \\sic;
3. citacaolonga: o texto recua; citacao/recuo=2cm recua menos;
4. et al.: com tres autores, o padrao cita os tres; citacao/etal=3 abrevia;
5. \\citenota: a primeira nota traz a referencia completa, com o sobrenome em
   caixa alta; a seguinte da mesma obra, "Ibid."; depois de outra obra,
   "op. cit."; com notas/expressoes=nao, nada de Ibid.
"""
from medidas import Documento, relatar, normaliza

BIB = r"""
@book{tres, author={Silva, Ana and Souza, Bruno and Lima, Carla}, title={Livro de tres},
  publisher={Editora}, location={Rio de Janeiro}, year={2020}}
@book{um, author={Pereira, Davi}, title={Livro de um}, publisher={Editora},
  location={Rio de Janeiro}, year={2019}}
@book{nota, author={Gomes, Elisa}, title={Livro da nota}, publisher={Editora},
  location={Rio de Janeiro}, year={2018}}
"""
LONGA = ("Esta transcricao longa precisa passar de tres linhas para que o ambiente "
         "faca sentido, e por isso segue escrevendo palavras sem parar ate encher "
         "o espaco que uma citacao longa ocupa na folha do trabalho.")
CORPO = (r"\chapter{Um}"
         r"A \citep[p.~5, \grifonosso]{tres}; B \citep[\traducaonossa]{um}; "
         r"C \citep[\grifodoautor]{um}; D \supressao{} E \sic."
         "\n\\begin{citacaolonga}" + LONGA + r"\end{citacaolonga}" + "\n"
         r"\chapter{Dois}Um\citenota[p.~10]{nota}. Dois\citenota[p.~11]{nota}. "
         r"Tres\citenota[p.~2]{tres}. Quatro\citenota[p.~12]{nota}.")
problemas = []


def doc(setup=""):
    return Documento(pacotes=(r"\ufrjsetup{%s}" % setup) if setup else "",
                     corpo=CORPO, bib=BIB)


def recuo(d):
    pg = d.pagina_com("Esta transcricao longa")
    fr = [f for f in d.fragmentos(pg) if f.texto.startswith("Esta transcri")]
    return fr[0].esq if fr else None


with doc() as d:
    if not d.ok:
        relatar(["nao compilou: %s" % d.erros_do_log()])
    t = normaliza(d.texto())
    for trecho in ("p. 5, grifo nosso)", "traducao nossa)", "grifo do autor)",
                   "[...]", "[sic]", "silva; souza; lima, 2020"):
        if normaliza(trecho).replace(" ", "") not in t.replace(" ", ""):
            problemas.append("[padrao] faltou %r" % trecho)
    r0 = recuo(d)
    pg = d.pagina_com("Quatro")
    notas = normaliza(d.texto(pg))
    if "gomes, elisa. livro da nota" not in notas:
        problemas.append("[\\citenota] a primeira nota deveria trazer a referencia completa: %r" % notas[-300:])
    if "ibid., p. 11" not in notas:
        problemas.append("[\\citenota] a segunda nota deveria ser Ibid., p. 11")
    if "gomes, op. cit., p. 12" not in notas:
        problemas.append("[\\citenota] a quarta nota deveria ser GOMES, op. cit., p. 12")
    if "GOMES, Elisa. Livro" not in d.texto(pg):
        problemas.append("[\\citenota] o sobrenome na nota deveria vir em caixa alta")

with doc("citacao/recuo=2cm, citacao/etal=3, notas/expressoes=nao") as d:
    if not d.ok:
        relatar(["[chaves] nao compilou: %s" % d.erros_do_log()])
    r1 = recuo(d)
    if r0 is None or r1 is None or not (r0 - r1) > 40:
        problemas.append("[citacao/recuo=2cm] o recuo deveria diminuir ~2cm: %s -> %s" % (r0, r1))
    t = normaliza(d.texto())
    if "silva et al., 2020" not in t:
        problemas.append("[citacao/etal=3] tres autores deveriam virar 'Silva et al.'")
    if "ibid" in t:
        problemas.append("[notas/expressoes=nao] nao deveria haver Ibid.")

relatar(problemas)
