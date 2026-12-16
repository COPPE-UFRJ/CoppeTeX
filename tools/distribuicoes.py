# -*- coding: utf-8 -*-
"""Gera as distribuicoes da CoppeTeX a partir de src/.

    python tools/distribuicoes.py              regera build/, as tres dist-*, os
                                               tres .zip no raiz e os dois pacotes
                                               de envio (a norma NAO entra nas dist-*)
    python tools/distribuicoes.py --regerar    so prepara build/ e roda os tres .ins
    python tools/distribuicoes.py --normas     so converte as normas de src/normas
    python tools/distribuicoes.py --montar     so monta dist-coppe, dist-poli e dist-biblatex
    python tools/distribuicoes.py --zip        so fecha dist-coppe.zip, dist-poli.zip
                                               e dist-biblatex.zip no raiz, mais
                                               dist-coppe-atualiza.zip e
                                               dist-poli-atualiza.zip
    python tools/distribuicoes.py --site       so atualiza docs/pdfs/ (o site do
                                               GitHub Pages) com os PDFs das dist-*
    python tools/distribuicoes.py --ctan       so o pacote do CTAN (da COPPE), em build/
    python tools/distribuicoes.py --overleaf   so o projeto do Overleaf (da COPPE), em build/
    python tools/distribuicoes.py --pacote     fecha cada dist-* num .zip em build/pacotes
    python tools/distribuicoes.py --conferir   so diz o que falta em build/ para montar

O caminho inteiro, do .dtx ao que se baixa, e:

    src/  --(copia das fontes)-->  build/  --(.ins)-->  build/ com os gerados
          build/  --(compilacao: build-check.ps1 / coppetex.bat --docs)-->  PDFs
          build/ + src/distribuicao  --(--montar)-->  dist-*/ e os dist-*.zip

src/ so tem fonte. build/ e a pasta de trabalho: recebe uma copia das fontes,
os arquivos que os .ins geram e os PDFs que a compilacao produz, e fica fora do
git. As dist-* (pasta e .zip) sao versionadas: sao o que se baixa. A NORMA nao
entra mais nas distribuicoes (ordem do autor 2026-11-05): ela esta em specs/ e a
fonte em src/normas/; normas/ no raiz nao e mais gerada nem versionada. As
pastas norma/, gerador/ e migracao/ tambem sairam das dist-*.

Os dois pacotes de ENVIO -- o do CTAN e o do Overleaf, os dois da COPPE so --
saem em build/ctan/ e build/overleaf/, com o .zip em build/pacotes/, e NAO sao
versionados: eles existem para subir no CTAN e no Overleaf, e sao feitos na
hora de enviar. Versiona-los seria uma quarta e uma quinta copia dos mesmos
arquivos, que envelheceriam entre um envio e outro.

Este arquivo e o UNICO lugar que sabe o que vai em cada distribuicao. O painel
(coppetex.bat), o build-check.ps1, o versao.py e os testes r92/r93/rtu14 leem
as listas daqui.

Nao compila nada que precise de biber: isso continua com o build-check.ps1, que
e quem sabe o ciclo de cada documento. Aqui se roda so o docstrip (os .ins) e a
conversao das normas, de Word para PDF, pelo LibreOffice.
"""
from __future__ import print_function

import io
import os
import shutil
import subprocess
import sys
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(RAIZ, "src")
BUILD = os.path.join(RAIZ, "build")
NORMAS = os.path.join(RAIZ, "normas")

# ---------------------------------------------------------------------------
# Fontes: o que de src/ e copiado para build/ antes de rodar os .ins
# ---------------------------------------------------------------------------
FONTES = ["ufrj.dtx", "ufrj.ins", "ufrj-coppe.dtx", "ufrj-coppe.ins",
          "ufrj-poli.dtx", "ufrj-poli.ins", "manual.tex"]
PASTAS_FONTE = ["logos"]
INS = ["ufrj.ins", "ufrj-coppe.ins", "ufrj-poli.ins"]

# ---------------------------------------------------------------------------
# Blocos que se repetem entre as distribuicoes. A repeticao e de proposito:
# cada dist-* tem de bastar sozinha.
# ---------------------------------------------------------------------------
# O biblatex inteiro. O english-ufrj.lbx vai sempre: todo trabalho tem resumo
# em ingles, e o biblatex carrega o .lbx de cada idioma que o documento usa.
BIBLATEX = ["ufrj.dbx", "ufrj.bbx", "ufrj.cbx",
            "ufrj-numeric.bbx", "ufrj-numeric.cbx",
            "brazilian-ufrj.lbx", "english-ufrj.lbx"]
CLASSE = ["ufrj.cls", "ufrj.ist", "latexmkrc"]
ESPANHOL = ["spanish-ufrj.lbx", "ufrj-lang-spanish.def"]
OUTRAS = ["french-ufrj.lbx", "italian-ufrj.lbx",
          "ufrj-lang-french.def", "ufrj-lang-italian.def"]


def _b(nome, destino=""):
    """Um arquivo de build/ (gerado ou compilado)."""
    return (destino, nome, ("build", nome))


def _s(caminho, destino="", nome=None):
    """Um arquivo de src/ copiado como esta."""
    return (destino, nome or os.path.basename(caminho), ("src", caminho))


def _r(caminho, destino=""):
    """Um arquivo da raiz do repositorio."""
    return (destino, os.path.basename(caminho), ("raiz", caminho))


def _n(caminho, destino="norma"):
    """Um arquivo de normas/ (ja convertido por --normas)."""
    return (destino, os.path.basename(caminho), ("normas", caminho))


# Cada entrada: (subpasta dentro da dist, nome final, (origem, caminho)).
# Ao lado do documento ficam so a classe, o estilo da unidade, os exemplos, o
# .bib, o ufrj.ist e o latexmkrc. O resto da classe -- os estilos do biblatex,
# os .lbx e os pacotes de TODO idioma, e os logotipos -- vai para coppetex/, que
# a propria classe poe no \input@path e no \graphicspath: compila sem latexmk e
# sem TEXINPUTS. Ficam fora de coppetex/ so os arquivos que um programa de fora
# do TeX le (o .bib, pelo biber, e o ufrj.ist, pelo makeindex) e os que o TeX
# procura ANTES de a classe rodar (o .cls, e o estilo, que o documento chama).
PASTA = "coppetex"


def _pasta(logos):
    """O conteudo de coppetex/: biblatex, todos os idiomas e os logotipos."""
    return ([_b(n, PASTA) for n in BIBLATEX + ESPANHOL + OUTRAS]
            + [_s("logos/" + n, PASTA + "/logos") for n in logos])


# O modelo de trabalho (2026-12-08), por onde o aluno comeca: o documento
# principal da unidade (iniciomsc.tex, iniciodsc.tex, iniciottc.tex) na raiz, os
# cinco capitulos, o apendice e o anexo em capitulos/, a figura em imagens/ e a
# base referencias.bib na raiz, onde o biber a acha. Os capitulos saem soltos do
# ufrj.ins (o TeX nao cria pasta), e e aqui que vao para capitulos/.
CAPITULOS = ["introducao.tex", "fundamentacao.tex", "proposta.tex",
             "avaliacao.tex", "conclusao.tex", "apendice.tex", "anexo.tex"]
IMAGENS = ["ciclo-teoria-artefato.pdf"]


def _modelo(inicios):
    """O modelo de trabalho: os documentos principais e o que eles incluem."""
    return ([_b(n) for n in inicios] + [_b("referencias.bib")]
            + [_b(n, "capitulos") for n in CAPITULOS]
            + [_s("modelo/imagens/" + n, "imagens") for n in IMAGENS])


# Os manuais da COPPE, em PDF: na dist-coppe e no projeto do Overleaf, numa
# pasta manuais/ que so se le -- nenhum documento depende dela.
MANUAIS_COPPE = ("ufrj.pdf", "ufrj-coppe.pdf", "ufrj-quickref.pdf",
                 "coppe-quickref.pdf", "coppe-guia.pdf", "manual.pdf",
                 "coppe-min-exemplo.pdf", "coppe-max-exemplo.pdf")

# --- O site do GitHub Pages (docs/) ----------------------------------------
# docs/pdfs/ hospeda, para leitura direta no site, copias dos PDFs que vao em
# dist-*/manuais. O mapa esta em docs/pdfs/README.md; aqui ele vira codigo para
# o fluxo de atualizacao manter o site em dia (ordem do autor 2026-11-06).
DOCS_PDFS = os.path.join(RAIZ, "docs", "pdfs")
DOCS_FONTE = {
    "dist-coppe": ["coppe-guia.pdf", "coppe-min-exemplo.pdf",
                   "coppe-max-exemplo.pdf", "manual.pdf", "ufrj.pdf",
                   "ufrj-coppe.pdf", "ufrj-quickref.pdf", "coppe-quickref.pdf"],
    "dist-poli": ["poli-guia.pdf", "poli-min-exemplo.pdf", "poli-max-exemplo.pdf",
                  "ufrj-poli.pdf", "poli-quickref.pdf"],
}

DISTRIBUICOES = {
    "dist-coppe": (
        [_s("distribuicao/coppe/README.md"), _r("COPYING.txt")]
        + [_b(n) for n in CLASSE]
        + [_b("ufrj-coppe.sty"),
           _b("coppe-min-exemplo.tex"), _b("coppe-max-exemplo.tex"),
           _b("exemplo.bib")]
        + _pasta(["coppe-logo.pdf", "coppe-logo.eps", "ufrj-logo.pdf"])
        + _modelo(["iniciomsc.tex", "iniciodsc.tex"])
        + [_b(n, "manuais") for n in MANUAIS_COPPE]
        + [_b(n, "exemplos") for n in (
            "example_en.tex", "example_en.pdf", "example_es.tex", "example_es.pdf")]
        # As pastas norma/, gerador/ e migracao/ NAO vao na distribuicao (ordem
        # do autor 2026-11-05): a norma esta em specs/ e em src/normas; o gerador
        # de trabalho novo e a coppe.cls de migracao ficam na fonte (src/), para
        # quem precisar.
    ),
    "dist-poli": (
        [_s("distribuicao/poli/README.md"), _r("COPYING.txt")]
        + [_b(n) for n in CLASSE]
        + [_b("ufrj-poli.sty"),
           _b("poli-min-exemplo.tex"), _b("poli-max-exemplo.tex"),
           _b("exemplo.bib")]
        + _pasta(["poli-logo.pdf", "ufrj-logo.pdf"])
        + _modelo(["iniciottc.tex"])
        + [_b(n, "manuais") for n in (
            "ufrj.pdf", "ufrj-poli.pdf", "ufrj-quickref.pdf", "poli-quickref.pdf",
            "poli-guia.pdf", "poli-min-exemplo.pdf", "poli-max-exemplo.pdf")]
        # Sem norma/ nem migracao/ (ordem do autor 2026-11-05): a norma esta em
        # specs/ e em src/normas; a poli.cls de migracao fica na fonte (src/).
    ),
    "dist-biblatex": (
        [_s("distribuicao/biblatex/README.md"), _r("COPYING.txt"),
         _s("distribuicao/biblatex/exemplo-biblatex.tex")]
        + [_b(n) for n in BIBLATEX]
        + [_b("exemplo.bib")]
        + [_b("spanish-ufrj.lbx"), _b("french-ufrj.lbx"), _b("italian-ufrj.lbx")]
    ),
}

# ---------------------------------------------------------------------------
# Os .zip de ATUALIZACAO (5.1): so os arquivos da CLASSE, para quem ja tem um
# trabalho em andamento. A dist-* inteira nao serve para isso: ela traz
# capitulos/ e referencias.bib de exemplo, com os mesmos nomes dos do aluno, e
# aberta por cima da tese apagaria o texto dele. Este pode ser aberto por cima.
#
# A lista SAI da dist-*, e nao e escrita de novo: um arquivo novo em coppetex/
# entra sozinho. Nao leva README.md nem COPYING.txt na raiz, que o aluno pode
# ter com outro conteudo; as instrucoes vao dentro de coppetex/.
# ---------------------------------------------------------------------------
ATUALIZACOES = {
    "dist-coppe": CLASSE + ["ufrj-coppe.sty"],
    "dist-poli": CLASSE + ["ufrj-poli.sty"],
}
LEIAME_ATUALIZACAO = os.path.join(SRC, "distribuicao", "ATUALIZACAO.md")


def atualizacao(nome):
    """Os caminhos relativos a dist `nome' que o .zip de atualizacao leva."""
    return [rel for rel in esperado(nome)
            if rel in ATUALIZACOES[nome] or rel.startswith(PASTA + "/")]


# ---------------------------------------------------------------------------
# Pacotes de ENVIO: da COPPE so, e FORA do git. Saem em build/, que o
# repositorio ignora, porque sao feitos para subir em outro lugar -- o CTAN e o
# Overleaf -- e nao para alguem baixar daqui. Quem baixa daqui pega a dist-*.
# Por isso tambem nao repetem a lista das dist-*: o que cada um dos dois
# servicos espera e diferente do que se copia para uma pasta de trabalho.
# ---------------------------------------------------------------------------
IDIOMAS = ESPANHOL + OUTRAS

# O nome do pacote no CTAN e o nome da CLASSE, e nao o do projeto: quem procura
# no CTAN procura ufrj.cls, e e esse nome que aparece no \documentclass, na
# arvore TDS e no texmf de quem instala. CoppeTeX continua sendo a marca do
# projeto, no README e no colofao. O prefixo ufrj em todo arquivo e o que evita
# colisao com outro pacote da TeX Live.
CTAN_NOME = "ufrj"

PACOTES = {
    # O CTAN recebe a FONTE e a documentacao, numa pasta com o nome do pacote,
    # mais a arvore TDS pronta num .zip de dentro. Os .cls e .sty nao vao soltos
    # no alto: quem baixa do CTAN roda os .ins, e quem instala usa o TDS.
    "ctan": {
        "dentro": CTAN_NOME,
        "arquivos": (
            [_s("distribuicao/ctan/README.md"), _r("COPYING.txt")]
            + [_s(n) for n in ("ufrj.dtx", "ufrj.ins",
                               "ufrj-coppe.dtx", "ufrj-coppe.ins")]
            + [_b(n) for n in ("ufrj.pdf", "ufrj-coppe.pdf", "ufrj-quickref.pdf",
                               "coppe-quickref.pdf", "manual.pdf")]
            + [_b("coppe-min-exemplo.tex"), _b("coppe-max-exemplo.tex"),
               _b("exemplo.bib")]
            + [_s("logos/coppe-logo.pdf", "logos"),
               _s("logos/coppe-logo.eps", "logos"),
               _s("logos/ufrj-logo.pdf", "logos")]
        ),
    },
    # O Overleaf abre o .zip COMO PROJETO: o que estiver na raiz do zip vira a
    # raiz do projeto, e por isso aqui nao ha pasta de dentro. A raiz e a mesma
    # da dist-coppe, com o modelo de trabalho e os dois exemplos, e o
    # documento principal e o iniciomsc.tex ou o iniciodsc.tex, que o README
    # manda escolher em Menu > Main document. A coppe.cls nao vai: projeto novo nao
    # comeca com \documentclass{coppe}. Os manuais em PDF vao em manuais/, como
    # na dist-coppe: o aluno le sem sair do projeto.
    "overleaf": {
        "dentro": "",
        "arquivos": (
            [_s("distribuicao/overleaf/README.md"), _r("COPYING.txt")]
            + [_b(n) for n in CLASSE]
            + [_b("ufrj-coppe.sty"),
               _b("coppe-min-exemplo.tex"), _b("coppe-max-exemplo.tex"),
               _b("exemplo.bib")]
            + _pasta(["coppe-logo.pdf", "ufrj-logo.pdf"])
            + _modelo(["iniciomsc.tex", "iniciodsc.tex"])
            + [_b(n, "manuais") for n in MANUAIS_COPPE]
        ),
    },
}

# A arvore TDS que vai dentro do pacote do CTAN: onde cada arquivo mora num
# texmf. Os logotipos ficam junto da classe, em tex/latex/, para o documento
# acha-los instalados, sem copiar nada.
TDS = (
    [("tex/latex/" + CTAN_NOME, _b(n)) for n in
     ["ufrj.cls", "coppe.cls", "ufrj-coppe.sty"] + BIBLATEX + IDIOMAS]
    + [("tex/latex/" + CTAN_NOME, _s("logos/coppe-logo.pdf")),
       ("tex/latex/" + CTAN_NOME, _s("logos/ufrj-logo.pdf"))]
    + [("makeindex/" + CTAN_NOME, _b("ufrj.ist"))]
    + [("bibtex/bib/" + CTAN_NOME, _b(n)) for n in ("exemplo.bib", "ufrj.bib")]
    + [("source/latex/" + CTAN_NOME, _s(n)) for n in
       ("ufrj.dtx", "ufrj.ins", "ufrj-coppe.dtx", "ufrj-coppe.ins")]
    + [("doc/latex/" + CTAN_NOME, _s("distribuicao/ctan/README.md")),
       ("doc/latex/" + CTAN_NOME, _r("COPYING.txt"))]
    + [("doc/latex/" + CTAN_NOME, _b(n)) for n in
       ("ufrj.pdf", "ufrj-coppe.pdf", "ufrj-quickref.pdf", "coppe-quickref.pdf",
        "manual.pdf", "coppe-min-exemplo.tex", "coppe-max-exemplo.tex",
        "latexmkrc")]
)

# As normas: a fonte e o .docx em src/normas; em normas/ vao o .docx e o .pdf.
NORMAS_FONTE = [
    ("norma-coppe", "NORMA_COPPE_2026.docx"),
    ("norma-poli", "NORMA_POLI_2026.docx"),
]


# ---------------------------------------------------------------------------
def _diz(*a):
    print(*a)
    sys.stdout.flush()


def _origem(o):
    tipo, caminho = o
    base = {"build": BUILD, "src": SRC, "raiz": RAIZ, "normas": NORMAS}[tipo]
    return os.path.join(base, *caminho.split("/"))


def esperado(nome):
    """Os caminhos relativos ('/') que a dist `nome' tem de ter, e so eles."""
    return sorted(("%s/%s" % (sub, n)) if sub else n
                  for sub, n, _ in DISTRIBUICOES[nome])


def faltando(nome=None):
    """O que ainda nao existe para montar a dist (ou todas)."""
    nomes = [nome] if nome else sorted(DISTRIBUICOES)
    falta = []
    for d in nomes:
        for sub, n, o in DISTRIBUICOES[d]:
            if not os.path.exists(_origem(o)):
                falta.append("%s: %s (de %s/%s)" % (d, n, o[0], o[1]))
    return falta


# ---------------------------------------------------------------------------
def regerar(diz=_diz):
    """Copia as fontes de src/ para build/ e roda os tres .ins la dentro."""
    if not os.path.isdir(BUILD):
        os.makedirs(BUILD)
    for nome in FONTES:
        shutil.copy2(os.path.join(SRC, nome), os.path.join(BUILD, nome))
    for pasta in PASTAS_FONTE:
        destino = os.path.join(BUILD, pasta)
        if os.path.isdir(destino):
            shutil.rmtree(destino)
        shutil.copytree(os.path.join(SRC, pasta), destino)
    diz("fontes copiadas de src/ para build/")
    ok = True
    for ins in INS:
        diz("   pdflatex %s" % ins)
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", ins],
                           cwd=BUILD, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
        if r.returncode != 0:
            diz("   FALHOU %s -- veja build/%s" % (ins, ins.replace(".ins", ".log")))
            ok = False
    # O ufrj.ins escreve latexmkrc.tex (o docstrip so escreve com extensao);
    # o nome que o latexmk procura e latexmkrc.
    gerado = os.path.join(BUILD, "latexmkrc.tex")
    if os.path.exists(gerado):
        shutil.copy2(gerado, os.path.join(BUILD, "latexmkrc"))
    return ok


def _soffice():
    for nome in ("soffice", "soffice.exe", "libreoffice"):
        achado = shutil.which(nome)
        if achado:
            return achado
    for candidato in (r"C:\Program Files\LibreOffice\program\soffice.exe",
                      r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
                      "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        if os.path.exists(candidato):
            return candidato
    return None


def _word_para_pdf(docx, pdf, diz):
    """Word -> PDF: LibreOffice, ou o proprio Word no Windows. So conta como
    convertido se o PDF for escrito AGORA: um PDF velho no lugar nao prova nada."""
    antes = os.path.getmtime(pdf) if os.path.exists(pdf) else 0

    def novo():
        return os.path.exists(pdf) and os.path.getmtime(pdf) > antes

    soffice = _soffice()
    if soffice:
        r = subprocess.run([soffice, "--headless", "--convert-to", "pdf",
                            "--outdir", os.path.dirname(pdf), docx],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if r.returncode == 0 and novo():
            return True
    if os.name == "nt":
        # O Word pela automacao COM, chamada do PowerShell: nao precisa de
        # pywin32, que quase ninguem tem instalado.
        script = ("$w = New-Object -ComObject Word.Application; $w.Visible = $false; "
                  "$d = $w.Documents.Open('%s', $false, $true); "
                  "$d.SaveAs([ref]'%s', [ref]17); $d.Close($false); $w.Quit()"
                  % (os.path.abspath(docx).replace("'", "''"),
                     os.path.abspath(pdf).replace("'", "''")))
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
                            "-Command", script],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if novo():
            return True
        try:
            import win32com.client  # pywin32
            word = win32com.client.Dispatch("Word.Application")
            doc = word.Documents.Open(os.path.abspath(docx))
            doc.SaveAs(os.path.abspath(pdf), FileFormat=17)
            doc.Close()
            word.Quit()
            return novo()
        except Exception as e:                       # sem pywin32 ou sem Word
            diz("   Word nao converteu (%s)" % e)
    return False


def normas(diz=_diz):
    """src/normas/<norma>/<arquivo>.docx -> normas/<norma>/ o .docx e o .pdf."""
    ok = True
    for pasta, docx in NORMAS_FONTE:
        fonte = os.path.join(SRC, "normas", pasta, docx)
        destino = os.path.join(NORMAS, pasta)
        if not os.path.isdir(destino):
            os.makedirs(destino)
        shutil.copy2(fonte, os.path.join(destino, docx))
        pdf = os.path.join(destino, docx[:-5] + ".pdf")
        if _word_para_pdf(os.path.join(destino, docx), pdf, diz):
            diz("   normas/%s/%s (e o .pdf)" % (pasta, docx))
        elif os.path.exists(pdf) and os.path.getmtime(pdf) >= os.path.getmtime(fonte):
            diz("   normas/%s: sem LibreOffice nem Word; o PDF que ja estava e "
                "mais novo que o .docx e fica" % pasta)
        else:
            diz("   FALTOU normas/%s/%s -- instale o LibreOffice" %
                (pasta, os.path.basename(pdf)))
            ok = False
    leiame = os.path.join(SRC, "normas", "README.md")
    if os.path.exists(leiame):
        shutil.copy2(leiame, os.path.join(NORMAS, "README.md"))
    return ok


def montar(diz=_diz, nomes=None):
    """Recria cada dist-* do zero, com exatamente o que a lista manda."""
    nomes = nomes or sorted(DISTRIBUICOES)
    falta = []
    for d in nomes:
        falta += faltando(d)
    if falta:
        for f in falta:
            diz("   FALTOU  %s" % f)
        diz("nada foi montado: compile antes (coppetex.bat --docs) e rode de novo")
        return False
    for d in nomes:
        pasta = os.path.join(RAIZ, d)
        # Do zero: o que ja estava e saiu da lista nao pode ficar para o zip.
        # O .gitignore de cada dist e do repositorio e fica.
        if os.path.isdir(pasta):
            for item in os.listdir(pasta):
                if item == ".gitignore":
                    continue
                alvo = os.path.join(pasta, item)
                if os.path.isdir(alvo):
                    shutil.rmtree(alvo)
                else:
                    os.remove(alvo)
        else:
            os.makedirs(pasta)
        for sub, n, o in DISTRIBUICOES[d]:
            destino = os.path.join(pasta, sub) if sub else pasta
            if not os.path.isdir(destino):
                os.makedirs(destino)
            shutil.copy2(_origem(o), os.path.join(destino, n))
        diz("   %s: %d arquivo(s)" % (d, len(DISTRIBUICOES[d])))
    return True


def sobras(nome):
    """O que esta na dist e nao esta na lista (alem do .gitignore)."""
    pasta = os.path.join(RAIZ, nome)
    esp = set(esperado(nome))
    achado = []
    for raiz, pastas, arquivos in os.walk(pasta):
        for a in arquivos:
            rel = os.path.relpath(os.path.join(raiz, a), pasta).replace(os.sep, "/")
            if rel != ".gitignore" and rel not in esp:
                achado.append(rel)
    return sorted(achado)


def versao_atual():
    import re
    texto = io.open(os.path.join(SRC, "ufrj.dtx"), encoding="utf-8").read()
    m = re.search(r"\\def\\fileversion\{v?([^}]+)\}", texto)
    return m.group(1) if m else "x"


def zipar_raiz(diz=_diz):
    """Um .zip por distribuicao, na RAIZ do repositorio: dist-coppe.zip,
    dist-poli.zip e dist-biblatex.zip.

    Os arquivos vao na RAIZ do zip (sem pasta dentro), de modo que o .zip serve
    tanto para baixar quanto para subir no Overleaf (New Project > Upload
    Project toma a raiz do zip como raiz do projeto). E o par do folder dist-*/:
    a mesma entrega, uma aberta e uma fechada, e e versionado junto com elas.
    So fecha o que estiver em dia: se a dist tem arquivo fora da lista, avisa e
    manda rodar --montar.

    Side-effect: escreve/sobrescreve <raiz>/dist-*.zip."""
    ok = True
    for d in sorted(DISTRIBUICOES):
        if sobras(d):
            diz("   %s tem arquivo fora da lista -- rode --montar" % d)
            ok = False
            continue
        zipado = os.path.join(RAIZ, d + ".zip")
        pasta = os.path.join(RAIZ, d)
        if os.path.exists(zipado):
            os.remove(zipado)
        with zipfile.ZipFile(zipado, "w", zipfile.ZIP_DEFLATED) as z:
            for rel in esperado(d):
                z.write(os.path.join(pasta, *rel.split("/")), rel)
        diz("   %s.zip" % d)
        if d in ATUALIZACOES:
            zipar_atualizacao(d, diz)
    return ok


def zipar_atualizacao(nome, diz=_diz):
    """<raiz>/<dist>-atualiza.zip: so os arquivos da classe (ATUALIZACOES)."""
    zipado = os.path.join(RAIZ, nome + "-atualiza.zip")
    if os.path.exists(zipado):
        os.remove(zipado)
    leiame = io.open(LEIAME_ATUALIZACAO, encoding="utf-8").read()
    with zipfile.ZipFile(zipado, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in atualizacao(nome):
            z.write(os.path.join(RAIZ, nome, *rel.split("/")), rel)
        z.writestr(PASTA + "/ATUALIZACAO.md",
                   leiame.replace("@VERSAO@", versao_atual()).encode("utf-8"))
    diz("   %s-atualiza.zip" % nome)


def sincroniza_docs(diz=_diz):
    """Atualiza docs/pdfs/ (o site do GitHub Pages) com os PDFs das dist-*/manuais.

    O site le estes PDFs direto; depois de regenerar as distribuicoes, as copias
    do site tem de acompanhar. O mapa de cada arquivo esta em docs/pdfs/README.md.
    Nao mexe no index.html nem no CSS, que sao do autor.

    Side-effect: sobrescreve docs/pdfs/*.pdf."""
    if not os.path.isdir(DOCS_PDFS):
        diz("   docs/pdfs/ nao existe -- site do GitHub Pages ausente, pulado")
        return True
    ok = True
    n = 0
    for d, nomes in sorted(DOCS_FONTE.items()):
        for nome in nomes:
            fonte = os.path.join(RAIZ, d, "manuais", nome)
            if not os.path.exists(fonte):
                diz("   FALTOU %s/manuais/%s -- compile e monte antes" % (d, nome))
                ok = False
                continue
            shutil.copy2(fonte, os.path.join(DOCS_PDFS, nome))
            n += 1
    diz("   docs/pdfs/: %d PDF(s) atualizado(s)" % n)
    return ok


def pacote(diz=_diz):
    """Um .zip por distribuicao, em build/pacotes/, com uma pasta dentro."""
    versao = versao_atual()
    saida = os.path.join(BUILD, "pacotes")
    if not os.path.isdir(saida):
        os.makedirs(saida)
    ok = True
    for d in sorted(DISTRIBUICOES):
        if sobras(d):
            diz("   %s tem arquivo fora da lista -- rode --montar" % d)
            ok = False
            continue
        zipado = os.path.join(saida, "CoppeTeX-%s-%s.zip" % (d.replace("dist-", ""), versao))
        pasta = os.path.join(RAIZ, d)
        dentro = "CoppeTeX-%s-%s" % (d.replace("dist-", ""), versao)
        with zipfile.ZipFile(zipado, "w", zipfile.ZIP_DEFLATED) as z:
            for rel in esperado(d):
                z.write(os.path.join(pasta, *rel.split("/")), dentro + "/" + rel)
        diz("   %s" % os.path.relpath(zipado, RAIZ))
    return ok


# ---------------------------------------------------------------------------
# Os pacotes de envio (CTAN e Overleaf), que nao sao versionados
# ---------------------------------------------------------------------------
ZIP = {
    "ctan": CTAN_NOME + "-%s.zip",
    "overleaf": "CoppeTeX-overleaf-coppe-%s.zip",
}


def faltando_pacote(nome):
    """O que ainda nao existe para montar o pacote de envio `nome'."""
    falta = []
    for _, n, o in PACOTES[nome]["arquivos"]:
        if not os.path.exists(_origem(o)):
            falta.append("%s: %s (de %s/%s)" % (nome, n, o[0], o[1]))
    if nome == "ctan":
        for tdsdir, (_, n, o) in TDS:
            if not os.path.exists(_origem(o)):
                falta.append("%s: %s/%s (de %s/%s)"
                             % (nome, tdsdir, n, o[0], o[1]))
    return falta


def _carimba_versao(caminho, versao):
    """Troca @VERSAO@ pelo numero da versao, para ele nunca envelhecer no texto."""
    texto = io.open(caminho, encoding="utf-8").read()
    if "@VERSAO@" in texto:
        io.open(caminho, "w", encoding="utf-8", newline="").write(
            texto.replace("@VERSAO@", versao))


def _zipar(pasta, zipado, dentro=""):
    """Tudo o que esta em `pasta', num .zip, na ordem dos nomes."""
    with zipfile.ZipFile(zipado, "w", zipfile.ZIP_DEFLATED) as z:
        for raiz, _, arquivos in os.walk(pasta):
            for a in sorted(arquivos):
                caminho = os.path.join(raiz, a)
                rel = os.path.relpath(caminho, pasta).replace(os.sep, "/")
                z.write(caminho, (dentro + "/" + rel) if dentro else rel)


def _tds(base, versao, diz):
    """A arvore TDS do CTAN, num .zip DENTRO do pacote.

    O CTAN pede a arvore como um .zip so, e nao solta: quem instala descompacta
    o <pacote>.tds.zip na raiz de um texmf e roda o mktexlsr.
    """
    arvore = os.path.join(base, "_tds")
    if os.path.isdir(arvore):
        shutil.rmtree(arvore)
    for tdsdir, (_, n, o) in TDS:
        destino = os.path.join(arvore, *tdsdir.split("/"))
        if not os.path.isdir(destino):
            os.makedirs(destino)
        alvo = os.path.join(destino, n)
        shutil.copy2(_origem(o), alvo)
        if n.endswith(".md"):
            _carimba_versao(alvo, versao)
    _zipar(arvore, os.path.join(base, CTAN_NOME + ".tds.zip"))
    shutil.rmtree(arvore)
    diz("   %s/%s.tds.zip: %d arquivo(s)" % (CTAN_NOME, CTAN_NOME, len(TDS)))


def montar_pacote(nome, diz=_diz):
    """Monta build/<nome>/ e fecha o .zip de envio em build/pacotes/."""
    falta = faltando_pacote(nome)
    if falta:
        for f in falta:
            diz("   FALTOU  %s" % f)
        diz("   %s nao foi montado: compile antes (coppetex.bat --docs)" % nome)
        return False
    versao = versao_atual()
    raiz = os.path.join(BUILD, nome)
    if os.path.isdir(raiz):
        shutil.rmtree(raiz)
    dentro = PACOTES[nome]["dentro"]
    base = os.path.join(raiz, dentro) if dentro else raiz
    for sub, n, o in PACOTES[nome]["arquivos"]:
        destino = os.path.join(base, sub) if sub else base
        if not os.path.isdir(destino):
            os.makedirs(destino)
        alvo = os.path.join(destino, n)
        shutil.copy2(_origem(o), alvo)
        if n.endswith(".md"):
            _carimba_versao(alvo, versao)
    diz("   %s: %d arquivo(s)" % (nome, len(PACOTES[nome]["arquivos"])))
    if nome == "ctan":
        _tds(base, versao, diz)
    saida = os.path.join(BUILD, "pacotes")
    if not os.path.isdir(saida):
        os.makedirs(saida)
    zipado = os.path.join(saida, ZIP[nome] % versao)
    _zipar(raiz, zipado)
    diz("   %s" % os.path.relpath(zipado, RAIZ).replace(os.sep, "/"))
    return True


def main(argv):
    if "--ajuda" in argv or "-h" in argv:
        print(__doc__)
        return 0
    passos = [a for a in argv if a.startswith("--")]
    if "--conferir" in passos:
        falta = faltando()
        for nome in sorted(PACOTES):
            falta += faltando_pacote(nome)
        for f in falta:
            print("FALTA  " + f)
        return 1 if falta else 0
    tudo = not passos
    ok = True
    if tudo or "--regerar" in passos:
        ok = regerar() and ok
    # A norma NAO entra mais nas distribuicoes (ordem do autor 2026-11-05): a
    # conversao de src/normas so roda quando pedida de proposito, com --normas.
    if "--normas" in passos:
        ok = normas() and ok
    if tudo or "--montar" in passos:
        ok = montar() and ok
    if tudo or "--zip" in passos:
        ok = zipar_raiz() and ok
    if tudo or "--site" in passos:
        ok = sincroniza_docs() and ok
    if tudo or "--ctan" in passos:
        ok = montar_pacote("ctan") and ok
    if tudo or "--overleaf" in passos:
        ok = montar_pacote("overleaf") and ok
    if "--pacote" in passos:
        ok = pacote() and ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
