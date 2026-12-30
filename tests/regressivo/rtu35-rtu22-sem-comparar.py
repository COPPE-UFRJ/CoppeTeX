# -*- coding: utf-8 -*-
"""Teste das ferramentas da CoppeTeX.

BUG: (ferramentas) com o rtu22 dividido em oito, um TeX em que nenhum documento compila fazia os oito se declararem pulados, e a suite terminava com sucesso sem ter comparado nada. O rtu22 de um arquivo so reprovava esse caso.

Cobra a regra do rodador (nada_comparado), sem compilar nada: reprova quando
nenhum documento foi comparado por falta do TeX, e so entao.
"""
import importlib.util
import io
import os

from medidas import SEM_TEX, relatar

AQUI = os.path.dirname(os.path.abspath(__file__))
espec = importlib.util.spec_from_file_location(
    "run_regressivo", os.path.join(AQUI, "run-regressivo.py"))
rodador = importlib.util.module_from_spec(espec)
espec.loader.exec_module(rodador)

TEX = ["pulado: x %s 5.1 (abc) neste TeX" % SEM_TEX]
IGUAL = ["pulado: src/ e igual ao da referencia 5.1; nada a comparar"]
AUSENTE = ["pulado: a referencia 5.1 nao tem o x"]
A, B, OUTRO = "rtu22-nada-muda-a.py", "rtu22-nada-muda-b.py", "rtu31-x.py"

casos = [
    ("nenhum compila", [(A, [], TEX), (B, [], TEX), (OUTRO, [], [])], True),
    ("um nao compila e o outro nao existe na referencia",
     [(A, [], TEX), (B, [], AUSENTE)], True),
    ("um nao compila e o outro foi comparado", [(A, [], TEX), (B, [], [])], False),
    ("um nao compila e o outro falhou", [(A, [], TEX), (B, ["dif"], [])], False),
    ("classe igual a da referencia", [(A, [], IGUAL), (B, [], IGUAL)], False),
    ("todos comparados", [(A, [], []), (B, [], [])], False),
    ("rodada sem rtu22", [(OUTRO, [], [])], False),
]
problemas = ["%s: esperado %s, saiu %s" % (nome, quer, not quer)
             for nome, dados, quer in casos
             if bool(rodador.nada_comparado(dados)) != quer]

# O texto que o rodador procura e o que o rtu22 escreve.
fonte = io.open(os.path.join(AQUI, "nada_muda.py"), encoding="utf-8").read()
if "SEM_TEX, ref)" not in fonte:
    problemas.append("nada_muda.py nao usa mais o SEM_TEX: o rodador nao o reconhece")

relatar(problemas)
