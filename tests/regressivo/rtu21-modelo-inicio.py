# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.0.1.

BUG: (pedido de 2026-12-08, sem defeito anterior) nao havia um modelo arrumado em pastas por onde o aluno comecasse; agora ha o iniciomsc.tex, o iniciodsc.tex e o iniciottc.tex.

Monta cada modelo como ele vai na distribuicao -- o documento principal e o
referencias.bib na raiz, os capitulos em capitulos/ e a figura em imagens/,
pelas listas do tools/distribuicoes.py -- e compila com o biber. Cobra:

1. compila, sem referencia nem citacao indefinida;
2. os cinco capitulos, o apendice e o anexo estao no sumario;
3. a figura de imagens/ entrou (a Lista de figuras tem a Figura 1);
4. na COPPE, a ultima folha e o aviso do Registro; na Poli, nao ha aviso;
5. o titulo e o autor do modelo estao na capa;
6. capitulos, apendice e anexo entram com \\include, que abre folha nova, e
   nao com \\input (5.0.2).
"""
import io
import os
import shutil
import subprocess
import sys
import tempfile

from medidas import RAIZ, SRC, normaliza, relatar

sys.path.insert(0, os.path.join(RAIZ, "tools"))
import distribuicoes  # noqa: E402

AVISO = "Coleta Capes. Esta folha"
problemas = []


def rodar(cmd, pasta):
    amb = dict(os.environ)
    for var in ("TEXINPUTS", "BIBINPUTS"):
        amb[var] = pasta + os.pathsep + SRC + os.pathsep + \
            os.path.join(SRC, "logos") + os.pathsep
    return subprocess.run(cmd, cwd=pasta, env=amb, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT)


def texto(pdf, pg=None):
    cmd = ["pdftotext", "-layout"]
    if pg:
        cmd += ["-f", str(pg), "-l", str(pg)]
    out = subprocess.run(cmd + [pdf, "-"], stdout=subprocess.PIPE).stdout
    return out.decode("utf-8", "replace")


def paginas(pdf):
    out = subprocess.run(["pdfinfo", pdf], stdout=subprocess.PIPE).stdout.decode()
    for l in out.splitlines():
        if l.startswith("Pages:"):
            return int(l.split()[1])
    return 0


def monta(principal, pasta):
    shutil.copy(os.path.join(SRC, principal), pasta)
    shutil.copy(os.path.join(SRC, "referencias.bib"), pasta)
    os.makedirs(os.path.join(pasta, "capitulos"))
    for n in distribuicoes.CAPITULOS:
        shutil.copy(os.path.join(SRC, n), os.path.join(pasta, "capitulos"))
    os.makedirs(os.path.join(pasta, "imagens"))
    for n in distribuicoes.IMAGENS:
        shutil.copy(os.path.join(RAIZ, "src", "modelo", "imagens", n),
                    os.path.join(pasta, "imagens"))


for principal, coppe, autor in (("iniciomsc.tex", True, "JOSÉ DA SILVA"),
                                ("iniciodsc.tex", True, "CHRIS SILVA"),
                                ("iniciottc.tex", False, "JOSÉ DA SILVA")):
    stem = principal[:-4]
    fonte = io.open(os.path.join(SRC, principal), encoding="utf-8").read()
    if "\\input{capitulos/" in fonte or fonte.count("\\include{capitulos/") != 7:
        problemas.append("[%s] os 7 arquivos de capitulos/ deviam entrar com "
                         "\\include" % principal)
    pasta = tempfile.mkdtemp(prefix="coppe-inicio-")
    try:
        monta(principal, pasta)
        tex = principal
        r = rodar(["pdflatex", "-interaction=nonstopmode", tex], pasta)
        rodar(["biber", stem], pasta)
        for _ in range(2):
            r = rodar(["pdflatex", "-interaction=nonstopmode", tex], pasta)
        pdf = os.path.join(pasta, stem + ".pdf")
        log = io.open(os.path.join(pasta, stem + ".log"), encoding="utf-8",
                      errors="replace").read()
        if r.returncode != 0 or not os.path.exists(pdf):
            problemas.append("[%s] nao compilou" % principal)
            continue
        if "undefined" in log and ("Reference" in log or "Citation" in log):
            for l in log.splitlines():
                if "undefined" in l and ("Reference" in l or "Citation" in l):
                    problemas.append("[%s] %s" % (principal, l.strip()))
                    break
        tudo = normaliza(texto(pdf))
        for cap in ("introducao", "fundamentacao teorica", "teoria e artefato",
                    "avaliacao", "conclusao", "protocolo da avaliacao",
                    "enunciado do problema de referencia"):
            if cap not in tudo:
                problemas.append("[%s] falta %r no documento" % (principal, cap))
        if "figura 1" not in tudo:
            problemas.append("[%s] a figura de imagens/ nao entrou" % principal)
        capa = normaliza(texto(pdf, 1))
        if normaliza("TEORIA E ARTEFATO PARA RESOLVER PROBLEMAS DIFÍCEIS") not in capa \
                or normaliza(autor) not in capa:
            problemas.append("[%s] a capa nao traz o titulo e o autor do modelo"
                             % principal)
        n = paginas(pdf)
        ultima = normaliza(texto(pdf, n))
        tem_aviso = normaliza(AVISO) in ultima
        if coppe and not tem_aviso:
            problemas.append("[%s] a ultima folha (%d) deveria ser o aviso do Registro"
                             % (principal, n))
        if not coppe and normaliza(AVISO) in tudo:
            problemas.append("[%s] o aviso do Registro e da COPPE e saiu na Poli"
                             % principal)
    finally:
        if not os.environ.get("MANTER_PROVA"):
            shutil.rmtree(pasta, ignore_errors=True)

relatar(problemas)
