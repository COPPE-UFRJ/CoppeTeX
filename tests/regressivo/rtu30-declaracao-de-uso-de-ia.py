# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.0.4.

BUG: (pedido novo, 2026-12-15, sem defeito anterior) o art. 14 da Portaria CAPES 494/2026 manda declarar no trabalho os sistemas de IA usados e a finalidade, e a classe nao tinha como; agora tem o ambiente declaracaoia, e avisa quando ele falta.

Cobra:

1. o padrao: titulo, texto com o nome do \\author, tabela numerada, entrada no
   sumario com a folha certa, folha numerada e contada, e fora das listas de
   tabelas e de quadros;
2. o aviso: sai quando falta, tambem nos exames e na graduacao; calam-no o
   ambiente, \\semusodeia e obrigatoria=nao; e \\semusodeia nao imprime nada;
3. o texto: o da unidade sobrepoe o da classe, o do autor sobrepoe os dois, e o
   do ambiente sobrepoe o de \\configuradeclaracaoia;
4. as chaves: numerada=nao (sem folio, e a folha seguinte retoma a contagem),
   sumario=nao e os tipos apendice, anexo e capitulo;
5. a quebra: uma finalidade de varias folhas sai inteira, sem palavra perdida,
   repetida ou fora da mancha, com o cabecalho em cada folha. Um longtable, que
   so quebra entre linhas, reprova aqui.
"""
import io
import os
import re

from medidas import Documento, PREAMBULO_PADRAO, normaliza, relatar, texto_da_linha

problemas = []
TITULO = "declaracao de uso de ferramentas de inteligencia artificial (ia)"
FALTA = "Falta a declaracao de uso de IA"
TEXTO = "Nome Sobrenome, declaro que usei ferramentas"
LINHA = "\\sistemaia{Zebu 6.1, 6.2}{Revisao do xisto.}\n"
CAP = "\\chapter{Um}Texto.\n"


def decl(opc="", linhas=LINHA):
    return "\\begin{declaracaoia}%s\n%s\\end{declaracaoia}\n" % (
        "[%s]" % opc if opc else "", linhas)


def log(d):
    return re.sub(r"\s+", "", d.log)


def auxiliar(d, ext):
    f = os.path.join(d.pasta, d.nome + "." + ext)
    return io.open(f, encoding="utf-8", errors="replace").read() \
        if os.path.exists(f) else ""


def tudo(d):
    return normaliza(" ".join(d.texto(i) for i in range(1, d.n_paginas() + 1)))


def cobra(cond, msg):
    if not cond:
        problemas.append(msg)


def doc(nome, **k):
    k.setdefault("passadas", 2)
    d = Documento(**k)
    d.rotulo = nome
    return d


def compilou(d):
    if not d.ok:
        problemas.append("[%s] nao compilou: %s" % (d.rotulo, d.erros_do_log()))
    return d.ok


def toc(d):
    return [l for l in auxiliar(d, "toc").split("\n")
            if "contentsline" in l and "uso de ferramentas" in l]


# 1. o padrao
# semaviso: a folha do Registro, que vem depois de tudo, nao interessa aqui.
with doc("padrao", opcoes="dsc,semaviso", pre="\\listofquadros\\listoftables\\tableofcontents\n",
         corpo=CAP + "Total:\\pageref{LastPage}.\n" + decl()) as d:
    if compilou(d):
        t = tudo(d)
        cobra(normaliza(TEXTO) in t, "[padrao] falta o texto com o nome do autor")
        pg = [i for i in range(1, d.n_paginas() + 1)
              if "revisao do xisto" in normaliza(d.texto(i))]
        cobra(len(pg) == 1, "[padrao] a tabela deveria estar em uma folha; esta em %s" % pg)
        if pg:
            f = normaliza(d.texto(pg[0]))
            cobra(TITULO in f, "[padrao] a folha da tabela nao traz o titulo")
            cobra("sistema de ia usado finalidade" in f, "[padrao] falta o cabecalho")
            cobra(any(normaliza(texto_da_linha(l)).startswith("1 zebu 6.1, 6.2 revisao")
                      for l in d.linhas(pg[0])), "[padrao] a linha nao saiu numerada")
        e = toc(d)
        cobra(len(e) == 1 and "\\numberline {}" in e[0] and "{7}" in e[0],
              "[padrao] entrada do sumario errada: %s" % e)
        cobra("total:7" in t.replace(" ", ""), "[padrao] a folha nao entrou na contagem")
        cobra("zebu" not in auxiliar(d, "lot") + auxiliar(d, "loq")
              and "contentsline" not in auxiliar(d, "lot") + auxiliar(d, "loq"),
              "[padrao] a tabela entrou numa lista")
        cobra(re.sub(r"\s", "", FALTA) not in log(d), "[padrao] avisou falta com a declaracao presente")

# 2. o aviso
for nome, opc, corpo, espera in (
        ("falta", "dsc", CAP, True), ("falta exame", "dscexam", CAP, True),
        ("falta graduacao", "grad", CAP, True),
        ("semusodeia", "dsc", CAP + "\\semusodeia\n", False),
        ("obrigatoria=nao", "dsc",
         "\\configuradeclaracaoia{obrigatoria=nao}\n" + CAP, False)):
    with doc(nome, opcoes=opc, corpo=corpo, passadas=0) as d:
        if opc != "grad" and not compilou(d):
            continue
        tem = re.sub(r"\s", "", FALTA) in log(d)
        cobra(tem == espera, "[%s] aviso de falta: esperava %s, saiu %s" % (nome, espera, tem))
        cobra(TITULO not in tudo(d), "[%s] imprimiu uma declaracao" % nome)

# 3. o texto
UNID = "\\ufrjdefunitstring{brazilian}{aistatement}{Texto da unidade, por \\nomedoautor.}\n"
CONF = "\\configuradeclaracaoia{texto={Texto do preambulo, por \\nomedoautor.}}\n"
AMB = "texto={Texto do ambiente, por \\nomedoautor.}"
for nome, pac, opc, espera in (
        ("unidade", UNID, "", "texto da unidade, por nome sobrenome."),
        ("preambulo", UNID + CONF, "", "texto do preambulo, por nome sobrenome."),
        ("ambiente", UNID + CONF, AMB, "texto do ambiente, por nome sobrenome.")):
    with doc(nome, pacotes=pac, corpo=CAP + decl(opc), passadas=0) as d:
        if compilou(d):
            t = tudo(d)
            cobra(espera in t, "[texto, %s] nao saiu o texto esperado" % nome)
            cobra(len(re.findall(r"texto d[ao] (?:unidade|preambulo|ambiente)", t)) == 1
                  and normaliza(TEXTO) not in t, "[texto, %s] saiu mais de um texto" % nome)
SEM = (r"\documentclass[dsc,english]{ufrj}" + "\n" + PREAMBULO_PADRAO.replace(
    "\\department{PESC}\n", "") + "\\begin{document}\n" + CAP
       + decl().replace("declaracaoia", "aideclaration") + "\\end{document}\n")
with doc("classe sem unidade, ingles", tex=SEM, passadas=0) as d:
    if compilou(d):
        cobra("i, nome sobrenome, declare that i used artificial intelligence" in tudo(d),
              "[ingles] falta o texto da classe em ingles")

# 4. as chaves
with doc("numerada=nao", pre="\\tableofcontents\n",
         corpo=CAP + decl("numerada=nao,sumario=nao")
         + "\\chapter{Depois}\\label{d}Vem na folha:\\pageref{d}.\n") as d:
    if compilou(d):
        cobra("folha:5" in tudo(d).replace(" ", ""),
              "[numerada=nao] a folha seguinte nao retomou a contagem")
        cobra(not toc(d), "[numerada=nao] entrou no sumario")
        pg = [i for i in range(1, d.n_paginas() + 1)
              if "revisao do xisto" in normaliza(d.texto(i))]
        cobra(pg and not re.match(r"\s*\d", d.texto(pg[0])), "[numerada=nao] saiu com folio")
for tipo, antes, espera in (("apendice", "\\appendix\\chapter{X}x\n", "\\ufrj@tocapp {B}"),
                            ("anexo", "", "\\ufrj@tocanx {A}"),
                            ("capitulo", "", "\\numberline {2}")):
    with doc(tipo, pre="\\tableofcontents\n",
             corpo=CAP + antes + decl("tipo=" + tipo), passadas=1) as d:
        if compilou(d):
            e = toc(d)
            cobra(len(e) == 1 and espera in e[0], "[tipo=%s] sumario: %s" % (tipo, e))

# 5. a quebra
fim = " ".join("q%03dz conferido e revisto pelo autor do trabalho" % i for i in range(260))
with doc("quebra", corpo=CAP + decl(linhas=LINHA + "\\sistemaia{Gnu}{%s}\n" % fim + LINHA),
         passadas=0) as d:
    if compilou(d):
        achadas, fora, sem_cab = [], [], []
        for p in range(1, d.n_paginas() + 1):
            ws = [w for w in d.palavras(p) if re.match(r"q\d{3}z$", w.texto)]
            achadas += [w.texto for w in ws]
            fora += [w.texto for w in ws
                     if w.y1 > 841.9 - 2 / 2.54 * 72 + 1 or w.x1 > 595.3 - 2 / 2.54 * 72 + 1]
            if ws and "sistema de ia usado finalidade" not in normaliza(d.texto(p)):
                sem_cab.append(p)
        cobra(achadas == ["q%03dz" % i for i in range(260)],
              "[quebra] esperava 260 marcas em ordem; sairam %d" % len(achadas))
        cobra(not fora, "[quebra] %d marca(s) fora da mancha: %s" % (len(fora), fora[:3]))
        cobra(not sem_cab, "[quebra] folhas sem o cabecalho: %s" % sem_cab)
        cobra("gnu (continuacao)" in tudo(d), "[quebra] falta o sistema repetido")

relatar(problemas)
