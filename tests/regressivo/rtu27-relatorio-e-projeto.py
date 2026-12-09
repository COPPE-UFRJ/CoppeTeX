# -*- coding: utf-8 -*-
"""Teste da CoppeTeX 5.1 (branch ideando).

BUG: (recurso novo, sem defeito anterior) os tipos relatorio (NBR 10719) e mscprojeto/dscprojeto (NBR 15287): natureza propria e nenhuma folha de aprovacao.

Cobra:

1. relatorio com \\reportnumber{ES-123/2026}: a folha de rosto diz
   "Relatorio Tecnico ES-123/2026 do Programa de Pos-Graduacao em", sem
   "requisito parcial", e nao ha "Aprovado por";
2. mscprojeto: "Projeto de Pesquisa de Mestrado apresentado ao Programa", e
   nao ha folha de aprovacao;
3. dscprojeto: o mesmo, de Doutorado;
4. nenhum dos tres tem a folha adicional (ficha).
"""
from medidas import Documento, relatar, normaliza

problemas = []
for tipo, esperado in (("relatorio", "relatorio tecnico es-123/2026 do programa de pos-graduacao em"),
                       ("mscprojeto", "projeto de pesquisa de mestrado apresentado ao programa"),
                       ("dscprojeto", "projeto de pesquisa de doutorado apresentado ao programa")):
    with Documento(opcoes=tipo, pre="", corpo=r"\chapter{Um}Texto.",
                   pacotes=r"\reportnumber{ES-123/2026}") as d:
        if not d.ok:
            problemas.append("[%s] nao compilou: %s" % (tipo, d.erros_do_log()))
            continue
        t = normaliza(d.texto())
        if esperado not in t:
            problemas.append("[%s] faltou a natureza %r" % (tipo, esperado))
        if "aprovad" in t:
            problemas.append("[%s] nao deveria haver folha de aprovacao" % tipo)
        if tipo == "relatorio" and "requisito parcial" in t:
            problemas.append("[relatorio] nao confere grau: sem 'requisito parcial'")
        if "ficha catalografica" in t:
            problemas.append("[%s] nao deveria haver folha adicional" % tipo)

relatar(problemas)
