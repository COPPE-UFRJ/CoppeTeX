# -*- coding: utf-8 -*-
"""A rede de seguranca "nada muda", dos testes rtu22-nada-muda-*.py.

NAO e teste: o rodador so pega arquivos r<numero>-<apelido>. Cada rtu22-* chama
confere() com UM documento. Ate 16/12/2026 era um teste so, com os oito em fila:
levava uns 20 minutos no Windows, calado, com os outros nucleos parados. Em
arquivos separados os oito correm em paralelo, e a falha ja diz o documento.

Os recursos novos de um branch (\\ufrjsetup, errata, citacoes, atalhos de
ilustracao, familias de letra, tipos de documento) mexem em codigo que hoje
funciona: titulos, sumario, legendas, citacoes. A regra e que todo padrao
continua o de hoje. Este teste a cobra de um jeito so: compila os MESMOS
documentos com a classe de referencia e com a classe atual e compara as saidas.

DE ONDE VEM A REFERENCIA. Do git, sem numero de versao escrito aqui: e o ultimo
commit do master que o branch contem (git merge-base). Trouxe o master para o
branch, a referencia anda sozinha; nao ha copia congelada para lembrar de
trocar. O nome da versao, nas mensagens, e lido do \\fileversion daquele commit.

  * A variavel COPPETEX_REFERENCIA troca a referencia por outro commit, branch
    ou tag: COPPETEX_REFERENCIA=v5.0.
  * No proprio master, sem mudanca em src/, a referencia e a classe atual: nao
    ha o que comparar, e o teste diz que foi PULADO. Com uma mudanca ainda nao
    commitada, compara com o ultimo commit.
  * Fora de um clone do git (um .zip baixado), tambem e pulado, e diz por que.

O QUE SE COMPARA.

  * Da referencia saem a classe antiga E os documentos -- os exemplos dela, com o
    texto dela. Assim o que se compara e so a CLASSE: o exemplo novo, que
    demonstra os recursos novos, nao entra aqui.
  * A classe atual e a de build/ (SRC), gerada do .dtx de agora.
  * Cada documento passa pelo ciclo completo (pdflatex, biber, makeindex,
    pdflatex ate estabilizar) nas duas pastas.
  * Folha por folha: o numero de folhas; a sequencia de palavras; a posicao de
    cada palavra (tolerancia de 0,02 cm); e, por fragmento, o nome da fonte e o
    corpo. A hora da compilacao, que o colofao escreve, nao conta. O numero e a
    data da versao, que ele tambem escreve, sao os da referencia nos dois lados:
    "5.1" e mais curto do que "5.0.4", e o resto da linha andava.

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
import tarfile
import tempfile

from medidas import (SEM_TEX, CACHE, RAIZ, SEM_CACHE, SRC, PDFTOTEXT, PDFTOHTML,
                     relatar)

TOL = 0.02 / 2.54 * 72          # 0,02 cm em pontos
MAX_DIF = 10

# O que vem da CLASSE: e o que se troca na pasta "atual". Os .tex e as .bib
# ficam os da referencia.
DA_CLASSE_GLOB = ["*.cls", "ufrj*.sty", "ufrj.ist", "ufrj*.bbx", "ufrj*.cbx",
                  "ufrj*.dbx", "*-ufrj.lbx", "ufrj-lang-*.def"]

def rodar(cmd, pasta):
    return subprocess.run(cmd, cwd=pasta, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT)


# --- A referencia, lida do git ----------------------------------------------

def git(*args):
    """A saida (bytes) de um comando do git na raiz, ou None se ele falhar."""
    try:
        p = subprocess.run(["git", "-C", RAIZ] + list(args),
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    except OSError:
        return None
    return p.stdout if p.returncode == 0 else None


def commit(nome):
    saida = git("rev-parse", "--verify", "--quiet", nome + "^{commit}")
    return saida.decode().strip() if saida else None


def pular(motivo):
    print("pulado: " + motivo)
    sys.exit(0)


def acha_referencia():
    """O commit com que a classe atual e comparada."""
    pedida = os.environ.get("COPPETEX_REFERENCIA")
    if pedida:
        achado = commit(pedida)
        if not achado:
            relatar(["COPPETEX_REFERENCIA=%s: o git nao conhece" % pedida])
        return achado
    if commit("HEAD") is None:
        pular("aqui nao ha clone do git, de onde sai a versao de referencia")
    melhor = None
    # O master local pode estar atras do publicado, ou o contrario: vale o que
    # der a base mais nova.
    for ramo in ("refs/heads/master", "refs/remotes/origin/master"):
        base = git("merge-base", "HEAD", ramo) if commit(ramo) else None
        base = base.decode().strip() if base else None
        if base and (melhor is None or
                     git("merge-base", "--is-ancestor", melhor, base) is not None):
            melhor = base
    if melhor is None:
        pular("este clone nao tem o master, de onde sai a versao de referencia")
    return melhor


def versao(dtx):
    m = re.search(r"\\def\\fileversion\{v?([^}]*)\}", dtx)
    return m.group(1) if m else "?"


def tl_antigo(pasta):
    if os.environ.get("COPPETEX_TL_ANTIGO"):
        p = os.path.join(pasta, "ufrj.cbx")
        if os.path.exists(p):
            s = io.open(p, encoding="utf-8").read()
            io.open(p, "w", encoding="utf-8").write(
                s.replace("uniquename=minyearfull", "uniquename=minfull"))


def prepara_referencia(sha, ref, pasta):
    """Gera em pasta a classe e os documentos do commit sha."""
    pacote = git("archive", "--format=tar", sha, "src")
    if pacote is None:
        relatar(["o git nao entregou src/ do commit %s" % sha])
    bruto = tempfile.mkdtemp(prefix="rtu22-src-")
    try:
        with tarfile.open(fileobj=io.BytesIO(pacote)) as tar:
            tar.extractall(bruto)
        fonte = os.path.join(bruto, "src")
        for f in os.listdir(fonte):
            if f.endswith((".dtx", ".ins")):
                shutil.copy(os.path.join(fonte, f), pasta)
        # ufrj.ins primeiro: os das unidades contam com o que ele gera.
        inss = sorted((f for f in os.listdir(pasta) if f.endswith(".ins")),
                      key=lambda f: (f != "ufrj.ins", f))
        for ins in inss:
            r = rodar(["pdflatex", "-interaction=nonstopmode", ins], pasta)
            if r.returncode != 0:
                relatar(["a referencia %s nao gerou: %s" % (ref, ins)])
        shutil.copytree(os.path.join(fonte, "logos"),
                        os.path.join(pasta, "logos"))
        # Os modelos inicio incluem capitulos/ e imagens/. Os capitulos saem
        # soltos do .ins; quais sao, dizem os proprios modelos.
        capitulos = os.path.join(pasta, "capitulos")
        os.makedirs(capitulos, exist_ok=True)
        for modelo in glob.glob(os.path.join(pasta, "inicio*.tex")):
            texto = io.open(modelo, encoding="utf-8").read()
            for c in re.findall(r"capitulos/([\w-]+)", texto):
                solto = os.path.join(pasta, c + ".tex")
                if os.path.exists(solto):
                    shutil.move(solto, capitulos)
        imagens = os.path.join(fonte, "modelo", "imagens")
        if os.path.isdir(imagens):
            shutil.copytree(imagens, os.path.join(pasta, "imagens"))
    finally:
        shutil.rmtree(bruto, ignore_errors=True)
    tl_antigo(pasta)


def iguala_versao(ref, pasta):
    """Poe na classe atual o numero e a data da versao da classe de referencia."""
    def le(onde):
        return io.open(os.path.join(onde, "ufrj.cls"), encoding="utf-8").read()
    velha, nova = le(ref), le(pasta)
    for macro in ("fileversion", "filedate"):
        padrao = re.compile(r"(\\def\\%s)\{([^}]*)\}" % macro)
        achado = padrao.search(velha)
        if not achado or not padrao.search(nova):
            relatar(["nao achei o \\%s no ufrj.cls: sem ele, a troca de versao "
                     "passa por mudanca da classe" % macro])
        valor = achado.group(2)
        nova = padrao.sub(lambda m: "%s{%s}" % (m.group(1), valor), nova, count=1)
    io.open(os.path.join(pasta, "ufrj.cls"), "w", encoding="utf-8").write(nova)


def prepara_atual(ref, pasta):
    shutil.copytree(ref, pasta)
    for g in DA_CLASSE_GLOB:
        for origem in glob.glob(os.path.join(SRC, g)):
            shutil.copy(origem, pasta)
    iguala_versao(ref, pasta)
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


def compara(nome, ref, pdf_ref, pdf_atual):
    difs = []
    if not os.path.exists(pdf_ref):
        return ["%s: a referencia %s nao compilou" % (nome, ref)]
    if not os.path.exists(pdf_atual):
        return ["%s: nao compilou com a classe atual" % nome]
    a, b = palavras(pdf_ref), palavras(pdf_atual)
    if len(a) != len(b):
        difs.append("%s: %d folhas na %s, %d agora" % (nome, len(a), ref, len(b)))
    for n, (fa, fb) in enumerate(zip(a, b), 1):
        if [w[0] for w in fa] != [w[0] for w in fb]:
            for k, (wa, wb) in enumerate(zip(fa, fb)):
                if wa[0] != wb[0]:
                    difs.append("%s folha %d, palavra %d: %r na %s, %r agora"
                                % (nome, n, k + 1, wa[0], ref, wb[0]))
                    break
            else:
                difs.append("%s folha %d: %d palavras na %s, %d agora"
                            % (nome, n, len(fa), ref, len(fb)))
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


def pdf_da_referencia(sha, nome, pasta):
    """O PDF do documento com a classe de referencia, e se ele veio do cache.

    A referencia e um commit, que nao muda: compila-la uma vez basta, ate o
    master andar. O que pode mudar e o TeX da maquina, e por isso quem chama
    recompila a referencia antes de acusar uma diferenca achada contra o cache.
    """
    guardado = os.path.join(CACHE, "nada-muda-%s-%s%s.pdf" % (
        sha, nome, "-tl" if os.environ.get("COPPETEX_TL_ANTIGO") else ""))
    if not SEM_CACHE and os.path.exists(guardado):
        return guardado, True
    return compila_referencia(nome, pasta, guardado), False


def compila_referencia(nome, pasta, guardado):
    pdf = compila(pasta, nome)
    if os.path.exists(pdf) and not SEM_CACHE:
        # Copia com outro nome e troca: dois testes podem gravar juntos.
        os.makedirs(CACHE, exist_ok=True)
        provisorio = "%s.%d" % (guardado, os.getpid())
        shutil.copy(pdf, provisorio)
        os.replace(provisorio, guardado)
    return pdf


def confere(nome):
    """Compara UM documento da referencia nas duas classes, e sai com o veredito."""
    sha = acha_referencia()
    dtx = (git("show", sha + ":src/ufrj.dtx") or b"").decode("utf-8", "replace")
    ref = "%s (%s)" % (versao(dtx), sha[:7])
    if not os.environ.get("COPPETEX_REFERENCIA") and \
            git("diff", "--quiet", sha, "--", "src") is not None:
        pular("src/ e igual ao da referencia %s; nada a comparar" % ref)
    print("referencia: CoppeTeX %s" % ref)

    base = tempfile.mkdtemp(prefix="rtu22-")
    try:
        velha = os.path.join(base, "ref")
        atual = os.path.join(base, "atual")
        os.makedirs(velha)
        prepara_referencia(sha, ref, velha)
        if not os.path.exists(os.path.join(velha, nome + ".tex")):
            pular("a referencia %s nao tem o %s" % (ref, nome))
        prepara_atual(velha, atual)
        pdf_atual = compila(atual, nome)
        pdf_ref, do_cache = pdf_da_referencia(sha, nome, velha)
        if not os.path.exists(pdf_ref) and not os.path.exists(pdf_atual):
            # Nenhum dos dois compila: e o TeX desta maquina (falta pacote), e
            # nao a classe. No MiKTeX do projeto todos compilam. Um documento
            # so pulado e aviso; se nenhum compilar, o rodador reprova.
            pular("%s %s %s neste TeX" % (nome, SEM_TEX, ref))
        difs = compara(nome, ref, pdf_ref, pdf_atual)
        if difs and do_cache:
            print("diferenca contra a referencia do cache: recompilando-a")
            difs = compara(nome, ref, compila_referencia(nome, velha, pdf_ref),
                           pdf_atual)
    finally:
        if not os.environ.get("MANTER_PROVA"):
            shutil.rmtree(base, ignore_errors=True)
    relatar(difs[:MAX_DIF])
