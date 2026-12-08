# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.0.1.

BUG: (pedido de 2026-12-08, sem defeito anterior) a folha adicional so tinha um lugar, logo depois da folha de rosto; agora tem tres, por opcao de classe.

PEDIDO (2026-12-08): a folha adicional -- a da ficha catalografica e da Coleta
CAPES -- tem tres lugares na classe ufrj: logo depois da folha de rosto (o
padrao, folhaadicional/capesform), depois da ultima pagina
(folhaadicionalnofim/endcapesform) ou em lugar nenhum
(semfolhaadicional/nocapesform). Como o \ProcessOptions da classe nao segue a
ordem do autor, duas opcoes juntas valem pela mais restritiva (sem, fim,
inicio), com aviso. Os exames nunca levam a folha.

Cobra, com o aviso do Registro desligado (semaviso) para isolar a folha:

1. padrao e capesform: a folha adicional e a folha 3 (capa, rosto, adicional);
2. folhaadicionalnofim e endcapesform: a folha adicional e a ULTIMA, e a
   folha 3 ja e a de aprovacao;
3. semfolhaadicional e nocapesform: nenhuma folha traz a ficha;
4. [folhaadicional,folhaadicionalnofim]: vale o fim, com aviso no .log;
5. dscexam com folhaadicionalnofim: nenhuma folha adicional.
"""
from medidas import Documento, relatar

FICHA = "Espaço reservado à ficha catalográfica"
CORPO = r"\chapter{Um}Texto."
problemas = []


def onde(opcoes):
    with Documento(opcoes=opcoes + ",semaviso", corpo=CORPO) as d:
        if not d.ok:
            problemas.append("[%s] nao compilou: %s" % (opcoes, d.erros_do_log()))
            return None, None
        return d.paginas_com(FICHA), d.n_paginas()


for op in ("dsc", "dsc,capesform"):
    pgs, n = onde(op)
    if pgs is not None and pgs != [3]:
        problemas.append("[%s] a ficha deveria estar so na folha 3, logo depois da "
                         "folha de rosto; esta em %s" % (op, pgs))

for op in ("dsc,folhaadicionalnofim", "dsc,endcapesform",
           "dsc,folhaadicional,folhaadicionalnofim"):
    pgs, n = onde(op)
    if pgs is not None and pgs != [n]:
        problemas.append("[%s] a ficha deveria estar so na ultima folha (%d); esta "
                         "em %s" % (op, n, pgs))

for op in ("dsc,semfolhaadicional", "dsc,nocapesform",
           "dscexam,folhaadicionalnofim"):
    pgs, n = onde(op)
    if pgs:
        problemas.append("[%s] nao deveria haver folha adicional; a ficha esta em %s"
                         % (op, pgs))

with Documento(opcoes="dsc,folhaadicional,folhaadicionalnofim,semaviso",
               corpo=CORPO) as d:
    if d.ok and "Mais de um lugar pedido para a folha adicional" not in d.log:
        problemas.append("duas opcoes de lugar juntas deveriam deixar um aviso no .log")

relatar(problemas)
