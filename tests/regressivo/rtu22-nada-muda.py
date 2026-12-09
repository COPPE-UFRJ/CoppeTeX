# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.1 (branch ideando).

BUG: (rede de seguranca, sem defeito anterior) um documento que nao usa nenhum recurso novo tem de sair identico ao da 5.0.2 -- mesmas paginas, palavras, posicoes e fontes.

Os recursos novos do branch ideando (\\ufrjsetup, errata, citacoes, atalhos de
ilustracao, familias de letra, tipos de documento) mexem em codigo que hoje
funciona: titulos, sumario, legendas, citacoes. A regra do branch e que todo
padrao continua o de hoje. Este teste a cobra de um jeito so: compila os MESMOS
documentos com a classe da 5.0.2 e com a classe atual e compara as saidas.

  * A 5.0.2 vem de referencia-5.0.2/: copia congelada dos .dtx e .ins. Dali saem
    a classe antiga E os documentos -- os exemplos da 5.0.2, com o texto da
    5.0.2. Assim o que se compara e so a CLASSE: o exemplo novo, que demonstra os
    recursos novos, nao entra aqui.
  * A classe atual e a de build/ (SRC), gerada do .dtx de agora.
  * Cada documento passa pelo ciclo completo (pdflatex, biber, makeindex,
    pdflatex ate estabilizar) nas duas pastas.
  * Compara, folha por folha: o numero de folhas; a sequencia de palavras; a
    posicao de cada palavra (tolerancia de 0,02 cm); e, por fragmento, o nome da
    fonte e o corpo.

A falha lista as primeiras diferencas, com o documento, a folha e a palavra.

Com COPPETEX_TL_ANTIGO=1 no ambiente (TeX Live 2023 com biblatex 3.19, so para
rodar fora do MiKTeX), as duas arvores trocam uniquename=minyearfull por
minfull, que esse biblatex nao conhece; a comparacao continua justa porque a
troca e a mesma dos dois lados.
"""
import glob
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile

from medidas import RAIZ, SRC, PDFTOTEXT, PDFTOHTML, relatar

REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "referencia-5.0.2")
TOL = 0.02 / 2.54 * 72          # 0,02 cm em pontos
MAX_DIF = 10

# Os documentos da 5.0.2 comparados. Os da COPPE e da Poli, completo e minimo,
# dois idiomas, e os modelos inicio (que incluem capitulos/).
DOCS = ["coppe-max-exemplo", "coppe-min-exemplo", "poli-max-exemplo",
        "poli-min-exemplo", "example_en", "example_es",
        "iniciomsc", "iniciottc"]
CAPITULOS = ["introducao", "fundamentacao", "proposta", "avaliacao",
             "conclusao", "apendice", "anexo"]
# O que vem da CLASSE: e o que se troca na pasta "atual".
DA_CLASSE = ["ufrj.cls", "ufrj-coppe.sty", "ufrj-poli.sty", "coppe.cls",
             "poli.cls", "ufrj.ist"]
DA_CLASSE_GLOB = ["ufrj*.bbx", "ufrj*.cbx", "ufrj*.dbx", "*-ufrj.lbx",
                  "ufrj-lang-*.def"]

problemas = []


def rodar(cmd, pasta):
    return subprocess.run(cmd, cwd=pasta, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT)


def tl_antigo(pasta):
    if os.environ.get("COPPETEX_TL_ANTIGO"):
        p = os.path.join(pasta, "ufrj.cbx")
        if os.path.exists(p):
            s = io.open(p, encoding="utf-8").read()
            io.open(p, "w", encoding="utf-8").write(
                s.replace("uniquename=minyearfull", "uniquename=minfull"))


def prepara_referencia(pasta):
    for f in os.listdir(REF):
        if f.endswith((".dtx", ".ins")):
            shutil.copy(os.path.join(REF, f), pasta)
    for ins in ("ufrj.ins", "ufrj-coppe.ins", "ufrj-poli.ins"):
        r = rodar(["pdflatex", "-interaction=nonstopmode", ins], pasta)
        if r.returncode != 0:
            relatar(["a referencia 5.0.2 nao gerou: %s" % ins])
    shutil.copytree(os.path.join(RAIZ, "src", "logos"), os.path.join(pasta, "logos"))
    # Os modelos inicio incluem capitulos/ e imagens/.
    os.makedirs(os.path.join(pasta, "capitulos"))
    for c in CAPITULOS:
        shutil.move(os.path.join(pasta, c + ".tex"), os.path.join(pasta, "capitulos"))
    shutil.copytree(os.path.join(RAIZ, "src", "modelo", "imagens"),
                    os.path.join(pasta, "imagens"))
    tl_antigo(pasta)


def prepara_atual(ref, pasta):
    shutil.copytree(ref, pasta)
    nomes = list(DA_CLASSE)
    for g in DA_CLASSE_GLOB:
        nomes += [os.path.basename(p) for p in glob.glob(os.path.join(SRC, g))]
    for n in nomes:
        origem = os.path.join(SRC, n)
        if os.path.exists(origem):
            shutil.copy(origem, os.path.join(pasta, n))
    tl_antigo(pasta)


def compila(pasta, nome):
    tex = nome + ".tex"
    r = rodar(["pdflatex", "-interaction=nonstopmode", tex], pasta)
    if os.path.exists(os.path.join(pasta, nome + ".bcf")):
        rodar(["biber", nome], pasta)
    ist = os.path.join(pasta, "ufrj.ist")
    for ext, saida in (("abx", "lab"), ("syx", "los"), ("sgx", "lsg"),
                       ("gsx", "lgs")):
        if os.path.exists(os.path.join(pasta, nome + "." + ext)):
            rodar(["makeindex", "-q", "-s", ist, "-o", nome + "." + saida,
                   nome + "." + ext], pasta)
    if os.path.exists(os.path.join(pasta, nome + ".idx")):
        rodar(["makeindex", "-q", nome + ".idx"], pasta)
    for _ in range(4):
        r = rodar(["pdflatex", "-interaction=nonstopmode", tex], pasta)
        log = io.open(os.path.join(pasta, nome + ".log"), encoding="utf-8",
                      errors="replace").read()
        if "(re)run Biber" in log:
            rodar(["biber", nome], pasta)
            continue
        if "Rerun" not in log and "rode LaTeX de novo" not in log:
            break
    return os.path.join(pasta, nome + ".pdf")


PALAVRA = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" '
                     r'yMax="([\d.]+)">(.*?)</word>')
PAGINA = re.compile(r"<page\b")


def palavras(pdf):
    """Lista de folhas; cada folha, lista de (texto, x, y)."""
    out = subprocess.run([PDFTOTEXT, "-bbox", pdf, "-"], stdout=subprocess.PIPE
                         ).stdout.decode("utf-8", "replace")
    folhas = []
    for bloco in PAGINA.split(out)[1:]:
        folhas.append([(HORA.sub("HH:MM", m.group(5)), float(m.group(1)),
                        float(m.group(2)))
                       for m in PALAVRA.finditer(bloco)])
    return folhas


# O colofao diz a hora da compilacao ("as 03:38,"), e as duas versoes nao
# compilam no mesmo minuto: a hora nao e diferenca da classe.
HORA = re.compile(r"^\d{1,2}:\d{2}(?=,?$)")


FONTE = re.compile(r'<fontspec id="(\d+)" size="([\d.]+)" family="([^"]*)"')
TEXTO = re.compile(r'<text [^>]*font="(\d+)"[^>]*>(.*?)</text>')


def fontes(pdf):
    """Por folha, a sequencia de (familia, corpo) de cada fragmento de texto."""
    d = tempfile.mkdtemp(prefix="rtu22-xml-")
    try:
        subprocess.run([PDFTOHTML, "-xml", "-i", "-q", pdf,
                        os.path.join(d, "x")], stdout=subprocess.PIPE)
        xml = io.open(os.path.join(d, "x.xml"), encoding="utf-8",
                      errors="replace").read()
    finally:
        shutil.rmtree(d, ignore_errors=True)
    especie = dict((m.group(1), (m.group(3), m.group(2)))
                   for m in FONTE.finditer(xml))
    folhas = []
    for bloco in re.split(r"<page\b", xml)[1:]:
        folhas.append([especie.get(m.group(1)) for m in TEXTO.finditer(bloco)])
    return folhas


def compara(nome, pdf_ref, pdf_atual):
    difs = []
    if not os.path.exists(pdf_ref) and not os.path.exists(pdf_atual):
        # Nenhum dos dois compila: e o TeX desta maquina (falta pacote), nao a
        # classe. Avisa e segue; no MiKTeX do projeto todos compilam.
        print("pulado: %s nao compila nem com a 5.0.2 neste TeX" % nome)
        return []
    if not os.path.exists(pdf_ref):
        return ["%s: a referencia 5.0.2 nao compilou" % nome]
    if not os.path.exists(pdf_atual):
        return ["%s: nao compilou com a classe atual" % nome]
    a, b = palavras(pdf_ref), palavras(pdf_atual)
    if len(a) != len(b):
        difs.append("%s: %d folhas na 5.0.2, %d agora" % (nome, len(a), len(b)))
    for n, (fa, fb) in enumerate(zip(a, b), 1):
        if [w[0] for w in fa] != [w[0] for w in fb]:
            for k, (wa, wb) in enumerate(zip(fa, fb)):
                if wa[0] != wb[0]:
                    difs.append("%s folha %d, palavra %d: %r na 5.0.2, %r agora"
                                % (nome, n, k + 1, wa[0], wb[0]))
                    break
            else:
                difs.append("%s folha %d: %d palavras na 5.0.2, %d agora"
                            % (nome, n, len(fa), len(fb)))
            continue
        for wa, wb in zip(fa, fb):
            if abs(wa[1] - wb[1]) > TOL or abs(wa[2] - wb[2]) > TOL:
                difs.append("%s folha %d: %r saiu de (%.2f, %.2f) para "
                            "(%.2f, %.2f) pt" % (nome, n, wa[0], wa[1], wa[2],
                                                 wb[1], wb[2]))
                break
    if not difs:
        fa, fb = fontes(pdf_ref), fontes(pdf_atual)
        for n, (xa, xb) in enumerate(zip(fa, fb), 1):
            if xa != xb:
                difs.append("%s folha %d: as fontes dos fragmentos mudaram"
                            % (nome, n))
                break
    return difs


base = tempfile.mkdtemp(prefix="rtu22-")
try:
    ref = os.path.join(base, "ref")
    atual = os.path.join(base, "atual")
    os.makedirs(ref)
    prepara_referencia(ref)
    prepara_atual(ref, atual)
    for nome in DOCS:
        if not os.path.exists(os.path.join(ref, nome + ".tex")):
            problemas.append("%s: a referencia nao tem o documento" % nome)
            continue
        difs = compara(nome, compila(ref, nome), compila(atual, nome))
        problemas += difs[:MAX_DIF]
finally:
    if not os.environ.get("MANTER_PROVA"):
        shutil.rmtree(base, ignore_errors=True)

relatar(problemas)
