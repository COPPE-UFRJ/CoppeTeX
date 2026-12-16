# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.1.

BUG: (pedido de 2026-12-16, sem defeito anterior) nao havia como atualizar a classe numa tese em andamento sem escolher os arquivos a mao: a distribuicao inteira, aberta por cima, apaga os capitulos e o referencias.bib do aluno.

Sem compilar, para cada unidade:
  1. nada que e do aluno vai no .zip de atualizacao;
  2. tudo o que a classe precisa vai: a lista e a dist-* menos o que e do aluno
     ou so para ler;
  3. aberto por cima de um trabalho escrito, o .zip troca a classe velha e deixa
     o texto, as referencias e o README do aluno como estavam.
"""
import io
import os
import shutil
import sys
import tempfile
import zipfile

from medidas import RAIZ, relatar

sys.path.insert(0, os.path.join(RAIZ, "tools"))
import distribuicoes as dist  # noqa: E402

DO_ALUNO = ("README.md", "COPYING.txt", "referencias.bib", "exemplo.bib")
PASTAS_DO_ALUNO = ("capitulos/", "imagens/", "manuais/", "exemplos/")


def do_aluno(rel):
    return (rel in DO_ALUNO or rel.startswith(PASTAS_DO_ALUNO)
            or ("/" not in rel and rel.endswith(".tex")))


def ler(caminho):
    with io.open(caminho, "rb") as f:
        return f.read()


problemas = []
raiz_de_verdade = dist.RAIZ
for nome in sorted(dist.ATUALIZACOES):
    lista = dist.atualizacao(nome)
    for rel in lista:
        if do_aluno(rel):
            problemas.append("%s: leva %s, que e do aluno" % (nome, rel))
    for rel in dist.esperado(nome):
        if not do_aluno(rel) and rel not in lista:
            problemas.append("%s: falta %s" % (nome, rel))

    base = tempfile.mkdtemp(prefix="rtu34-")
    try:
        shutil.copytree(os.path.join(raiz_de_verdade, nome), os.path.join(base, nome))
        dist.RAIZ = base
        dist.zipar_atualizacao(nome, diz=lambda *a: None)
        tese = os.path.join(base, "tese")
        shutil.copytree(os.path.join(base, nome), tese)
        meus = [r for r in dist.esperado(nome) if do_aluno(r)]
        for rel in dist.esperado(nome):
            marca = b"TEXTO DO ALUNO" if do_aluno(rel) else b"CLASSE VELHA"
            with io.open(os.path.join(tese, *rel.split("/")), "wb") as f:
                f.write(marca)
        with zipfile.ZipFile(os.path.join(base, nome + "-atualiza.zip")) as z:
            z.extractall(tese)
        for rel in meus:
            if ler(os.path.join(tese, *rel.split("/"))) != b"TEXTO DO ALUNO":
                problemas.append("%s: apagou %s do aluno" % (nome, rel))
        for rel in lista:
            partes = rel.split("/")
            if ler(os.path.join(tese, *partes)) != ler(os.path.join(base, nome, *partes)):
                problemas.append("%s: nao trocou %s" % (nome, rel))
        leiame = os.path.join(tese, "coppetex", "ATUALIZACAO.md")
        if not os.path.exists(leiame) or b"@VERSAO@" in ler(leiame):
            problemas.append("%s: sem instrucoes, ou sem a versao nelas" % nome)
    finally:
        dist.RAIZ = raiz_de_verdade
        shutil.rmtree(base, ignore_errors=True)

relatar(problemas)
