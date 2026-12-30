# Changelog

Project changes worth noting, newest first. Follows
[Keep a Changelog](https://keepachangelog.com/) loosely; dates are
ISO-8601.

## [Não lançado]

Só ferramentas de desenvolvimento: a classe não muda.

- **Suíte regressiva mais rápida**: o `rtu22` virou oito testes, um por
  documento, que correm em paralelo e entram primeiro na fila; o PDF da versão de
  referência fica no cache. O rodador escreve cada resultado assim que sai.

## [5.1.1] — 2026-12-29 — Prevenção: macros vazias em qualquer versão do LaTeX (#182)

Nada muda no documento: quem usa a 5.1 não precisa atualizar. Quem usa a 5.0 a
5.0.3 deve atualizar, por causa do sumário vazio, que a 5.0.4 já corrigia.

- **Toda macro da classe que nasce vazia usa `\newcommand*`.** Nos núcleos do
  LaTeX anteriores a 2025-11-01, a forma sem estrela é `\long` mesmo sem
  argumentos e nunca é igual a `\@empty`. Faltavam 13; nenhuma era comparada
  com `\@empty`, e por isso nenhuma falhava.
- **A lista de volumes é testada pelo conteúdo**, com `\ifdefempty`, e não por
  `\ifx`: era a comparação que deixava o sumário vazio.
- **O teste `rtu31` falha em qualquer versão do LaTeX** se o defeito voltar. Ele
  só o mostrava num núcleo antigo; agora compila também com a lista de volumes
  feita `\long` à força.

## [5.1] — 2026-12-16 — Aparência sem mudar as regras, e o que a norma ainda pedia

Todo padrão é o comportamento da 5.0.4: o teste `rtu22` compila os mesmos documentos com
ela, lida do git, e com a classe nova, e exige páginas, palavras, posições e
fontes idênticas.

- **`\ufrjsetup{chave=valor}`** (`\ufrjconfigura`), no preâmbulo, muda o que o
  Manual deixa livre: forma do título do capítulo (`linha`, `numeroacima`,
  `filete`, `numerofilete`) e o espaço acima dele, destaque de cada nível de
  seção (com aviso quando dois níveis vizinhos ficam iguais), família dos
  títulos, remissão por “Seção” no `\autoref` (NBR 14724:2024), família do
  texto e do código (lista fechada de fontes vetoriais), tamanho da fonte menor
  (10 ou 11 pt, uniforme em notas, legendas, citação longa e fólio), recuo da
  citação longa, limite do *et al.*, alinhamento das ilustrações e referências
  por apêndice. `\estilodocapitulo` é o atalho da forma do capítulo.
- **Sumário**: por padrão cada linha segue a grafia do título no corpo (2.6
  do Manual); `sumario/negrito`, `sumario/italico`, `sumario/caixa` e
  `sumario/familia` = `nao` desligam cada aspecto só no sumário, com aviso,
  porque a NBR 6027:2012 (6.2) apenas recomenda.
- **Citações (NBR 10520:2023)**: ambiente `citacaolonga`; `\grifonosso`,
  `\grifodoautor`, `\traducaonossa`, `\supressao`, `\interpolacao`, `\sic` e
  `\passim`, no idioma do trabalho; **notas de referência** com `\citenota`
  (`\referencenote`): referência completa na primeira vez, depois *Ibid.*,
  *Id.*, *op. cit.*, *loc. cit.* ou a forma curta (4.1.2.2 do Manual).
- **Ilustrações**: `\fonteautor`, `\fonteadaptada`, `\nota` e o ambiente
  `tabelaibge`; o `\source` não muda.
- **Errata** (ambiente `errata`, `\erro`), **folhas separadoras**
  (`\folhadeapendices`, `\folhadeanexos`), **referências do apêndice**
  (`\referenciasdoapendice`) e **lombada** (`\lombada`, NBR 12225, num arquivo à
  parte).
- **Tipos novos**: `mscprojeto` e `dscprojeto` (projeto de pesquisa, NBR 15287)
  e `relatorio` (relatório técnico, NBR 10719, com `\reportnumber`), sem folha
  de aprovação.
- **Correção: erro em todo documento no TeX Live 2023** (o do Ubuntu 24.04).
  A classe usava `uniquename=minyearfull`, que só existe desde o biblatex 3.20,
  para acrescentar o prenome só quando o sobrenome **e o ano** coincidem (NBR
  10520:2023, 6.1.5; 4.1.1.2b do Manual). Agora o `ufrj.cbx` decide sozinho, e
  a chamada sai igual e conforme em qualquer versão do biblatex.
- **Correção: `\hologo{LaTeX}` num título** parava a compilação no TeX Live
  2023 ("Unknown logo `LATEX'"): a caixa alta do título atingia o nome do
  logotipo.
- Textos novos nos cinco idiomas; manual da classe, referências rápidas, guias,
  `manual.tex`, READMEs, FAQ e exemplos atualizados — o `coppe-max-exemplo`
  ganhou o bloco `\ufrjsetup` comentado e um capítulo com os recursos ligados.
- **`.zip` de atualização** por unidade, `dist-coppe-atualiza.zip` e
  `dist-poli-atualiza.zip`: só os arquivos da classe, para abrir por cima de um
  trabalho em andamento sem tocar no texto do aluno. O teste `rtu34` cobra isso.
- **FAQ: nova seção "Versões e atualização"** — que versão do LaTeX usar, o que
  pode mudar entre uma e outra, e como trocar a classe no meio da tese sem
  perder os próprios arquivos. Os READMEs da COPPE e da Poli trazem o resumo.
- Testes `rtu22` a `rtu29`, `rtu33` e `rtu34`. O `rtu22` acha sozinho a versão de referência: o
  último commit do `master` que o branch contém. O rodador da suíte passa a
  mostrar, como aviso, o que um teste `.py` pulou.
- Não entrou: o tipo `artigo` (NBR 6022), que o plano marcava como de baixa
  prioridade — um artigo não tem capa nem folhas pré-textuais, e pede outro
  `\maketitle`; fica para depois, com a norma em mãos.

## [5.0.4] — 2026-12-15 — Declaração de uso de IA (Portaria CAPES 494/2026)

- **Novo ambiente `declaracaoia`** (em inglês `aideclaration`), com um
  `\sistemaia{sistema}{finalidade}` (`\aisystem`) por linha: a declaração que o
  art. 14 da Portaria CAPES 494/2026 exige, no modelo da CPGP. Título, texto com
  o nome do autor, tabela numerada e entrada no sumário saem sozinhos. A tabela
  não entra em lista nenhuma e atravessa folhas, mesmo no meio de uma finalidade
  longa.
- **Aviso, nunca erro, quando a declaração falta**, em todo tipo de trabalho,
  inclusive os exames e a graduação. Quem não usou IA escreve `\semusodeia`
  (`\noaiuse`), que não imprime nada e desliga o aviso.
- **Configuração** por `\configuradeclaracaoia{...}` (`\setupaideclaration`) ou no
  argumento opcional do ambiente: `numerada`, `tipo` (`avulsa`, `capitulo`,
  `apendice`, `anexo`), `sumario`, `obrigatoria`, `texto` e `largura`. O padrão é
  folha numerada e contada, seção sem número nem letra, com entrada no sumário.
- **O texto pode ser outro**: a chave `texto` o troca, e `\nomedoautor`
  (`\authorfullname`) escreve o nome do autor. A classe tem um texto padrão nos
  cinco idiomas, e o `ufrj-coppe` declara o da COPPE, hoje igual.
- Exemplos, modelos `inicio`, guias, folhas de consulta e manuais trazem a
  declaração, com a regra do CNPq (versão da ferramenta e fase da pesquisa).
- **Nova página no site, [Uso de IA](docs/uso-de-ia.html)**: o que pedem a CAPES,
  o CNPq, o CNE e a UFRJ, com os links das normas, e como declarar.
- **Correção: sumário vazio em núcleos do LaTeX anteriores a 2025-11-01** (#182):
  o do TeX Live 2023, o do 2024 e o do 2025 sem as últimas atualizações, com
  qualquer motor. Quatro macros vazias nasciam `\long` e não eram iguais a `\@empty`; a
  classe tomava todo trabalho por uma obra em vários volumes. O mesmo defeito
  atingia o campo da folha de rosto de `\titlepageconcentrationarea`.
- **Correção: a folha do aviso do Registro contava no total de folhas.** As
  folhas finais (o aviso e, com `folhaadicionalnofim`, a folha adicional) não
  têm fólio nem contam, mas cada uma somava uma folha ao total que a ficha de
  rascunho imprime.

## [5.0.3] — 2026-12-12 — Quadro longo e aviso de tabela com borda lateral (#175)

- Os exemplos e modelos iniciais da COPPE e da Escola Politécnica usam janeiro de 2027 nas datas de depósito e aprovação.
- **Novo ambiente `quadrolongo`** (em inglês `longframe`): um `longtable`
  cuja legenda sai como “Quadro N”, avança o contador de quadros e entra na
  Lista de Quadros. Aceita `\endfirsthead`, `\endhead`, `\endfoot` e
  `\endlastfoot`; no cabeçalho das folhas seguintes, use
  `\quadroname\ \thequadro{} (continuação)`.
- **Aviso, nunca erro, para tabela com borda lateral**: pelo Manual da UFRJ
  (2.11, nota do IBGE), a tabela tem linha só no topo e na base, e o quadro em
  todas as bordas. Um `table` ou `longtable` cuja especificação de colunas
  começa ou termina com `|` é um quadro com legenda de tabela, e a classe avisa
  no `.log`. Nada muda no documento: o autor decide. `\semavisoquadro`
  (`\noframewarning`), no preâmbulo, desliga o aviso.
- **Exemplo máximo da COPPE**: a antiga Tabela 4.6 (tabela longa) passa a ser
  o “Exemplo de Quadro Longo”, com `quadrolongo`, e as antigas Tabelas 5.1 e 5.2
  passam a ser quadros, pois comparam formas de citação por tipo de publicação.
  O texto do exemplo explica a distinção.

## [5.0.2] — 2026-12-08 — Capítulos com `\include` e a ficha catalográfica no PDF/A

- **O arquivo `inicio` traz os capítulos, o apêndice e o anexo com `\include`**,
  e não com `\input`: cada um começa numa folha nova, como a norma pede, e
  `\includeonly` passa a funcionar. Guias, FAQ e READMEs acompanham.
- **A ficha catalográfica do SiBI quebra o PDF/A** (#172): o PDF do gerador não
  embute as fontes (Helvetica), e o veraPDF reprova o trabalho pela 6.2.11.4.1
  da ISO 19005-2. Manual da classe, guias, READMEs, exemplos e FAQ passam a
  mandar **converter a ficha antes de incluí-la** (Ghostscript, ou PDF/A no
  Acrobat). A conversão automática pela classe ficou no branch
  `ficha-ghostscript`, porque exige o Ghostscript.

## [5.0.1] — 2026-12-08 — Folha adicional em três lugares, aviso do Registro e o arquivo `inicio`

- **A folha adicional tem três lugares**, por opção de classe: `folhaadicional`
  (logo depois da folha de rosto, o padrão), `folhaadicionalnofim` (depois da
  última página) e `semfolhaadicional` (nenhum); em inglês `capesform`,
  `endcapesform` e `nocapesform`. Os exames e o seminário continuam sem ela.
- **Folha final da unidade**: novo `\ufrjdeclareendpage` (`\ufrjdeclarapaginafinal`),
  composta no `\end{document}`, sem fólio, só no último volume e nunca em exame.
- **COPPE: aviso do Registro** no fim do trabalho — a Folha Adicional da Coleta
  CAPES está na página do Registro e é preenchida pela Coordenação do Programa.
  Sai por padrão; `semaviso` ou `nowarning` (no estilo ou na classe) a tira, e
  `aviso` a devolve.
- **O arquivo `inicio`, por onde o aluno começa**: `iniciomsc.tex` e
  `iniciodsc.tex` (COPPE) e `iniciottc.tex` (Poli), com cinco capítulos em
  `capitulos/`, apêndice, anexo, uma figura em `imagens/` e `referencias.bib`
  — "Teoria e Artefato para Resolver Problemas Difíceis". Os capítulos saem do
  `ufrj.dtx`, comuns a toda unidade.
- **Correção**: `\source` sem `\illustrationwidth` dava *Missing number* em
  núcleos do LaTeX em que a macro vazia `\long` não é igual a `\@empty`.
- READMEs, guias passo a passo, manuais, referências rápidas e o site
  atualizados; o site ganhou a página de **perguntas frequentes** (`faq.html`).

## [5.0] — 2026-11-06 — Folha adicional opcional, guia passo a passo e site

- **Coleta CAPES opcional**: nova opção de classe `dadoscoleta`. Por padrão a
  folha adicional traz só a ficha catalográfica; o bloco "Informações Coleta
  CAPES", preenchido pelo Programa, só sai com a opção. Os comandos de dado
  (`\concentrationarea`, `\productiontype`, `\linkedproject`, `\projectname`,
  `\fundingagency`) saíram dos exemplos e ficam documentados no manual da classe
  e na referência rápida.
- **Ficha catalográfica no pé da folha adicional e sem título**: com arquivo,
  `\catalogcard` põe a página fornecida ajustada à mancha; vazio, a classe gera
  a moldura que pede a ficha. `conferir-norma` identifica a folha adicional sem
  depender do título.
- **Linha de pesquisa** volta ao exemplo máximo da COPPE, acima dos orientadores,
  com a opção `linhanafolhaderosto`.
- **Guia Passo a Passo para Usar o CoppeTeX**, um por unidade (`coppe-guia.pdf` e
  `poli-guia.pdf`): a montagem do trabalho em vários arquivos — estrutura de
  pastas e um capítulo por arquivo — e o que preencher no `.tex`. Entra nos
  manuais de cada distribuição e no site.
- **Distribuições fechadas em `.zip` no raiz** (`dist-coppe.zip`, `dist-poli.zip`
  e `dist-biblatex.zip`), prontas para o Overleaf, além da pasta aberta.
- **README reorganizado**: começa por qual pasta ou `.zip` baixar, com as seções
  "Usando no Overleaf", "Usando no Windows, Mac e Linux" e "Os manuais".
- **A norma, o gerador e a migração saíram das distribuições**: a norma fica em
  `specs/` e em `src/normas/`; a `coppe.cls`/`poli.cls` de migração e o gerador,
  na fonte. `normas/` no raiz e `claude/` deixam de ser versionados.
- **O site (`docs/`) acompanha o build**: `docs/pdfs/` é atualizado com os PDFs
  das distribuições no fluxo de geração (`distribuicoes.py --site`).

## [5.0] — 2026-10-29 — Continuous numbering of illustrations

- **Floats are numbered through the whole work by default** (Figura 1, 2,
  3…), as 2.10 and 2.11 of the UFRJ Manual and 5.8 of NBR 14724 show: the
  "número de ordem de ocorrência no texto", with every example numbered
  "Figura 1", "Quadro 1", "Tabela 1". New option `numeracaoporcapitulo` brings
  back the chapter numbering (Figura 4.1); `numeracaocontinua` names the
  default. Covers figure, table, quadro, programs (listings), algorithms
  (algorithm2e) and `\newufrjfloat` floats.
- **Equations follow the same option**: (1), (2) by default, as in the only
  example, that of NBR 14724 5.7; (4.1) under `numeracaoporcapitulo`.
- The COPPE maximal example uses `numeracaoporcapitulo`, to show it.
- **Every README points to GitHub and to the issues** — root, dist-coppe,
  dist-poli, dist-biblatex, Overleaf and CTAN — in a "Pedidos e defeitos"
  ("Requests and bugs") section: open an issue to ask for something or report
  a bug, with the class version, a minimal `.tex` and the `.log`.
- **The Overleaf project carries the manuals** in `manuais/`, the same seven
  PDFs as dist-coppe; its README points there instead of to GitHub. rtu17
  allows that folder and requires the seven PDFs.
- New regression test rtu18 (both modes, six kinds of float and equations); r01, r18,
  rt36, rt69 and rt74 expect the continuous numbers.

## [5.0] — 2026-10-29 — The linha de pesquisa off by default

- **New option `linhanafolhaderosto`, off by default.** `\linhapesquisa`
  (`\researchline`) no longer prints on the folha de rosto unless the option
  is given; the command still records the value. The body of the Manual does
  not list the linha among the elements of the folha de rosto, only the SiBI
  model does. `\areaconcentracaonafolharosto` and `\campofolharosto` still fill
  that place without the option.
- The gerador gains "Nada (padrão)" in the folha de rosto field; choosing the
  linha adds the option. New regression tests r37 (off by default) and r38
  (with the option); r19, rt48 and r26 use the option.

## [5.0] — 2026-10-28 — A lighter root: the `coppetex/` folder

- **The class finds its own files in `coppetex/`.** Right after loading, `ufrj`
  appends `coppetex/` to `\input@path` and `coppetex/` and `coppetex/logos/`
  to `\graphicspath`. Everything TeX opens after that — the biblatex
  `.dbx`/`.bbx`/`.cbx`, every `.lbx`, the `ufrj-lang-*.def` language packs, the
  logos — is found there. No `latexmkrc`, no `TEXINPUTS`: `pdflatex` by hand,
  the editor's button, `latexmk` and Overleaf all work. Files beside the
  document still win, so a flat layout keeps working.
- **dist-coppe and dist-poli reorganized.** The root keeps only what must be
  beside the `.tex`: the class, the unit style, `ufrj.ist` (read by
  `makeindex`), `latexmkrc`, the two Portuguese examples and `exemplo.bib`
  (read by biber), plus README and licence. `en/`, `es/`, `outraslinguas/`,
  `logos/` and the loose biblatex files went into `coppetex/`; the English
  and Spanish examples into `exemplos/`; `coppe.cls`/`poli.cls` into
  `migracao/`, beside the migration guides.
- **Overleaf package.** Same root, both examples (minimal as the main
  document, maximal to consult), `coppetex/` with every language and the
  logos; no `coppe.cls`. Proven from an empty folder without latexmk: minimal
  11 pages and maximal 70 pages, no errors; the minimal in Spanish picks the
  language files from `coppetex/`.
- **5.0 is approved.** The "not yet approved by the CPGP" notice left the
  COPPE README.
- READMEs, the class manual ("A regra da arrumação"), `manual.tex` and the
  distribution tests r92, r93 and rtu17 follow the new layout.
- **The gerador follows the layout.** Its download brings the root and
  `coppetex/` as a folder, and leaves the reading folders (`manuais/`,
  `exemplos/`, `migracao/`, ...); a delivery from before `coppetex/` still
  works the old way. New field: what goes in the place of the linha de
  pesquisa on the folha de rosto (the line, or the área de concentração).
  r26 now compiles each generated document with exactly what the download
  would bring, with no `TEXINPUTS`, and covers the área on the folha de rosto.
- **The área on the folha de rosto is outside the COPPE norm.** 4.4 of the
  Norma COPPE 2026 keeps it on the folha adicional; the manual, the maximal
  example and the gerador now say so beside `\titlepageconcentrationarea`.
- The Norma COPPE 2026 is listed as approved by the CPGP in `normas/README.md`;
  `MIGRATION_v4_to_v5.md` points at `coppetex/logos/`.

## [5.0] — 2026-10-28 — The research-line place on the folha de rosto

- **One place, one thing.** The line between the natureza block and the
  advisors on the folha de rosto holds the linha de pesquisa (`\linhapesquisa`,
  as before, optional), **or**, in its place, the área de concentração — the
  one on the diploma — with `\areaconcentracaonafolharosto`
  (`\titlepageconcentrationarea`), which takes the value of `\areaconcentracao`
  or the text in its optional argument, **or** any label and value of the
  author's with `\campofolharosto{<label>}{<value>}` (`\titlepagefield`). Of the
  two requests the last counts. Without a linha de pesquisa and without a
  request, nothing is printed, as in the minimal example.
- New language key `concentrationarea` in all five language tables; the label
  of the area in the natureza block (option `areanafolhaderosto`) now comes
  from it instead of a fixed Portuguese string.
- Regression tests r33–r36 cover the area in place of the line, the free field
  winning over the area, the area with its own text, and no field at all.

## [5.0] — 2026-10-20 — Packages for CTAN and for Overleaf

- **Two submission packages, both COPPE's, both outside git.**
  `coppetex.bat --envio` (or `tools/distribuicoes.py --ctan --overleaf`) builds
  them in `build/`, with the zips in `build/pacotes/`. They are not versioned
  on purpose: they exist to be uploaded elsewhere, and are made at the moment
  of sending — versioning them would be a fourth and a fifth copy of the same
  files, going stale between one upload and the next. `tools/distribuicoes.py`
  remains the single place that knows what goes in each one.
  - **CTAN** — `ufrj-<version>.zip`, a `ufrj/` folder with the sources
    (`ufrj.dtx`/`.ins` and `ufrj-coppe.dtx`/`.ins`), the manuals, the examples,
    the logos, an English README, the licence, and a TDS tree ready in
    `ufrj.tds.zip` (`tex/latex/`, `source/latex/`, `doc/latex/`, `makeindex/`,
    `bibtex/bib/`). The package is named after the **class**, which is what one
    looks for on CTAN and what goes in the `\documentclass` and in the installed
    `texmf`; CoppeTeX stays the name of the project. Proven: unzipped into an
    empty folder, the two `.ins` generate the class and the minimal example
    compiles.
  - **Overleaf** — `CoppeTeX-overleaf-coppe-<version>.zip`, a **flat** project
    for *Upload Project*: no folder inside the zip, one single main document
    (so Overleaf does not have to guess which to compile), and the files of
    **every** language at the root — the language subfolders of `dist-coppe`
    exist because LaTeX looks beside the document, and on Overleaf there is
    nothing to tidy. Proven: unzipped into an empty folder, with `TEXINPUTS`
    and `BIBINPUTS` cleared, the full cycle (pdflatex → biber → pdflatex ×2)
    compiles.
  - Guarded by `tests/regressivo/rtu17`.

## [5.0] — 2026-10-20 — The institution block on the cover

- **The three blocks of the capa are set apart.** The university, the unit and
  the Programa are separated by extra space; the lines *inside* the unit's own
  name are not, because they are one name broken to fit the width. The COPPE
  cover had its four lines equally spaced, so nothing told which two of them
  were a single block. The gap between blocks is 1.4 times the leading inside a
  block — 0.4 line of air — which is the proportion measured on the UFRJ
  models, and `\ufrj@coverskip` holds it as a fraction of the leading, not in
  points, so it follows the body size. The class composes the capa alone and no
  unit style redefines it: COPPE, Poli and any new unit get the same cover.
  Guarded by `tests/regressivo/rtu16`.

## [5.0] — 2026-10-20 — `src/` holds only source

- **`src/` really holds only source now.** The reorganisation of 2026-10-12
  moved the generated files out of git, but 146 of them were still sitting in
  the working copy, from the days when the `.ins` ran inside `src/`. They are
  gone, and `src/.gitignore` was inverted: it now ignores **nothing**, so a
  generated file that turns up in `src/` shows in `git status` instead of
  hiding. The old rule ignored `*.log`, which is why those 146 leftovers went
  unnoticed for a month — the only ones anybody saw were the six whose
  extension the root `.gitignore` does not list. The only exception is
  `__pycache__/`, which the generator in `src/gerador/` writes next to its
  `.py`.

## [5.0] — 2026-10-12 — Repository reorganisation

No change to what the class produces: the files generated from the three
`.dtx` are byte-identical to the ones previously versioned in `src/`.

- **`src/` holds only source.** The three `.dtx`/`.ins` pairs, `manual.tex`,
  the logos, the unit norms (`src/normas`, now **Word documents** — the `.docx`
  is the source), the extra files of each distribution (`src/distribuicao`)
  and the new-thesis generator (`src/gerador`). The 63 generated files that
  were versioned in `src/` left git; `src/Makefile`, `src/doall.bat` and
  `src/LEIAME` were removed.
- **`build/`** (ignored by git) is the working folder: a copy of the sources,
  what the `.ins` generate, the compiled PDFs, the logs (formerly in
  `_scratch/`), the regression cache and the release zips.
- **Three distributions** replace `dist/`: `dist-coppe` (theses and
  dissertations at COPPE), `dist-poli` (Projeto de Graduação at the Escola
  Politécnica, now with `poli.cls` and its own README) and `dist-biblatex`
  (the ABNT biblatex styles alone, with a standalone example, for any
  document). Each one is self-sufficient, so files repeat between them on
  purpose.
- **`normas/`** holds the latest norm of each unit, in Word and PDF:
  `norma-coppe/NORMA_COPPE_2026` (proposal to the CPGP) and
  `norma-poli/NORMA_POLI_2026` (proposal to the Congregação).
- **One generator.** `tools/distribuicoes.py` copies `src/` to `build/`, runs
  the `.ins`, converts the norms (LibreOffice or Word) and assembles the three
  distributions; it is the only place that lists what goes into each one.
  `coppetex.bat --distribuir` does everything, from the `.dtx` to what is
  downloaded. `painel.py`, `versao.py`, `build-check.ps1` and the tests
  `r92`, `r93` and `rtu14` now read that list; `rtu14` now checks the
  opposite of before — that no generated file is versioned in `src/`.
- **Root reduced** to `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`,
  `COPYING.txt` and `coppetex.bat`. Working notes, reviews and historical
  guides (`TODO`, `REVISAO_SIBI`, `CORRECOES_MANUAL_2026`,
  `JUNTAR_MASTER_GOUFRJ`, `CHANGES`, the explanatory versions of both norms
  and the previous README) moved to `claude/`; `PAINEL.md` to `tools/`;
  the migration guides to `dist-coppe/migracao`.
- **biblatex without the class.** `ufrj.bbx` now carries its own fallback for
  `\ufrjstring`, the only text of the class the styles used (the "em" of "Tese
  (Doutorado em ...)", "in" in English, "en" in Spanish). The styles work in any
  document, as `dist-biblatex` distributes them; `r93` compiles its example
  with nothing else on the path.
- **Norms converted on Windows without LibreOffice**: `tools/distribuicoes.py`
  drives Word through PowerShell (no `pywin32` needed), and only counts a PDF
  written in that run as converted.
- Tests `rt49` and `rt69` read the COPPE norm from the `.docx`
  (`medidas.texto_docx`); the logo warning of the class no longer names a
  unit's folder (`rtu04`).

## [5.0] — 2026-09-24 — The check against the Manual, the Escola Politécnica, and the release

On 2026-09-16, version 4.1 was checked in full against the Manual (9th ed.
rev., 2026) and the CAPES additional-sheet model. Each defect found has one
issue (#113–#153, umbrella #112) and a minimal test in `tests/regressivo/`
(`rt33`–`rt71`, `rt89`). The check was merged into 5.0 on 2026-09-17, on the
branch `V05-unificada`, and every issue was fixed there, one commit each —
together with #155 (the área de concentração, from the SiBI model) and #156
(measurement tests that passed without measuring), found on the way. Where the
Manual's prose and its examples disagree, the prose wins, except for the two
sheets of the SiBI model, which win over the Manual's examples. No test is
marked `ABERTO` any more; the status of each issue, with its commit, is at the
top of `CORRECOES_MANUAL_2026.md`.

### Added

- **Each unit has its own examples and its own quick reference.** The examples
  carry the unit's name: `max-exemplo` and `min-exemplo` are
  `coppe-max-exemplo` and `coppe-min-exemplo`, `poli-exemplo` is
  `poli-min-exemplo`, and the new `poli-max-exemplo` is an undergraduate
  project with everything the class composes — the pre-textual sheets in the
  order of 3.1.2, the six lists, the glossary, the index, an illustration with
  its source and its width, a quadro, a table, a program listing, a long
  quotation, an appendix and an annex. The quick reference splits the same way:
  `ufrj-quickref` is the class alone, which names no unit, and the new
  `coppe-quickref` and `poli-quickref` carry what belongs to each — COPPE's
  thirteen Programas, the Escola's fourteen Courses with the title each confers
  and the old department acronyms, the options of each style, the norms and the
  compatibility classes. All three are in English, and all three are in the
  distribution.

### Verification

- **One compilation serves many tests, and the tests run side by side** (#154).
  A full `tests/regressivo` run called the engine close to a hundred times, and
  in almost all of them with the same class: only the ten-line document around
  it changed. Each compilation's result is now kept in
  `_scratch/cache-regressivo`, under the key of what goes INTO it — the
  document, the database, the files beside it, the engine, the number of passes
  — plus the hash of the class's generated files. Touch the `.dtx` and only the
  affected documents go back to the engine; touch nothing and the second run
  calls the engine not once. The class's files are in the key precisely so the
  cache cannot mask a change, which is the risk the issue names, and the cache
  remembers a FAILURE as a failure, because some tests require one. The runner
  also spawns one engine per test, up to the number of cores. `--tarefas <n>`
  chooses how many (`--tarefas 1` is the old behaviour, which is what one wants
  while looking at a failure), `--sem-cache` recompiles everything, and the
  line of a test that came from the cache says `(cache)`. The new test `rt80`
  covers the cache, including the case that matters: another class, another
  key.
- **Every public command has its two names, in one block** (#171 review). The
  English name carries the code and the Portuguese one is a `\let` alias of it
  — until 5.0 eleven commands had the code in the Portuguese name, and the
  aliases were scattered beside each definition, so a new command was born with
  one name and nobody noticed. The aliases now live in a single block at the
  end of the class, `tools/conferir-manual.py` fails the release when a public
  command appears without its pair or with the pair declared outside the block,
  and the manual's section "Os dois nomes de cada comando" carries the whole
  table, with the exceptions and their reasons: what belongs to LaTeX or to a
  package, `\volume` and `\volumes`, `\citepapud` and `\citetapud`, and the
  three whose code stays in the Portuguese name (`\listofquadros`,
  `\listofprogramas` and `\epigrafe`). Fifty-three commands gained the
  Portuguese name they did not have, among them `\orientador`, `\examinador`,
  `\palavrachave`, `\cidade`, `\universidade`, `\anexo`, `\simbolo` and the
  whole unit interface (`\ufrjdeclaraunidade`, `\ufrjdeclaraprograma`, …). The
  new test `rtu15` compiles the same work written entirely in each language of
  command and requires the same text, sheet by sheet.
- **`conferir-referencias.py` compares again, and against the Manual itself**
  (#167). It split the reference list at the `[n]` label; since #140 the
  numeric list has no brackets, so it found no reference, called the document
  "skipped" and passed. From 2026-09-17 to 2026-09-21 no reference was
  compared, and the "no divergence" claims of 9fd755e, 0659f9d and d73c707 were
  false. It now splits at the number that opens the line, with or without
  brackets, taking only the next number of the sequence; reads the PDF with
  `-layout` (without it LuaLaTeX's labels were deleted with the folios); and a
  document with no numbered reference fails. Two more holes came out. An
  accepted divergence accepted the whole entry: a wrong comma of the class
  before the pages hid behind the note about the Manual's "LEVI, G;". And 12
  of the 34 expected references were not the Manual's text: errata corrected
  in silence, data the class cannot compose replaced ("[19--?]" became
  "1990"), elements it lacked left out (the patent's "Procurador:"). The
  expected text is now the Manual as printed, errata and all, checked against
  the Manual's PDF in `specs/` on every run; an accepted divergence passes only
  if the class composes exactly the `@comment{Classe: …}` next to it, and a
  missing form, a stale note or any other output is a divergence. The first
  honest run found three defects of the class, fixed below, and two gaps that
  have their own issues (uncertain dates, #168; the "julgado em" of
  jurisprudence, #169). Result: 68 checks in each engine, no divergence, 11
  accepted in each database, each with the reason and the class's exact form.
  The new test `rt77` covers the splitting, the comparison and the expected
  text.
- **The `.bib` files have no `%` comment lines** (#164). JabRef and other
  reference managers do not read `%` as a comment, and the bases had three
  kinds: the docstrip preamble and postamble at the top and bottom of
  `exemplo.bib`, `manual.bib` and `ufrj.bib`; the Manual's expected output for
  each of the 34 references, as `%%` lines *inside* the entry; and the accepted
  divergences, as `%%!` lines. BibTeX and biber tolerate them, so nobody saw.
  The three bases are now generated without preamble — the notice and the
  licence are a `@Comment` entry at the top —, the expected output is a
  `@comment{Manual: …}` right before its entry and the accepted divergence a
  `@comment{Divergencia aceita: …}`, in `exemplo.bib` and in the adversarial
  `referencias-manual.bib`; `conferir-referencias.py` reads the new form. The
  `.bib` the document generator writes opens with a `@Comment` too, and writes
  accents in UTF-8 instead of `{\'i}`. The new test `rt73` checks all of it.
- **A measurement test can no longer pass without measuring** (#156).
  `medidas.palavras()` reads `pdftotext -bbox`, a poppler option; the Xpdf
  `pdftotext` that Git for Windows installs does not have it and returns no
  words at all, so every test of position on the sheet passed with nothing
  measured. It now stops with a message naming the `pdftotext` in use, the
  runner prints the versions of `pdftotext`, `pdftohtml` and `pdfinfo` before
  the first test and warns when they are not poppler's, and the README says to
  run the suite from PowerShell on Windows.
- **The proof now runs the two checkers that compare the finished PDF with the
  Manual** (#151). `conferir-norma.py` (sheet, folio, margins, sumário) and
  `conferir-referencias.py` (each reference against the Manual's own
  examples) were in neither `coppetex.bat --conferir` nor `build-check.ps1`,
  so the m-diss reference shipped wrong in 4.1 while the checker reported the
  divergence to no one. Both now run in `--conferir`, and in `build-check.ps1`
  right after the examples and the adversarial documents are compiled.
  Without arguments, each knows which PDFs to read. Each reads a document with
  one `pdftotext` call instead of one per page, which cuts 174 s to about 20 s.
  On their first run they found the m-diss divergence (#147) and a LuaLaTeX
  defect (#152).
- **The Portuguese field names are checked again** (#147). The 34 Manual
  references exist in two databases: `exemplo.bib`, with English field names,
  and the adversarial `referencias-manual.bib`, with the Portuguese synonyms
  (`@livro`, `autor`, `curso`…). They shared their keys. Biber found every
  citation in the first file and never opened the second, so the Portuguese
  form was never composed. The keys are now `m-<item>` and `pt-<item>`, and
  the Portuguese adversarial documents cite both. `conferir-referencias.py`
  reads the expected text from both databases and ties each `[n]` to its key
  through the `.bbl`, instead of guessing from the start of the text. The
  result: 68 checks, no divergence, and the same three accepted ones in each
  form.

### Added

- **The Escola Politécnica's own rule, read and answered** (#170). The school's
  graphic norm (Resolução 05/2012, in `specs/`) is older than the Manual and
  contradicts it in thirteen points — pre-textual folios in roman numerals, the
  sumário before the lists, figure captions below the illustration, the
  approval sheet in capitals, the hand-drawn catalog card, a blue hard cover
  and, above all, references based on NB-66, an ABNT standard replaced in 1989.
  `NAO-CONFORMIDADES-POLI.md` checks it item by item: where it contradicts the
  Manual it is superseded, and where it only chooses among what the Manual
  leaves open the choice stands and is implemented. What stands: the font
  family (new `times` and `arial` options of `ufrj-poli`, with the body size
  staying 12, which is what the Manual fixes), the choice between the numeric
  and the author-date citation systems, the 250-word abstract, the course
  naming "Curso de Engenharia X" and the school's colour mark on the cover,
  beside UFRJ's. `src/PROPOSTA-DE-RESOLUCAO.tex` is the minimal norm proposed
  in its place, in the same shape as the COPPE one. `rtu13` covers the fonts.
- **The city, the state and the country of the work belong to the class**
  (#170). UFRJ has campuses in Macaé and in Duque de Caxias, and the city heads
  the capa and closes the reference on the abstract sheets, so `\city`,
  `\state`, `\country` and `\place` are class commands now, with
  `\university` beside them; the unit style declares its own default with
  `\ufrjdeclareplace` (COPPE and the Escola Politécnica declare Rio de
  Janeiro), and what the author writes always wins over it. `rtu12` checks a
  work defended in Macaé.
- **Every undergraduate course of the Escola Politécnica** (#170): the style
  declares the thirteen Engineering courses of the school's own list — plus
  Nanotecnologia — with the title each one confers, and keeps the thirteen
  department acronyms of the old `poli.cls` working. The new `poli` class loads
  `ufrj` with `ufrj-poli` and accepts the old signatures (`\advisor` with four
  arguments, `\examiner` with three), warning once that the board is left
  without the institution 3.1.2.1.3(e) asks for. `rtu10` and `rtu11` cover
  them.
- **The uncertain dates of 4.3.5** (#168): write in `year` the form the Manual
  shows — `{[1981?]}`, `{[ca. 1977]}`, `{[197-]}`, `{[197-?]}`, `{[19--]}`,
  `{[19--?]}`, `{[1071 ou 1072]}`, `{[1987]}` — and it comes out as typed, in
  the reference and in the citation. The literal goes to the new `ufrjyear`
  field and `year` keeps the number the form contains, so biber sorts the list
  by it ("[197-]" between 1969 and 1971) and no longer warns "not an integer";
  the two hyphens are not read as a dash, and the full stop after a bracket
  closing on a question mark is not swallowed. Only the work's own date is
  affected: the access date and every other date print as before. The Manual's
  score example goes back to its own date, `[19--?]`, and the accepted
  divergence it had is gone. `rt79` covers the eight forms.
- **Undergraduate work, and the Escola Politécnica style** (#170). The class
  composed only graduate work. The new `grad` option is the undergraduate
  work (Trabalho de Conclusão de Curso): presented to a *Course*, with the
  title the course confers — a new optional argument of
  `\ufrjdeclareprogram`, "Engenheiro Civil"; without it, "Bacharel em" the
  course —, deposited (catalog card and reference on the abstract sheets),
  and with an additional sheet that carries only the catalog card, since the
  CAPES fields belong to theses and dissertations (3.1.2.1.2). The new unit
  style `ufrj-poli` (`ufrj-poli.dtx`/`.ins`) declares the Escola Politécnica,
  its thirteen departments with the course and title of each, and the name it
  gives the work, "Projeto de Graduação", with the example `poli-exemplo.tex`.
  The old `poli.cls` served only as information: its layout is not copied,
  and the five Civil Engineering departments, which it named as courses
  ("Curso de Estruturas"), take the course Engenharia Civil by default and
  their own names with the package option `civilpordepartamento` — both forms
  ship, with the same title and English name (`rtu09`). The Poli logo is
  used if `poli-logo.pdf` is found; it is not distributed yet. `rtu07` and
  `rtu08` cover it; `conferir-norma.py` recognises the additional sheet by the
  catalog card too, and checks the Poli example.
- **The patent's attorney** (#167): `attorney` (`procurador`), printed in
  direct order after the depositor — "Procurador: Maria Cristina Valim
  Lourenço Gomes." —, an essential element of 4.2.5 that had no field.
- **`\volumefiles` (`\arquivosdosvolumes`)** (#126): the `.tex` names of every
  volume, in order, in the preamble of all of them. 2.7 requires one sequence
  of sheets from the first volume to the last, and 3.1.2.1.6 the complete
  sumário in every volume; each volume is compiled on its own, and
  `\volumes`/`\volume` only printed "Volume 1 de 2". Now each volume writes a
  `.vol` file with the sheet where the next one starts and reads the `.toc` of
  the others, whose lines come out with the right folio and no dangling link.
  Compile the volumes alternately, twice. Four traps are recorded in the code:
  `titlepage` resets the page counter when it ends, so the offset goes after
  the folha de rosto; `\jobname` returns category-12 characters, so file names
  are compared after `\detokenize`; and both neighbour files hold names with
  `@`, so they are read under `\makeatletter`.
- **`\illustrationwidth` (`\largurailustracao`)** (#125): inside a float, it
  sets the caption and the source line to the width of the illustration. 2.10
  ends by requiring that "tipo, número de ordem, título, fonte, legenda e notas
  devem respeitar as margens da ilustração", and a narrow figure had its
  caption and source across the whole text block. The caption comes *before*
  the content, so the class cannot know that width — the author gives it once,
  inside the float, and it lapses with the float.

### Changed

- **The order of the pre-textual elements is an error in every class** (#148,
  decision of 2026-09-23). The `coppe` compatibility class used to downgrade it
  to a warning, because the 4.x models taught another order; there is no
  switch any more, and the new `poli` class never had one. A document that is
  right in one class is right in all of them, and the message says what to move
  where.
- **What the COPPE norm may decide, and which ABNT editions apply** (#161,
  #163). The COPPE norm does not contradict the Manual: it decides only where
  the Manual does not oblige, and then sides with the Manual's examples; the
  two SiBI model sheets are an errata over those examples. The ABNT norms apply
  in the editions the Manual cites in its own reference list — NBR 6023:2025,
  NBR 10520:2023, NBR 14724:2024 — and not "the current ones"; where one of
  them differs from the Manual, the Manual wins and the difference is recorded
  as a warning in the class manual ("Quem manda, quando as fontes divergem").
  Section 15 of the COPPE norm, the class manual and `specs/README.md` (which
  now explains `specs/ABNT/`, kept out of git because the norms are ABNT's
  copyright) say so.
- **The UFRJ logo belongs to the class** (#162). It always heads the capa on
  the left, and a unit style can neither swap it nor remove it. The unit
  declares only its own logo, on the right, with the new
  `\ufrjdeclarelogo[height]{file}`: COPPE declares its unified logo, not one
  per Programa — not every Programa has one. The three-argument
  `\ufrjdeclarelogos` is still accepted, with a warning, and ignores its left
  argument. `rtu06` checks it.
- **Captions and source lines are aligned left** (#160). 2.10 does not fix the
  alignment; it says caption and source "devem respeitar as margens da
  ilustração", and the Manual's only illustration, Figure 1, puts both on the
  left, at the illustration's margin. The class centred them, and section 11
  of the COPPE norm said to centre the source. With `\illustrationwidth` the
  box takes the illustration's width and is centred with it, so the text
  starts at its margin — the layout of Figure 1. `rt74` measures it.
- **The natureza sentence follows the SiBI model** (#159): "Tese de Doutorado
  apresentada ao Programa de Pós-Graduação em X, <unit's full name>,
  Universidade Federal do Rio de Janeiro, como requisito parcial à obtenção do
  título de…". The two SiBI sheets correct Annex B; the class had the unit's
  acronym instead of its name, "da" before the university and "como parte dos
  requisitos necessários". The university stays, though the model leaves it
  out: 3.1.2.1.1(e) asks for it. `rtu01` and `rtu02` check the sentence.
- **The abstract sheet is the one of Annexes E and F** (#157): its heading
  (RESUMO, ABSTRACT…), the reference, the text and the keywords. The opening
  sentence ("Resumo da Tese apresentada à COPPE/UFRJ…"), the title with author
  and month and the advising block with the Programa came on by default, and
  the class manual called that sheet the Annexes' — it was the COPPE
  tradition, not in the Manual's model. They are off by default, and
  `\setupabstracts` (`\configuraresumos`) turns them on. Section 6 of the COPPE
  norm becomes "Folha de resumo — Reafirmação": the COPPE adds nothing to it.
  `rt76` checks the default; `r27` turns the four on and checks them.
- **The abstract in Portuguese comes first, whatever the language of the work**
  (#158). 3.1.2 orders "resumo em língua vernácula, resumo em língua
  estrangeira", and 3.1.2.1.5 makes the foreign one "a versão do resumo em
  língua vernácula"; the vernacular is Portuguese. Section 7 of the COPPE norm
  ordered the abstracts by the main language, so an English work had the
  English abstract first and a Spanish one had Portuguese last (Spanish,
  English, Portuguese), and the English, Spanish, French and Italian examples,
  the document generator and the adversarial generator followed it. Now
  Portuguese is first: in an English work `foreignabstract` (Portuguese) comes
  before `abstract`; in a Spanish one `brazilianabstract` opens, then English,
  then Spanish — the COPPE's third abstract, after the Manual's two. The class
  checks it with the order guard (#148), by the language of each sheet. `rt75`
  covers it.
- **`max-exemplo.tex`: no coadvisor, a five-member board and "(caso haja)"**
  (#166), at COPPE's request of 2026-09-21. COPPE has advisors only — one or
  more —, so the COPPE example no longer shows `\coadvisor` (the class keeps it
  for the units that have coadvisors). The approval sheet shows five declared
  board members ("Nome do Primeiro membro da banca Sobrenome, D.Sc., UFRJ"…),
  with no automatic advisors (#165), and the research-project name of the CAPES
  sheet reads "(caso haja)". The área de concentração the request also asked to
  remove from the folha de rosto and the folha de aprovação was already gone
  (#155). `rt68` checks the three.
- **The advisor no longer enters the board of the folha de aprovação by
  itself** (#165). 3.1.2.1.3(e) lists "os membros que constituem a Banca
  Examinadora", with the advisor first "por ser o presidente da banca". Since
  the v4.1 revision (#102) the class opened that list with every advisor and
  coadvisor, with no option; the maintainer decided on 2026-09-21 that the
  board is what the work declares with `\examiner`, in order, the advisor being
  the first examiner. `orientadorexamina` puts advisors and coadvisors back at
  its head; `semorientadornabanca` is accepted and now confirms the default.
  The document generator writes the advisor as the first `\examiner` unless
  `orientadorexamina` is chosen.
- **PDF/A-2b is the default output** (#124). 2.2(d) of the Manual requires the
  final digital version to be PDF/A, and the deposit has been digital only
  since Resolução CEPG n. 246/2023. The class already produced conformant
  PDF/A-2b, but only when asked, so a work written without reading the manual
  was deposited off the norm — and the empty-document generator shipped the
  field off, with the hint "turn it on when you deposit". The new option
  `sempdfa` turns it off, for a draft run or a package PDF/A rejects; the v4.1
  option `pdfa` is still accepted and now does nothing. `min-exemplo.tex`, which
  is the minimum the norm demands, no longer needs the option to be conformant.
- **The Norma COPPE drops the acronym from the institute line of the capa**
  (#129). Section 2 asked for "Instituto Alberto Luiz Coimbra de
  Pós-Graduação e Pesquisa de Engenharia (COPPE)" and the class composed the
  line without the acronym, so norm and implementation disagreed. Annex A of
  the Manual, the model of the capa, writes the unit's name in full and without
  an acronym ("ESCOLA DE BELAS ARTES"), and the acronym is not lost: it is in
  the logo at the top of the same sheet and in the natureza sentence of the
  folha de rosto. The norm follows the model; the class is unchanged.
- **The logos are printed on the capa only** (#130). The folha de rosto
  repeated the capa's logo line. Annex A of the Manual puts "Logo da UFRJ" and
  "Logo do Programa" at the top of the **capa**, and marks both as optional;
  Annex B, which is the model of the folha de rosto, begins at the author's
  name, and so do the two sheets of the SiBI model. Section 1 of the Norma
  COPPE put both logos on both sheets and cited Annex A for it, which is about
  the capa; it now says the capa. The new test `rt71` measures ink in the top
  band of each sheet, because the logos are vector art and `pdfimages` does not
  see them.
- **The folha de rosto and the folha de aprovação are written entirely in
  Portuguese** (#128). The research-line label, the coadvisor label and the two
  approval labels followed the main language, while the natureza and the
  advisor label did not: an English work had "Research line" and "Co-advisor"
  over a Portuguese natureza and a Portuguese "Orientador:", and a Spanish one
  had "Aprobada el" over the same Portuguese block. Both the class manual and
  section 7 of the Norma COPPE already said these sheets are institutional
  identity and stay in Portuguese; section 4 of the norm said the natureza
  follows the main language, and now says what it meant — that the natureza
  follows the language of each **abstract sheet**. The four labels read the
  Portuguese key through `\ufrj@unitstr`, which still honours a text the unit
  declared. The regression test `r19` was rewritten and renamed accordingly.
- **The area de concentracao leaves the folha de rosto and the folha de
  aprovacao** (#155). The class used to append "Área de concentração: …" to the
  natureza block of both identity sheets, on the strength of the prose in
  3.1.2.1.1(e) and 3.1.2.1.3(c). The SiBI's own model — the two sheets that
  3.1.2.1.2 links to, kept in `specs/` — carries the area on the **folha
  adicional**, as the Coleta CAPES field "Área de concentração da produção
  intelectual", and shows a folha de rosto without it; Annexes B and D end the
  natureza block at the degree. The model wins. The new option
  `areanafolhaderosto` brings the sentence back to both sheets for a Programa
  that requires it, and `ufrj-coppe` does not set it. `\concentrationarea` is
  unchanged and still mandatory for the folha adicional.
- **Headings are set in the body size** (#113). 2.2(b) of the UFRJ Manual fixes
  size 12 for the work and allows only smaller sizes (long quotations, notes,
  folio, captions and sources, catalogue card). 2.6 builds the gradual emphasis
  from bold, italic and capitals, not from size. Chapters and unnumbered
  headings (RESUMO, SUMÁRIO, REFERÊNCIAS…) were `\Large` (17.28 pt), sections
  `\large` (14.4 pt), and the two headings of the CAPES additional sheet
  `\large`. The gradation is unchanged: chapter bold capitals, section
  capitals, subsection bold, subsubsection bold italic, paragraph italic.
- **One blank line before and after section headings** (#122), as 2.4 asks,
  for section, subsection, subsubsection and paragraph. titlesec's default
  left 2.3 ex after the heading, about two thirds of a line at 1.5 spacing.
  Documents get a little longer, and page breaks move.
- **Post-textual entries line up with the titles in the sumário** (#115).
  REFERÊNCIAS, APÊNDICE A – …, ANEXO A – …, the glossary, the index and, under
  `listasnosumario`, the pre-textual lists started at the left margin. They now
  start in the column of the numbered titles. 3.1.2.1.6 aligns titles by the
  longest indicative, post-textual elements included, and the Manual's own
  sumário does so. Section 14 of the COPPE norm already stated it as a rule.
- **The em dash (—) between number and title, everywhere** (#150): captions
  ("Figura 4.1 — Título"), algorithm captions, appendix and annex headings
  ("APÊNDICE A — Título"), their sumário entries and the lists of
  illustrations. The Manual calls the sign *travessão* (2.10, 3.1.2.2.4,
  3.1.4.3, 3.1.4.4), and section 12 of the COPPE norm shows the em dash. The
  class used the en dash almost everywhere and the em dash in the thesis
  reference. This was a maintainer's decision recorded in the issue, and it is
  easy to revert.
- **Lists of illustrations and of tables name each item** (#116): "Figura 4.1
  — Título ….. 27" instead of "4.1 Título ….. 27", as 3.1.2.2.4 and 3.1.2.2.5
  ask, for figures, tables, quadros, programs, algorithms and every float made
  with `\newufrjfloat`. A long title continues at the left margin, as in the
  Manual's example.
- **The lists come in the order of 3.1.2** (#148): every list of illustrations
  (figures, quadros, maps, programs, algorithms) first, then the list of
  tables. `max-exemplo.tex`, `manual.tex`, the document generator, the
  adversarial documents, the class manual and the quick reference had the list
  of tables second. Section 10 of the COPPE norm placed its three lists between
  tables and abbreviations; it now places them with the other illustrations,
  since 2.10 counts quadros, programs and algorithms as illustrations. The class
  now **checks the order**: between `\maketitle` and `\mainmatter`, the
  folha de aprovação, the dedication, the epigraph, the lists and the sumário
  each have their place in 3.1.2, and one out of place is a compilation error
  that names what to move and where; `\mainmatter` warns when there is no
  `\tableofcontents`. Through the `\documentclass{coppe}` compatibility class it
  is a warning instead, because the 4.x models taught another order and an old
  work must still compile as it is. The class checks rather than reorders: whatever the author
  wrote between two lists would move without notice. Every model — the
  examples, `manual.tex` and the document generator — now states the mandatory
  order in a comment above `\maketitle`. The new test `rt72` covers it.
- **Abstract sheets have a heading** (#114): RESUMO, ABSTRACT or RESUMEN, in the
  language of each sheet, centred in bold capitals like every heading without a
  numeric indicative (2.6). The sheets used to open straight on "Resumo da Tese
  apresentada à COPPE/UFRJ…". The heading cannot be switched off; the four
  optional elements below it still can.

### Fixed

- **Jurisprudence follows the text of 4.2.6.2** (#169). The date of judgement
  now comes right after the rapporteur, preceded by "julgado em" and
  abbreviated — "Relator: Ministro Rafael Mayer, julgado em 26 fev. 1986" —, as
  the section's own second example does; it had no place before, and whoever
  wanted it typed it into the `location` field, as the expected output of
  `m-4262` did. The label is a language string now, with the feminine form in
  the new `relatora` field ("Relatora: Min. Ellen Gracie"); it used to be the
  word "Relator" written in the class code, printed in every language. That
  second example joins the expected output of both databases (`m-4262b`,
  `pt-4262b`), so they now hold the 34 categories of 4.2 plus it. `rt78` covers
  both forms.
- **The access date is in the language of the work** (#167). Since #146 the
  month of an entry with `langid` follows Annex A of NBR 6023 in the
  publication's language, and the access month went along: "Acesso em: 26 May
  2011". The Manual's own example has "1 June 2010 … Acesso em: 26 maio 2011".
- **A part of a monograph with pages and no chapter closes the imprint with a
  full stop** (#167): "Companhia das Letras, 1996. p. 7-16.", as in 4.2.1.3.
  The comma of "cap. 1, p. 23-64" went in without a chapter too, and took the
  place of the full stop. The same in the book and report drivers.
- **The examples in `exemplo.bib` follow the Manual's data** (#167): the full
  URLs and access dates of the news item and the online patent, the parties of
  the extradition, `langid = english` on the two English publications, and the
  NBR 6023 as the Manual cites it, "Rio de Janeiro: ABNT, 2025."
- **Corporate authors are typed as they are written, and the class sets the
  capitals** (#144). Up to 4.1 a name with a full stop was printed in the list
  exactly as typed, so the author had to type the superior entity in capitals —
  "BRASIL. Ministério da Educação" — and the citation repeated all of it:
  "(BRASIL. Ministério da Educação, 1995)". Now the author types
  `{{Brasil. Ministério da Educação}}`, and the style does what the Manual
  shows. In the list, only the entry element goes to capitals — the name up to
  the first full stop, without a qualifier in parentheses: "BRASIL. Ministério
  da Educação", "RIO DE JANEIRO (Estado). Secretaria do Meio Ambiente",
  "BIBLIOTECA NACIONAL (Brasil)" (4.3.2.13). In the citation, only the entry
  element, as typed: "(Brasil, 1995)", "(Universidade Federal do Rio de
  Janeiro, 1998)", and an acronym stays one, "(IBGE, 2011)" (4.1.1.2; NBR
  10520:2023, 6.1.1.2 and 6.1.1.3). `shortauthor` still wins. A first fix, on
  2026-09-17, kept the old typing rule and converted the capitals back in the
  citation, which turned "IBGE" into "Ibge"; the maintainer reversed the rule
  on 2026-09-18.
- **A citation by title entry reads "(Inglês, 2012, p. 7)", and a long title is
  cut** (#138). 4.1.1.1.2 indicates "pelo título de entrada, seguido do ano de
  publicação do documento, separados por vírgula e entre parênteses", 4.1.1.2(a)
  writes it with the initial capital only, and its example is "(Inglês, 2012,
  p. 7)" for "INGLÊS: guia de conversação". `authoryear-comp` set the title in
  italics (or quotes, by entry type) and separated it from the year with a
  space: "(Guia 2012, p. 7)". `citetitle` is now plain for every type, and
  `nonameyeardelim` is a comma. The title is cut as NBR 10520:2023 — the edition
  the Manual adopts — requires in 6.1.1.4: the only word of a one-word title;
  the first word and "[...]" of a longer one, "(Anteprojeto [...], 1987)"; and
  an initial article or monosyllable with the next word and "[...]", "(A flor
  [...], 1995)", "(Nos canaviais [...], 1995)". The subtitle never enters, in
  the `subtitle` field or typed after ": " in the title, and `shorttitle` wins.
  `\citetitle` still prints the whole title.
- **The month is abbreviated in the language of the publication** (#146).
  4.3.5.5.1: months "devem ser abreviados no idioma original da publicação, de
  acordo com o Anexo A da NBR 6023", and 4.3.2.2 shows "Sept. 2021" for an
  English article; the class used `\mkbibmonth` in the document's language
  ("set. 2021"). The month now comes from the tables of NBR 6023 Annex A for
  Portuguese, English, Spanish, French and Italian, chosen by the entry's
  `langid`. Only the month changes — biblatex's `autolang` would also switch
  "Disponível em" and "Acesso em", which belong to the work, not to the cited
  document. Without `langid` the document's language applies, as before. The
  tables were checked letter by letter against Annex A of NBR 6023:2025, the
  edition the Manual cites, and the annex's German table was added, for a
  cited work in German (`langid = {ngerman}`): "März 2021".
- **Film and game: "Direção: Walter Sales Júnior", and the version in place
  of the edition** (#143). The examples of 4.2.9 write "Direção: Ridley Scott.
  Produção: Michael Deeley." in direct order, and 4.3.4 treats the version of
  an electronic document as its edition, before the imprint. `director` and
  `producer` were literal lists, printed as typed ("Direção de Sales Júnior,
  Walter"), and the version closed the entry. The two fields are now name
  lists, printed in direct order after the label and a colon, with the labels
  shortened accordingly in the five languages; the version moves before the
  imprint.
- **A part of a monograph carries the whole book after "In:"** (#134).
  4.2.1.3 asks for the complete reference of the monograph — author, title and
  subtitle, repeating the author when it is the same as the part's — and its
  examples put the chapter before the pages, after a full stop: "cap. 1, p.
  23-64". `ufrj:partdriver` printed only the organizer and `booktitle`, so
  `bookauthor` and `booksubtitle` vanished, and the chapter came after the
  pages ("1994, cap. 3"). The book title follows the rule of #131 (highlight on
  the title only, subtitle after a colon), "cap." is lower case, and the entry
  now ends through `doi+eprint+url`, so a chapter's DOI is printed too.
- **Theses and dissertations from the standard BibTeX types** (#137).
  4.3.8.3 asks for the type of work, the degree and course in parentheses, the
  academic affiliation, place and date — "Dissertação (Mestrado em …) —
  Vinculação, Local, ano". The `@mastersthesis` and `@phdthesis` entries that
  Google Scholar, Zotero and JabRef export came out as "Diss. de mestr.
  COPPE/UFRJ…" and "Tese Universidade…": no degree, no dash; and a type typed
  in full with a course printed "( em Engenharia …)". Now `mathesis` reads
  "Dissertação" with the degree "Mestrado" in the five languages; the
  parenthetical is built by one macro with three cases — degree and course,
  degree alone ("(Mestrado)"), course alone — and never "( em"; and the em dash
  before the institution uses `\setunit`, since the starred form only fired
  when the course had printed something.
- **Book and report in the ABNT order** (#133): the edition as number, full
  stop and abbreviation ("3. ed.", 4.3.4; a literal such as "2. ed. rev." is
  printed as typed), the number of volumes in the physical description after
  the imprint ("2 v.", 4.3.6.1), and the series at the end, in parentheses,
  with a comma before its number ("(Coleção Saber, 13)", 4.3.7). The class used
  biblatex's `book` and `report` drivers, which put volumes and series before
  the imprint, and `brazilian.lbx` wrote the edition as an ordinal ("3ª ed.").
  The two drivers are biblatex's own, reordered; in a report the number goes
  with the series when there is one, and with the type otherwise.
- **The translator in direct order, and the original title in a note**
  (#135). 4.3.2.10 transcribes other responsibilities after the title as the
  title page has them — "Tradução Ruth Rocha", "Tradução de Aurélio Buarque de
  Holanda" — and 4.3.8.1 closes the reference with the original title,
  "Tradução de: Moving house.". The translator used the author's name format
  ("Trad. por ALMEIDA, Julia"), and no driver printed `origtitle`. A name
  format without the list's capitals serves `bytranslator`, the Portuguese
  string is "Tradução de", and the `origtitle` note enters before the DOI and
  the address in the five languages.
- **The DOI reads "DOI: https://doi.org/<doi>"** (#136), before "Disponível
  em:", as the examples of 4.2.3.5 and 4.2.4.3 write it. biblatex's format set
  the acronym with `\mkbibacro` — small caps, which Latin Modern Sans does not
  have, so the log warned "Font shape T1/lmss/m/sc not available" — and printed
  only the identifier. A value that already carries the full address is
  printed as it came.
- **Numeric system: parentheses, unbracketed list, and a warning with
  footnotes** (#140). 4.1.1.1.1 gives the number two forms — "entre parênteses
  (alinhadas ao texto)" or superscript — with the page after a comma, "(1, p.
  30)"; `ufrj-numeric` inherited `numeric-comp`'s brackets in the citation and
  in the list labels. `\cite`, `\parencite`, `\smartcite` and `\textcite` now
  use parentheses (`\supercite` is the superscript form), and the list numbers
  carry no brackets. The same section says the numeric system "não deve ser
  utilizado quando há notas de rodapé": under `numbers`, the first footnote
  raises a class warning citing 4.1.1.1.1. The warning lives in
  `\@makefntext`, because the class's own `\@footnotetext` never runs —
  `setspace` replaces it, and that is the one `hyperref` wraps.
- **Same surname, same year: initials, then the full given name, after the
  surname** (#139). 4.1.1.2(b) shows "(Braga, O., 1966)" and "(Braga, Orlando,
  1987)"; the class wrote "(Orlando Braga, 1987)", and disambiguated even when
  the years differed. The `uniquename=false` of `ufrj.bbx` never took effect,
  because `authoryear-comp.cbx`, loaded after it, turns `uniquename` back on.
  The option now lives in `ufrj.cbx` as `minyearfull` — disambiguate only when
  the year coincides too — with a `labelname` format that writes the surname,
  a comma and the initial or the full given name.
- **An initial article or monosyllable does not count in the alphabetical
  order, and goes to capitals with the next word** (#141). 4.2: "os artigos e
  palavras monossilábicas não são considerados para efeito de alfabetação",
  with the example "O PERFIL administrativo brasileiro". The list sorted by the
  whole title, and that entry fell among the surnames in O, before OLIVEIRA. A
  style source map stores the title without its initial article or
  monosyllable — the prepositions, contractions and conjunctions of one
  syllable — in `sorttitle`, in the five languages of the class; the printed
  title does not change. The same list now decides the capitals of an entry by
  title (4.3.2.14; NBR 6023:2025), "NOS CANAVIAIS, mutilações...", where only
  Portuguese and English articles counted, and the cut of the title in the
  citation (#138). A monosyllable that is a full word, such as "Sol", counts.
- **The subtitle follows the title after a colon, out of the highlight**
  (#131). 4.3.3: "o título deve ser separado do subtítulo por dois pontos. Os
  títulos dos documentos referenciados devem ser destacados" — the highlight
  belongs to the title. biblatex's `title` macro separated them with a full
  stop and printed both inside the title format, which is where the bold and,
  in an entry by title, the capitals of the first word are applied: the
  subtitle came out after a full stop, in bold, and in an entry by title in
  capitals too ("GUIA. PARA desenvolver"). The title now goes alone into its
  format, and the subtitle follows with `\subtitlepunct` = colon.
- **"In:", "et al.", "[S. l.]" and "[s. n.]" are set in italics** (#132).
  4.1.2.2: "todas as expressões latinas e suas abreviaturas devem ser colocadas
  em itálico"; 4.2.1.3(c) says it of "In:" in particular. All four came out
  upright. "In:" is the `in:` macro, "et al." the `andothers` string of the
  five language files, and "[S. l.]"/"[s. n.]" — which the author types in the
  `.bib` as location and publisher — are wrapped by a
  `\DeclareStyleSourcemap`, so a map the author declares in the preamble does
  not interfere.
- **Date ranges are separated by what they join** (#142): a slash between
  months of the same year ("jan./jun. 1981", 4.3), a hyphen between years
  ("1969-1973"), and a current periodical reads "1935- ." — "o ano de início de
  publicação seguida de hífen, um espaço e ponto" (4.3.5.5.1). The class had a
  single separator, the slash, and printed "1935/."; its own reference answer
  key recorded that as an accepted divergence, a mark now removed from
  `exemplo.bib` and from the adversarial base so the checker enforces the
  norm. The three cases are told apart by the fields: an open range has
  `endyear` defined and empty.
- **Page ranges take a hyphen** (#145), in the list and in the citations, as
  every example of the Manual writes them ("p. 7-16"; "HANSEN, 1992, p.
  347-361"). biblatex used an en dash, and redefining `\bibrangedash` in the
  style was not enough: each biblatex language file sets the en dash in the
  language's *extras*, which run at every language switch — at the start of the
  list and in each citation. The hyphen now goes through
  `\DefineBibliographyExtras`, which runs after them, for the five languages.
- **The list of references is aligned to the left margin only** (#118). 4.2:
  "as referências são alinhadas somente à margem esquerda (não utilize o
  recurso justificar do editor do texto), possibilitando a identificação de
  cada documento individualmente". The list was justified, and TeX hyphenated
  to justify — a surname or a title broken at the end of a line hinders exactly
  the identification the norm asks for. `\AtBeginBibliography` now sets
  `\raggedright` and infinite hyphenation penalties; long URLs still break
  where the `url` package lets them.
- **The examples follow the Manual in their content, too** (#149). The two
  algorithms of `max-exemplo` had no source line (2.10); the funding agencies
  on the additional sheet had no accents; a Portuguese work had a chapter
  "Using BibLaTeX" and another "Alguns outros exemplo úteis"; the keywords of
  `max-exemplo`, `min-exemplo`, `example_pt` and the generator began with a
  capital, and 3.1.2.1.4 asks for lower case except proper and scientific
  names (Annex E shows capitals; the text wins); `exemplo.bib` listed two
  references twice under different keys; `\TeX Studio`, `\CoppeTeX os` and
  friends swallowed the space after the logo; the list of abbreviations carried
  test entries ("IoT ordenado como iot"); the jurisprudence example typed
  "Brasil." where the jurisdiction as author goes in capitals (the decision of
  #144); and both `exemplo.bib` and `ufrj.bib` cited the SiBI Manual as the 9th
  edition of 2025, while the edition in force is the 9th revised, 2026. One
  item was the class's: `\autoref` to an algorithm read "algoritmo 6.1" under
  a caption saying "Algoritmo", because `algorithm2e` defines its autoref name
  in lower case; it now takes the caption name.
- **Appendices, annexes and alineas go past Z with doubled letters** (#127).
  3.1.4.4 says that when the alphabet runs out the annexes take doubled capital
  letters, and 2.6(f) says the same of the alineas; the 27th of any of them
  stopped the compilation with LaTeX's "Counter too large". The class now
  patches `\@alph` and `\@Alph` themselves — 27 is AA, 52 is ZZ, then three
  letters up to ZZZ — instead of putting a new macro in each place that numbers
  by letter: `enumitem` expands a list label once, when the list is built, so a
  conditional written in the label froze with the counter still at zero. Inside
  `\@alph` the count sits where LaTeX already expands it at the right moment,
  and one fix serves the alinea label, a `\ref` to it, and the appendix and
  annex letters.
- **A subalinea is marked with a hyphen, under the first letter of its alinea**
  (#121). 2.6 asks for three things: the hyphen and nothing else; the hyphen
  under the first letter of the text of the corresponding alinea, one space
  from the text; and the following lines of the subalinea under its own first
  letter. The class used an en dash and a fixed 1.8 em indent, which falls
  under no letter.
- **The line numbers of a listing stay inside the margin** (#120). The five
  language styles (`python`, `java`, `xml`, `html`, `prolog`) number the lines
  on the left; without `xleftmargin` the `listings` package indents the code
  and leaves the number where it was, about 2.6 cm from the edge, outside the
  3 cm margin of 2.3. The global `\lstset` is unchanged, so a plain
  `lstlisting` still starts at the margin.
- **Footnotes hang from the mark, and no longer split across sheets** (#117).
  4.2 says that a reference in a note is aligned to the left margin of the text
  and that, from its second line on, the text sits under the first letter of
  the first word, "de forma a destacar o expoente"; what holds for the
  reference holds for the note. The class used book's `\@makefntext`, which
  indents the mark by `\parindent` and returns the second line to the margin,
  so the mark was buried in the block. `\interfootnotelinepenalty` is now
  infinite: half a note on the next sheet separates the mark from what it
  explains.
- **The reference above each abstract is composed like the references in the
  list** (#119). 4.2 asks for one presentation for every reference in the work,
  and Annex E shows it aligned to the left margin with the title highlighted.
  This one was justified, set the title flat and separated the vinculação
  acadêmica with an en dash, while the `thesis` driver of `ufrj.bbx` sets a
  thesis title in bold and separates with an em dash: the same reference came
  out in two shapes in the same work. It is now left-aligned, with the title in
  bold, the subtitle out of the bold, and the em dash.
- **LuaLaTeX printed "nº" as "nž"** (#152). The class loaded `fontenc` with T1
  under every engine. A Unicode engine sends each input character straight to
  the font, and in T1 the slot of `º` holds `ž`. So under LuaLaTeX, `º ª § ° « »
  ± × µ · ² ½ ¿ ¡` printed as other letters (`ž ł ğ ř ń ż ś Œ ţ ů š ¡ £ ą`), and
  `— – “ ” ‘ ’ … € œ Ł ő` vanished, with only a "Missing character" line in the
  log. Portuguese accented letters were right, because T1 matches Latin-1
  there, so nobody saw it. Unicode engines now keep TU, LaTeX's default for
  them, with the same Latin Modern in OpenType. The shape declarations that
  keep substitution messages out of the log exist for TU too. The fixed
  typewriter fonts of the language listing styles (`\pythonstyle`,
  `\xmlstyle`…) use Latin Modern Mono under LuaLaTeX, because txtt has no
  OpenType version. pdfLaTeX output does not change. The LuaLaTeX adversarial
  twin now matches the Manual's references with no divergence and is still
  PDF/A-2b.
- **`exemplo.bib`: the master's dissertation example** (`m-diss`) printed
  "1997. 203 f. Memória Social e Documento Centro de Ciências Humanas…",
  without "Dissertação (Mestrado em …)" or the dash (4.2.1.1). The course was
  in `type`, and the `mscdiss` type was missing (#147). The comments in
  `exemplo.bib` and the class manual also said half the entries used the
  Portuguese synonyms, but none has since the database moved to English names.

### Documentation

- **The abstract does not have to fit on one sheet** (#153). The class manual,
  `manual.tex`, a regression test and section 8 of the COPPE norm said that
  3.1.2.1.4 of the UFRJ Manual requires it. The 2026 Manual asks for 1.5
  spacing, a single paragraph and 150 to 500 words, and says nothing about the
  number of sheets. A 500-word abstract with all five elements takes more than
  one A4 sheet anyway. `resumosemreferencia` and `\setupabstracts` remain for
  whoever prefers a single sheet.

## [5.0] — 2026-09-15 — The UFRJ class and the COPPE unit style

The class that was `coppe` is now **`ufrj`**, and implements the UFRJ/SiBI
Manual only. Everything that belongs to COPPE — the institute's name, the
thirteen Programas, the right-hand logo, the phrases the Norma COPPE fixes, the
norm the colophon cites — moved out of the class into the **unit style
`ufrj-coppe`**. Another unit of UFRJ gets its own style and the class does not
change. A COPPE document keeps its pages except for the colophon sentence that
names the class, and a work begun with `\documentclass{coppe}` compiles as it
is. What to change, and when, is in
[`MIGRATION_v4_to_v5.md`](./MIGRATION_v4_to_v5.md).

### Breaking changes

- **The class is `ufrj`, and so is every file generated from it**: `ufrj.cls`,
  `ufrj.bbx`, `ufrj.cbx`, `ufrj.dbx`, `ufrj-numeric.bbx`/`.cbx`,
  `brazilian-ufrj.lbx` and the other language packs, `ufrj-lang-spanish.def`
  and the other two, `ufrj.ist`, `ufrj.bib`, and the manuals `ufrj.pdf` and
  `ufrj-quickref.pdf`. The sources are `src/ufrj.dtx` and `src/ufrj.ins`.
- **A COPPE work starts with two lines**:

  ```latex
  \documentclass[dsc]{ufrj}
  \usepackage{ufrj-coppe}
  ```

  Without the style, `\department{PESC}` stops with
  ``Class ufrj Error: Programa `PESC' nao declarado``: a department code that no
  unit declared is now an error, where 4.1 printed a cover without the Programa.
- **`coppe.cls` is now a compatibility class** of a few lines. A 4.1
  `coppe.cls` left in the work's folder keeps loading 4.1, and must be replaced;
  so must a 4.1 `latexmkrc`, which runs makeindex with `coppe.ist`.
- **A language pack written by an author** must be renamed
  (`ufrj-lang-<language>.def`, `<language>-ufrj.lbx`) and loses what is
  institutional: the keys `universityname`, `cityname`, `statename` and
  `countryname`, which no code ever read, are gone, and the start of
  `abstracttail` ("à COPPE/UFRJ") is the new key `tounit`.

### Added

- **The unit interface**, public and documented in `ufrj.pdf`, section "A
  instituição e a unidade": `\ufrjdeclareunit`, `\ufrjdeclareprogram`,
  `\ufrjdeclarelogos`, `\ufrjdeclarenorm` and `\ufrjdefunitstring`. The texts of
  a unit live in their own table, which wins over the class's and the language
  packs' whichever was loaded first.
- **`src/ufrj-coppe.dtx` and `src/ufrj-coppe.ins`**: the COPPE style, the
  compatibility class, and every example document — `min-exemplo.tex`,
  `max-exemplo.tex`, the five per-language examples and the covers sheet —,
  with their own manual, `ufrj-coppe.pdf`. `ufrj.ins` generates no document.
- **The class alone composes a work of UFRJ**: the cover reads "Programa de
  Pós-Graduação em …", the abstract says the work was presented "à UFRJ", the
  colophon cites the SiBI Manual, and the Programa is declared in the preamble
  with `\ufrjdeclareprogram`. It is the way for a unit that has no style yet.
- **The old names keep working** while `ufrj-coppe` is loaded:
  `\copperdefstring`, `\coppestring`, `\coppemainstring`,
  `\coppeforeignstring`, `\usecoppelanguage`, `\newcoppefloat`,
  `\coppetexfinalpage`, the six colophon pieces `\coppefinal…` (a
  `\renewcommand` by the old name still changes the colophon), the page style
  `coppe`, the `.bib` field `coppedegree`, and the internal names that `.toc`,
  `.lab` and the list files written by 4.1 contain, so the first compilation
  after the update reads them without error.
- **Four regression tests of the split.** `rtu01` composes a work with the class
  alone and forbids every COPPE phrase in the PDF; `rtu02` composes one with a
  made-up unit style that uses only the public interface; `rtu03` compiles a 4.1
  work — `\documentclass{coppe}`, old names, a `.toc` written by the old class;
  `rtu04` reads the class, the bibliography styles, the language packs and the
  glossary style that `ufrj.ins` generates, and fails if one names COPPE or any
  of its data.

### Changed

- **The colophon names the class and the project apart**: "Foi utilizada a
  classe ufrj, do projeto CoppeTeX, versão v5.0". It said "a classe CoppeTeX",
  and CoppeTeX is the name of the project, not of a class. `manual.pdf` and
  `max-exemplo.pdf`, which also said "classe CoppeTeX", say the same.
- **The norm the colophon cites is the unit's**, declared with
  `\ufrjdeclarenorm`: the Norma COPPE under `ufrj-coppe`, the UFRJ/SiBI Manual
  with no unit.
- **The documentation follows the split.** `ufrj.pdf` is the class and the
  interface a unit style uses; `ufrj-coppe.pdf` is only what COPPE declares, the
  table of the thirteen Programas, the old names and how to start a new unit;
  `manual.pdf` is the norm of UFRJ with COPPE as the example, with a new chapter,
  "O que é de cada unidade". `CONTRIBUTING.md` has a section on adding a unit
  style.
- **`NORMA_COPPE_2026`**, section 16, names the class `ufrj` with the style
  `ufrj-coppe` as the implementation of reference from 5.0 on.
- **The tools know both sources**: `tools/build-check.ps1` runs both `.ins` and
  composes both manuals, and `painel.py`, `versao.py`, `conferir-manual.py`,
  `geradocvazio.py` and `mk-adversativa.py` handle the style, the compatibility
  class and the second `.dtx`. The empty-document generator writes
  `\usepackage{ufrj-coppe}`.

### How it was checked

Three steps, each compared with the state before it through an image of every
page of the 33 documents built: COPPE isolated in one block of the `.dtx`
(`22e7dc9`, all 33 identical, and also word by word, with coordinates, and in
the XMP), the rename (`fc0eb20`, the differences only in text that names the
class) and the two sources (`547bf45`, only `max-exemplo` differs: the code it
shows gained the line `\usepackage{ufrj-coppe}`).

## [4.1] — 2026-09-14 — Revision of the 4.1 release

Still version 4.1: these are corrections to the release published on
2026-09-10, and the release archive was rebuilt from `dist/`.

### Breaking changes

- **The class no longer loads a math font.** `amssymb` used to come with the
  class under pdfLaTeX, and the class warned under LuaLaTeX when neither
  `amssymb` nor `unicode-math` was loaded. The math font is now the author's
  choice. A document that uses `\mathbb`, `\hbar`, `\varnothing` and friends must
  load it in the preamble; `example.tex` and the empty-document generator carry
  the block that picks by engine (#90):

  ```latex
  \ifPDFTeX
    \usepackage{amssymb}
  \else
    \usepackage{unicode-math}
    \setmathfont{Latin Modern Math}
  \fi
  ```

- **The licence file is `COPYING.txt`.** Overleaf does not open a file without
  an extension.

- **The advisors head the board on the approval sheet by default.** 3.1.2.1.3(e)
  of the UFRJ Manual says "o orientador deve aparecer em primeiro lugar, por ser o
  presidente da banca", and the class used to leave the advisor out unless
  `orientadorexamina` was given. The new option `semorientadornabanca` lists
  the examiners only; `orientadorexamina` is still accepted and does nothing.

- **Links have no highlight by default.** hyperref's own default drew a frame
  around every link (red, green, cyan), which TeXstudio and Foxit show, and
  2.1(b) of the UFRJ Manual wants the text in black. Links stay clickable. New
  options: `linkscommoldura` (on-screen frame, not printed) and
  `linkscoloridos` (coloured link text, against 2.1(b)). `semlinks` is still
  accepted and now confirms the default. A `\hypersetup` in the preamble wins
  over all of them.

- **`listasnosumario` is documented as against the norm.** NBR 6027 keeps the
  pre-textual elements out of the sumário, and the UFRJ Manual's model
  sumário (3.1.2.1.6) opens at "1 INTRODUÇÃO". The option stays, off by
  default, for a Programa that requires the opposite; `coppe.pdf`,
  `manual.tex`, `max-exemplo.tex` and the document generator now say so. The
  generator also offers `semorientadornabanca` instead of the no-op
  `orientadorexamina`.

- **`example.tex`, `example.bib` and `tipos.bib` are gone.** In their place:
  `min-exemplo.tex` (only what the norm makes mandatory), `max-exemplo.tex`
  (everything the class offers) and one database, `exemplo.bib`. `manual.tex`
  has its own `manual.bib`, with the same entries it always printed (#102).

### Added

- **Automatic glossary** (3.1.4.2): `\makeglossarylist` in the preamble,
  `\glossaryterm[key]{term}{definition}` where the term appears,
  `\printglossarylist` after the references. Alphabetical, accents included,
  same look as the hand-written `theglossary`, which keeps working. The
  document generator offers both forms.
- **The class runs makeindex by itself** at the end of every compilation
  (restricted shell escape, on by default in MiKTeX and TeX Live), so the lists
  of abbreviations, acronyms and symbols, the glossary and the index appear in
  TeXstudio, TeXworks or any editor that runs only pdflatex. Before, they came
  out empty without `latexmk`. Option `semmakeindex` turns it off.
- **Index entries sort alphabetically with accents.** makeindex sorts by byte,
  and every accented word landed after "z". The class gives each accented
  level of an entry an unaccented sort key; an author's own `key@entry` always
  wins. Works with `makeidx` and `imakeidx`, pdfLaTeX and LuaLaTeX. The index
  cross-references read "ver" / "ver também" (NBR 6034) instead of babel's
  "veja".
- **`max-exemplo.tex`** explains the glossary and the index in both forms
  (automatic and manual), several indexes with `imakeidx`, and titles the
  index by its function as NBR 6034 asks ("Índice de Assuntos"). It gains a
  section with a definition, a lemma, a theorem, a corollary, an example and a
  remark (`amsthm`, Cauchy–Schwarz), and text in the chapters, appendices and
  annexes that were empty. `manual.tex` has a new chapter, "Glossário e
  índice"; `coppe.pdf`, a new section.

### Changed

- **The examples are titled by what they are**: "TÍTULO DO TRABALHO: um
  exemplo mínimo de uso do CoppeTeX", "…máximo…", "…em inglês", "…en
  español", with the second half as the subtitle.
- **Every listing breaks long lines**, not only the language styles: a plain
  `lstlisting` wraps too, and the continuation starts after a curved arrow
  (↪). The arrow is black by default; the new option `setavermelha` makes it
  red, as it always was before.
- **The long table's last page says "(conclusão)"**, not "Continua na próxima
  página"; intermediate pages say "(continua)" and "(continuação)", the IBGE
  tabular terms the Manual follows.
- **Every command has an English name**, and the shipped documents use them:
  `\defineacronym`, `\useacronym`, `\makeloacronyms`, `\printloacronyms`,
  `\approvaldate`, `\concentrationarea`, `\researchline`, `\productiontype`,
  `\linkedproject`, `\projectname`, `\fundingagency`, `\catalogcard`,
  `\setupabstracts`, `\epigraph`, `\listofframes`, `\listofprograms` and the
  `framefloat` environment. Values too: `\productiontype{bibliographic}`,
  `\linkedproject{no}`; and the bibliography field `newspapersection`. The
  Portuguese names keep working. algorithm2e runs with `onelanguage`, so
  `\For`, `\While`, `\KwData` print Portuguese words in a Portuguese work
  (#102).
- **The databases use biblatex names** for every entry type and field; the
  reference lists come out identical (#102).
- **The minimal and the maximal example** (#102). `max-exemplo.tex` adds to
  the former example a subtitle, an epigraph (new command `\epigrafe`), XML,
  HTML and Prolog listings, a glossary and an index.
- **The class manual discusses** compile time on Overleaf and the
  alternatives (paid plans, compiling on Windows, Linux and macOS), LaTeX
  editors, and the reference managers JabRef, Zotero and Mendeley with their
  Overleaf integration.
- **The list of symbols follows the order of appearance** in the text, as
  3.1.2.2.7 of the UFRJ Manual asks: each symbol takes the position of the first
  time it is registered, and registering it again does not repeat it. The new
  option `simbolosalfabeticos` restores the alphabetical order, with the
  optional sort key of `\symbl` (#100).
- **A separate list of acronyms**, as 3.1.2.2.6 recommends: `\makelosiglas` in
  the preamble and `\printlosiglas` among the lists. Acronyms from `\sigla` and
  from the new `\acron[key]{ACRONYM}{meaning}` go there, and the other list is
  titled "Lista de Abreviaturas". Without `\makelosiglas` nothing changes: the
  acronyms stay in the list of abbreviations, titled "Abreviaturas e Siglas".
  latexmkrc, the build scripts and the empty-document generator know the new
  `.sgx`/`.lsg` pair. `example.tex` uses the separate list, and with it needs
  `morewrites` (seventeen write streams) (#101).
- **`example_pdfa.tex` is gone**: `example.tex` itself compiles with `pdfa`, and
  the PDF/A scope of the build validates it (#99).
- **`morewrites` gets the free real write streams** (`allocate`). Every stream
  it managed used to be virtual, so each write went through `\jobname.mw`:
  `example.tex` opened that file 772 times per pass. Now only what exceeds
  sixteen goes through it: 118 opens, the same PDF, about 2 s (a quarter) less
  per pdfLaTeX pass. The package stays — a work with an index and a glossary
  overflows the sixteen streams without it (#95, #96).
- **`example.tex` compiles as PDF/A-2b** (`\documentclass[dsc,pdfa]{coppe}`) and
  explains why in a section of its own; the five per-language examples explain
  it in their own language, and the class manual has a new section *Por que
  PDF/A* (#86).
- **UTF-8 everywhere.** TeX accent sequences (`\'a`, `\c c`, `{\~ a}`) became
  UTF-8 characters in the `.dtx` — manual, class strings, language packs, `.bib`
  databases, examples — in the COPPE norm and in the tests. The `listings`
  `literate` table keeps its escapes on purpose (#88).
- **Copyright** unified as 2008–2026 and the four authors in every header, and
  the AI-support note names the models the commits record (#92, #93).
- No `\paragraph` in the class manual; `example.tex` shows the five section
  levels, with the one `\paragraph` there is.
- **No more `\CharacterTable` and `\CheckSum`.** The current `doc`
  documentation lists both as obsolete ("neither should be used in new
  developments"): they guarded against mail gateways that mangled files. The
  table was written with `%%`, which docstrip copies into the header of every
  generated file — class, styles, `.bib` databases, examples — where it was a
  dead comment. Both are gone from `coppe.dtx`, and the manual build no longer
  logs "This macro file has no checksum!". Regression test r94 keeps them out.

### Fixed

- **latexmk (and so Overleaf) ran pdfLaTeX five times and then failed** with
  "pdflatex needed too many passes", on every document made with the class. The
  measured width of the table-of-contents number column alternated between
  42.4 pt and 13.2 pt on each run, so the `.aux` never settled: the measuring
  macro was not protected, and chapter entries go through `\MakeUppercase`,
  which expanded it. With `\protected` the build of `example.tex` stops at four
  passes and finishes cleanly — 75 s to 58 s together with the `morewrites`
  change (#98, #95).
- **`example.tex` compiles with no warning at all**: 0 LaTeX/package warnings,
  0 Underfull/Overfull boxes, 0 font substitutions (#94). On the way:
  - no more "Although slower, you should try compiling with LuaLaTeX" (#89);
  - `lmss/m/it`, `lmss/bx/it`, `lmtt/bx/n` and neighbours are declared directly,
    so no "Font shape … not available" (#87);
  - duplicate PDF destinations `page.2` (folha adicional and approval sheet) and
    `chapter.A`/`chapter.B` (appendix and annex with the same letter — a table of
    contents link to an annex could land on the appendix);
  - under `pdfa`, the five hyperref "already been used" warnings and the pdfx
    colour-model warning.
- The TikZ example has its caption above the figure, as the class's own rule
  says (#91).
- **The subtitle appears on the abstract sheets**, in the language of each
  sheet. `\foreignsubtitle` was stored and never printed anywhere (#102).
- **Column-one comments in the examples reached the student.** docstrip
  removes lines starting with a single `%`, and the explanatory comments of
  the examples' preambles never made it into the generated files.
- `tools/versao.py` no longer reports line-ending differences between `dist/`
  and `src/` as divergences (#85).
- `tools/conferir-referencias-cruzadas.py` no longer crashes when the log is on
  a different Windows drive from the repository (regression test r90).

### Documentation

- When to turn `morewrites` off, and when not to, with the stream cost of each
  list, index and glossary (#96).
- Which front-matter lists the UFRJ Manual makes mandatory (only the table of
  contents) and which are optional, in the manual, the quick reference, the norm
  manual and before the lists in `example.tex` (#97).

## [4.1] — 2026-09-10 — Conformance with the revised UFRJ/SiBI Manual (2026)

The September series aligned the class with the **9th edition, revised
(2026)** of the UFRJ/SiBI *Manual para Elaboração e Normalização de Trabalhos
Acadêmicos*, against which it had never been checked. That edition absorbs
three institutional decisions: exclusively digital deposit (CEPG Res.
246/2023), the writing languages of art. 57 of CEPG Res. 302/2024, and the new
CAPES data-collection sheet.

The item-by-item verification that produced this release is in
[`REVISAO_SIBI.md`](./REVISAO_SIBI.md); what changed for thesis authors is in
[`MIGRATION_v3_to_v4.md`](./MIGRATION_v3_to_v4.md), section 4; the proposal put
to the CPGP is [`PROPOSTA_CPGP.md`](./PROPOSTA_CPGP.md).

### Breaking changes

- **`\advisor`, `\coadvisor` and `\examiner` changed argument order.** The
  treatment (`Prof.`) was the first mandatory argument and the institution an
  optional one; now the treatment is the OPTIONAL argument and comes empty by
  default, and the institution is the last mandatory argument and may be left
  blank. 3.1.2.1.3(e) asks for name, titulação and institution, and asks for no
  treatment at all.

  ```latex
  \advisor{Ana}{Lima}{D.Sc.}{UFRJ}   % was \advisor[UFRJ]{Prof.}{Ana}{Lima}{D.Sc.}
  \examiner{Bia Sousa}{Ph.D.}{UFF}   % was \examiner[UFF]{Prof.}{Bia Sousa}{Ph.D.}
  ```

  To convert a document: drop the treatment from the front, drop the brackets
  from the institution, move the institution to the end. `MIGRATION_v3_to_v4.md`
  §4.4 has the rule and the two questions everyone asks.

- **Sans-serif is now the default.** `comserifa` restores the serif family.
  `semserifa` is still accepted and now does nothing, so a pre-4.1 document
  still compiles. Neither the Manual nor the COPPE norm prescribes a family,
  and the Manual itself is set in Arial.

- **No signature rules on the approval sheet.** The deposit has been digital
  only since CEPG Res. 246/2023, so there is nothing to sign by hand. The
  `assinaturas` option is still accepted and only warns.

- **The approval sheet lists only the examiners.** It records who examined the
  work, and the advisor conducted it. The new `orientadorexamina` option puts
  the advisors and coadvisors back, ahead of the examiners, for the Programas
  that seat the advisor on the board. Before this there was no choice, and the
  only way out was not to declare the advisor at all — which also removed them
  from the capa and the folha de rosto, where they belong.

- **No page numbers in the abbreviation and symbol lists.** 4.1.1 describes both
  as an alphabetical list of the term and its MEANING, and asks for no location;
  the folio was inherited from building the two lists with the index machinery,
  where the page is the point. The dot leaders went with it, which also fixes the
  long description that used to break awkwardly before a trailing number.

- **No date given, no blank rule.** Without `\dataaprovacao` the approval sheet
  now reads "a ser determinada", in the main language of the work, instead of
  drawing a rule to fill in by hand. Nobody writes on a PDF.

### Added

- **`\configuraresumos{…}{…}{…}{…}` — the abstract sheet is five elements, and
  four of them are optional.** The five are page identification (the "Resumo da
  Tese apresentada à COPPE/UFRJ…" sentence), title and author, advising, the
  work's own bibliographic reference, and the abstract itself. **Only the
  abstract itself is mandatory.** The command takes four booleans, in that
  order, and applies to **every abstract and every language** in the document —
  three abstract sheets with different layouts in one work are not a choice,
  they are an oversight. All four are on by default, which is the sheet of
  Annexes E and F. A value that is neither `true` nor `false` is a class error:
  a switch that silently keeps the previous state is discovered in the
  deposited PDF.

  ```latex
  \configuraresumos{true}{true}{true}{false}   % sem a referência
  \configuraresumos{false}{false}{false}{false} % só o texto do resumo
  ```

- **The colophon reports the engine and the machine, and nothing in it is
  written by hand.** `\coppetexfinalpage` now prints the engine and its
  version, the engine's own banner (which names MiKTeX or TeX Live), the LaTeX
  format date, the font family and encoding **in force**, the biblatex version,
  the date, the hour, and the operating system and machine. Every item is asked
  of the engine at composition time. Under LuaLaTeX the machine name comes from
  `os.uname()`; pdfLaTeX and XeLaTeX can only tell whether the system is
  Windows, and when even that is unknown the sentence omits the system rather
  than inventing one. If you would rather not publish the machine name,
  `\renewcommand{\coppefinalsystem}{}` removes that clause.

- **The `.bib` files may live in a subfolder.** `\addbibresource{referencias/
  minha-tese.bib}` works on a local machine and on Overleaf, because biber
  opens the path relative to the document. It is also **safer** than the bare
  name: a bare name goes through the kpathsea search, and when the file is
  absent from the work's folder biber silently resolves it to the `.bib` of the
  same name shipped with the TeX distribution — and the thesis comes out with
  someone else's bibliography. With a path there is no search: either the file
  is there or biber stops. The empty-document generator writes the subfolder by
  default, and `tests/regressivo/r31` proves both halves.

- **`pdfa` class option** — PDF/A-2b output through `pdfx`, with the XMP
  metadata built from the document's own fields (Manual 2.2d). Validated by
  veraPDF 1.30.2, 144 rules.
- **Additional sheet with the catalog card** and the CAPES collection fields
  (3.1.2.1.2), mandatory since August 2026: `\fichacatalografica`, and
  `rascunhoficha` for a placeholder while the card is not yet issued.
- **`\coadvisor`** — the class had no coadvisor at all. The `coorientador`
  option additionally prints them on the abstract pages (off by default;
  the norm leaves it to each Programa).
- **Front page fields** — área de concentração, linha de pesquisa, subtitle,
  number of volumes, year of deposit.
- **Approval sheet** in the order of 3.1.2.1.3: date of approval, degree and
  institution of every member, advisor as president.
- **Keywords** at the end of all three abstracts (3.1.2.1.4).
- **The work's own reference at the top of each abstract** (3.1.2.1.4, Annexes
  E and F). The Manual says "sugere-se que o resumo venha antecedido por uma
  referência conforme apresentado no ANEXO E", and both model annexes show the
  resumo and the abstract opening with it; the class printed none. It is now
  composed by the class from the folha de rosto data — author, title, subtitle,
  city, year, work type, degree and Programa — so nobody types it. The same
  reference appears on all three abstract pages and always in Portuguese,
  because a reference describes a document and is not translated; only the title
  follows the language of the work. An exame de qualificação gets none: it is
  not deposited. `resumosemreferencia` turns it off for an abstract already at
  the 500-word ceiling, which the three added lines could push onto a second
  sheet.
- **Each abstract sheet is now entirely in its own language.** Everything the
  *class* writes on it — the opening sentence, the title, the month, the
  advisor and department labels, the keywords — follows the language of the
  abstract below it. It used to be pinned to Portuguese on the `abstract` page
  and to English on the `foreignabstract` page, whatever the languages of the
  work, so an English-written thesis came out with its English text under
  "Resumo da Tese apresentada à COPPE/UFRJ", the Portuguese title, "Maio/2026"
  and "Orientador:", and its Portuguese text under the English heading. A
  Spanish-written thesis was worse: with only two shapes available, the Spanish
  abstract and the Portuguese one came out under the **same** Portuguese
  heading, and no Spanish heading existed anywhere — in a language art. 57 of
  CEPG Res. 302/2024 admits for writing a thesis.

  The one thing that does not translate is the **Programa's name**: COPPE has an
  official name for each Programa in Portuguese and in English, and no other.
  On a Spanish, French or Italian sheet the Portuguese name is used, as a proper
  noun — the same rule as section 4 of the COPPE norm. The cover, the title page
  and the approval sheet are institutional identity and stay in Portuguese.

  Portuguese output is unchanged, character for character, which is how the
  change was verified. Guarded by `tests/regressivo/r25`, which compiles a work
  in each main language and checks, sheet by sheet, that every piece is in the
  right language *and* that no piece of another language is there.
- **`mscsem` — the Seminário de Mestrado**, a fifth work type. Some Programas
  require it — Mechanical Engineering among them — and it is technically *not* a
  qualifying exam: they are different moments of the course, with different
  boards and different purposes. Until now, whoever needed one typeset it as an
  `mscexam` and changed the title by hand, which comes out wrong on four sheets
  at once: cover, title page, approval sheet and the top of the abstracts. Like
  the two exams, it carries no CAPES sheet, no catalogue card and no reference
  above the abstract — it is not deposited in the library.

  The request came from outside, as [PR
  #61](https://github.com/COPPE-UFRJ/CoppeTeX/pull/61). That implementation
  edited the generated `src/coppe.cls`, which is overwritten at the next
  generation, and left out the flag that marks a work as undeposited — so the
  seminar would have come out with all three. Implemented here in
  `src/coppe.dtx`, where it survives, and guarded by
  `tests/regressivo/r24`, which exercises it in all five languages.
- **Fifth heading level** numbered and formatted (2.6).
- **`listasnosumario`** — restores the pre-textual lists to the sumário, which
  3.1.2.1.6 keeps out of it.
- **`semlinks`** — drops the colour and the frame from every hyperlink, for
  anyone who is going to print. The links stay clickable and the bookmarks stay
  in the reader's panel. It used to take a `\hypersetup` in the preamble, which
  worked but required knowing that the class loads `hyperref` and in what order.
- **A real message when a cover logo is missing.** `\includegraphics` finds the
  logos through the same search that found the class, so a logo installed beside
  `coppe.cls` needs nothing. What broke was copying `coppe.cls` alone into a
  project folder: TeX said "File `coppe-logo' not found" with no hint that the
  file ships with the class. It now says so, and names where to get it.
- **`comserifa`** — restores the serif family, now that sans is the default.
  Neither the manual nor the COPPE norm prescribes a typeface: 2.2(b) fixes the
  colour, the body size 12 and the smaller uniform size of the four items it
  lists, and says nothing about the family — the SiBI manual that carries the
  rule is itself set in Arial. `lmodern` brings both families as vector fonts,
  so either way the document is PDF/A material, which `tests/test_comserifa.tex`
  proves by asking for `comserifa` and `pdfa` at once and going through veraPDF.
- **The CAPES sheet as a framed table** — Annex H draws the five fields inside
  a closed frame, one cell each, with nothing to write on. The class did loose
  paragraphs with dotted fill rules; it now draws the frame.
- **`\newcoppefloat` usable in practice** — it wrapped `\newfloat` in a group,
  and since `\newfloat` defines the environment locally the author's new float
  vanished as soon as the group closed. Its list also came out unnumbered and
  without leaders. Author-declared floats are now numbered within the chapter
  like every other illustration, and `example.tex` declares one (`mapa`) and
  uses it twice.
- **`morewrites` / `semmorewrites`** — under pdfTeX the class now loads
  `morewrites` on its own when it is installed; a document that uses every
  list needs seventeen of TeX's sixteen output streams.
- **Single source.** `pdflatex coppe.ins` generates *everything distributed*:
  the class, the biblatex styles, the language packs, the `.bib` bases, the
  `.ist`, the five per-language examples, `example_pdfa`, the cover montage
  and the `latexmkrc`. No derived file is maintained by hand.
- **Verification harness** (not distributed): `tools/build-check.ps1` with
  scopes, `tools/watch-build.ps1`, `tools/prova.ps1` (the release proof),
  `tools/mk-adversativa.py`, and `tools/conferir-norma.py`, which measures the
  finished PDF against the Manual in centimetres and in order.
- **`tests/adversativa/`** (not distributed) — six complete documents, four in
  Portuguese, one per work type, plus one in English and one in Spanish of
  different types, each exercising everything the class offers at once,
  compiled under both engines. See *Verification* below for why six and not
  twelve.
- **`NORMA_COPPE_2026`** rewritten as a *differences* document against the
  UFRJ Manual, and **`PROPOSTA_CPGP.md`**, the text put to the CPGP for a vote.

### Changed

- **The abstract sheet is composed from the top, and its vertical spaces went
  from 44 mm to 30 mm.** A 500-word abstract — the limit of 3.1.2.1.4 — did not
  fit on one sheet with the five elements on, and one sheet is what the same
  item requires. The Manual prescribes none of those measures.
- **The three abstract environments now share one macro.** Each of them carried
  the whole leading block copied byte for byte, and that copy is what produced
  the two worst defects those sheets ever had: a fix landed in two of them and
  was missing from the third, and the third was always `brazilianabstract`,
  which only appears in a work written in Spanish.
- **The type of work is now demanded.** It is the only class option with no
  default, and nothing was checking for it: without it the class loaded in
  silence and died later, inside `\maketitle`, with `Undefined control sequence
  \local@doctype` pointing at a line of the class itself. It now stops with a
  message naming the five options.
- **The implementation section of `coppe.pdf` is navigable.** It was a single
  60-page subsection with seven subsubsections, five of them in the first ten
  pages; it is now eleven subsections and twenty-four subsubsections, grouped
  by subject.
- **The options section of `coppe.pdf` opens with a table of what is default,**
  and every entry states its own default. Three were wrong or missing:
  `resumosemreferencia` was described as on by default when it is the
  *reference* that is on and the option that is off, and `rascunhoficha` and
  the `morewrites` loading stated no default at all.
- **The files and developer sections of `coppe.pdf` describe the project as it
  is.** They still showed the logos loose in the root, knew nothing of
  `logos/`, `manuais/` or the language folders, told the reader not to copy
  `coppe.dtx` and `coppe.ins` (which the delivery now ships on purpose), spoke
  of twelve adversarial documents outside `tests/` (there are six, inside), and
  had never heard of `tests/regressivo/` or of the panel.
- **One-sided layout, 3 cm left margin** (2.3) — mirrored margins lost their
  normative basis when the 2026 edition dropped the verso margins.
- **Continuous pagination from the folha de rosto**; the Introduction is no
  longer folha 1 (2.7).
- **Folio in 10 pt** (2.2b) and positioned 2 cm from the top and right edges —
  measured on the rendered ink, not on font metrics.
- **Pre-textual lists out of the sumário** (3.1.2.1.6), which now opens at the
  first numbered section.
- **The sumário is the manual's, not `book`'s** (2.6 and 3.1.2.1.6). Every
  indicative starts at the left margin and every title in a single column,
  whose position is measured from the document's own widest indicative and
  carried through the `.aux` — literally "a margem do título do indicativo mais
  extenso". Dotted leaders on every level, uniform line spacing, and the
  per-level graphic treatment of the body reproduced: primary in bold caps,
  secondary in caps, tertiary bold, quaternary bold italic, quinary italic.
  Only the first two levels had been reproduced before.
- **Apêndice and Anexo headings centred** (2.6) — a letter is not a numeric
  indicative.
- **Latin Modern** instead of the bitmap fonts: the whole document was coming
  out in Type 3, which made PDF/A impossible.
- **Typography** — first-paragraph indent, `section` titles no longer bold,
  sumário typeset like the body, algorithm captions with an em dash, one
  caption alignment throughout, and the end of the example's 17 overfull
  boxes.
- **Approval-sheet spacing scales with the board**, from five members up to
  eight, so a large board still fits on one sheet.
- **Documentation** — every class option is now documented (half of them were
  not, `pdfa` and `assinaturas` included), and an error by a factor of four
  was removed: the long quotation is indented 4 cm *beyond* the margin, not
  set with a 4 cm margin.

### Fixed

- **Sixty lines of documentation were printed as verbatim code in
  `coppe.pdf`,** and had been for several versions. Two `macrocode` guards in
  the `.dtx` were written with three spaces instead of four, and `doc.sty` only
  closes a code block on a percent sign followed by **exactly** four spaces; a
  dead `\@wrlab` block commented out with four percent signs had the same
  effect for the opposite reason, because `doc.sty` ignores *every* percent
  sign in the documentation part, so that line opened a real code block.
  Neither broke the compilation, which is why neither was seen.
  `tools/conferir-manual.py` now checks every guard.
- **The `pdfa` option had never been compiled in a real document** and worked
  in none: it wrote the `.xmpdata` before `\title` and `\author` existed, it
  exhausted TeX's sixteen output streams in `example.tex`, a bad pass recorded
  a control-sequence name into the `.xmpdata` and left the file unusable until
  someone deleted it by hand, and every code listing died because `pdfx` puts
  `xcolor` in conversion mode and the `\textcolor` in `postbreak` failed on the
  first broken line.
- **`\pdfsuppressptexinfo` under LuaTeX** — the primitive does not exist
  there; `\pdfvariable suppressoptionalinfo` takes its place, with the bit
  value that keeps the trailer `/ID` that PDF/A requires.
- **Cover overflowing under `doublespacing`**, and the overflow sheets
  printing a folio in the pre-textual part, which 2.7 forbids. The cover and
  the folha de rosto are institutional templates and now compose in single
  spacing whatever the body uses.
- **`\thispagestyle` covering only one page** — when the approval sheet
  overflowed, the extra sheet inherited the current style and came out
  numbered.
- **The indicative printed over the title in the sumário.** `\@dottedtocline`
  gives each level a fixed-width box for the number; a thesis with ten chapters
  reaches indicatives such as `10.10.10.10`, which overflowed the box by up to
  4.6 mm and ran across the title — the opposite of 2.6's "separado por um
  espaço". The measured column removes the ceiling. Covered by the new
  `tests/test_sumario.tex`, which forces two-digit numbering at all five
  levels; no sample document had ever produced the shape.
- **Period in the Spanish sumário indicative** — with Spanish as the main
  language, babel redefines `\numberline` and the sumário read "2.1. SECCIÓN"
  while the heading read "2.1 SECCIÓN". `es-nosectiondot`, applied through the
  new `\coppe@babelextra@<lang>` hook, turns off that one adjustment.

### Bibliography styles checked against the manual's own examples

`tests/adversativa/referencias-manual.bib` carries one entry for **each of the 34
reference categories of section 4.2** of the manual, with the manual's own
example data, and the `%%` comment above each entry is the reference **as the
manual prints it**. `tools/conferir-referencias.py` compares the two. The first
measurement found **31 divergences in 34 categories**; the styles had never
been checked against anything but their author's memory. The run of record now
reads **0 divergences, 3 accepted** — each accepted one marked `%%!` in the
`.bib` with its reason.

What that took:

- `Disponível em: <url>. Acesso em: <data>.` — biblatex parenthesises the
  access date and drops the colon; the manual does neither. Physical
  description ("1 carta") moved ahead of the electronic block.
- A final period on `standard`, `music`, `audio`, `video`, `software`, `image`,
  `artwork`, `performance` and `dataset`: all nine are `\usedriver` aliases,
  and `\usedriver` disables the called driver's `\finentry` expecting the
  caller to close the entry — nobody did.
- "maio" is not abbreviated (4.3), and a month range takes a slash.
- The period after "Anais [...]" and the comma after an abbreviated journal
  title: biblatex's punctuation tracker swallowed both.
- **New drivers**: `periodical` (whose title printed as *nothing*, because the
  `title` bibmacro goes through the `titlecase` format and an author-less
  periodical produced no output), `proceedings` and `inproceedings` (with
  `eventtitle`/`venue`/`eventdate` so the event name is set in capitals ahead
  of the proceedings title), and `online` (which never printed the location).
- **Corporate authors** now follow 4.3.2.13: a name containing a period or a
  parenthesis prints as the author typed it, everything else goes to capitals.
  The style cannot know whether "Associação Brasileira de Normas Técnicas" is
  one entity or "Brasil. Supremo Tribunal Federal" has a subordinate organ —
  the author can.
- Theses in the shape of 4.2.1.1, patents with filing and grant dates,
  legislation with the volume, number and pages of its vehicle, maps without
  the stray colon when there is no publisher.

### Fixed (found while writing the regression suite)

- **The third abstract came out with no title.** On the way out,
  `foreignabstract` cleared `\local@title`, `\foreign@title`, `\@author` and
  `\@date` with `\global\let ... \relax` — housekeeping from when it was the
  last pre-textual sheet. Since v4.0 it is not: `brazilianabstract`, the third
  abstract of a Spanish-written work, comes after it and sets its title from
  the macro that had just been erased. A sheet of the deposit was going out
  titleless, and only in Spanish theses, which are few and had never been read
  sheet by sheet. Guarded by `tests/regressivo/r23`.

### Fixed (found by the extended adversarial document)

- **`\glossaryname` leaked out of `\printlosymbols`.** The `\renewcommand`
  sat outside the `\begingroup`, so after the list of symbols every later use
  of `\glossaryname` — the post-textual Glossário of 3.1.4.2 and its sumário
  entry — came out titled "Lista de Símbolos". Only a document carrying both
  the pre-textual lists and the glossary can show it, and none did until one
  was built for it.

### Verification

Everything above is proved by one command — `coppetex.bat`, the developer
panel, or `tools/prova.ps1` under it — which regenerates the distribution from
the `.dtx`, checks by git that no derived file diverged, compiles the whole
distribution and the test documents under **both engines**, and runs veraPDF
over every PDF/A. `tools/conferir-norma.py` then measures the finished PDFs
against the Manual. See the release notes in the pull request for the run of
record.

Testing is now **three layers**, each asking a different question:

- `tests/*.tex` — *does the class compile?* The verdict is pdflatex's exit
  code. Runs in every build.
- `tests/adversativa/` — *does it survive everything at once?* Cut from twelve
  documents to **six**, because a proof that takes too long is a proof that
  stops being run. The cut was not uniform: Portuguese keeps four, one per work
  type, and English and Spanish keep one each, of *different* types, so the
  sample crosses language with type instead of repeating the same pair. The
  option matrix became explicit in `tools/mk-adversativa.py` so that one can
  check by eye that no option lost its proof and that all three spacing steps
  of the approval sheet — five names, six, seven or more — are still there,
  the ceiling of eight included.
- `tests/regressivo/` — *did an old defect come back?* **New.** One minimal
  test per defect already fixed, 36 of them, each declaring in its own header
  what must and must not appear in the PDF, in the log, in an auxiliary file or
  in the raw bytes. It is opt-in: it answers a different question and does not
  belong in every build. It exists because nearly every bug this class ever had
  **compiled with exit code zero** and came out wrong — the first layer could
  never have caught them.

**No PDF under `tests/` is versioned any more.** The versioned PDFs are the
ones in `src/` and `dist/`, which are the deliverable and let anyone read the
manual on GitHub without installing TeX. The test PDFs are proof of work: they
change on every compile, and versioning them filled the history with binary
nobody reads.

### Fixed in the harness itself

Defects in the tools that check the class are worth the same attention, because
a checker that approves everything is worse than no checker: it looks as though
someone checked.

- **The checkers were reading ten lines of each log.** Both
  `tools/conferir-referencias-cruzadas.py` and the reference verdict in
  `tools/build-check.ps1` cut the `.log` at the **last** `LaTeX2e <`, believing
  the file held several passes and that the last banner marked the last one. It
  does not: pdflatex rewrites the log on every pass, and what appears twice is
  the banner, which LaTeX repeats at the end of the log just before the warning
  summary. The cut threw away the body of the pass — which is exactly where the
  named warnings are — and the reference verdict had stopped finding anything
  at all. Guarded by `tests/regressivo/r90`.
- **A locked PDF failed the whole run.** "I can't write on file X.pdf" is not a
  defect of the document: it is someone holding the file, usually a PDF reader
  on the desk, or veraPDF itself, which validates a PDF and has not let go of it
  when the next step tries to rewrite it. The step now retries up to three
  times and says how many attempts it took; if the file is still locked, it
  still fails.
- **The test suite died mid-run over a banner.** `makeindex` writes its own
  banner to stderr and exits zero; under `$ErrorActionPreference = "Stop"` that
  banner became a terminating error in PowerShell 5.1 and aborted the suite as
  if a test had failed.
- **`tools/conferir-norma.py` blamed the document for a missing tool.** There
  are two programs called `pdftotext`; only poppler's has `-bbox`, which is how
  the script measures position on the finished PDF. With Xpdf's first on the
  PATH the check ran with zero words and accused the document of having no
  numbered folio and no sumário. It now picks a `pdftotext` that has `-bbox`,
  whatever the PATH order.

### Developer panel

`coppetex.bat`, at the root, is the single entry point: with no argument it
opens a window and asks what to do; with arguments it does exactly that and asks
nothing. Every action exists both ways — the window has no path of its own, so
the two cannot drift apart. It can regenerate `src/` from the `.dtx`, compile
the deliverable PDFs, run each of the three test layers, validate PDF/A, run the
checkers, copy to `dist/` and raise the version. Manual in
[`PAINEL.md`](./PAINEL.md).

`tools/versao.py` checks that the version is in step across 28 generated files
and 6 places in prose, and compares `dist/` with `src/` byte for byte — the
version number is the same in both even when the copy fell behind, which is
precisely the case nobody notices. It raises the second or the third level;
**the first is deliberately not offered**, because changing major on this class
has always meant changing the model, and that is a decision of the project and
of the CPGP, not of a script.

`src/doall.bat` became a shortcut for `coppetex.bat --regerar --docs --dist`.
It had a copy list of its own, and that list had already drifted from the
`Makefile`'s: one of the two overwrote `dist/README.md` — the installation
guide — with the root README on every run.

### Backward compatibility

- The user-facing API of v4.0 is unchanged; every new element is a new command
  or an option that is off by default.
- Documents written for v3.x/v4.0 keep compiling. What changes is the
  *rendering* of the pre-textual pages, which is the point of the release: the
  pagination now starts at the folha de rosto, the sumário no longer lists the
  pre-textual lists, and the approval sheet carries the fields 3.1.2.1.3
  requires. Authors who need the previous sumário can pass `listasnosumario`.

---

## [4.0] — 2026-05-28 — Multilingual release (CPGP proposal)

Introduced on the `nlinguas` branch and submitted for evaluation by the
Comissão de Programas de Pós-Graduação (CPGP) of COPPE/UFRJ. Pending
approval; meant to become the next official release.

### Added

- **Three fixed language slots** — *main*, *foreign*, optional *third*.
- **Five built-in main-language class options**:
  - `brazilian` (default)
  - `english`
  - `spanish` *(NEW)*
  - `french` *(NEW)*
  - `italian` *(NEW)*
- **Plug-in mechanism** for any other Babel language via two files
  installed alongside `coppe.cls`:
  - `coppe-lang-<lang>.def` — class-level string table
  - `<lang>-coppe.lbx` — biblatex localization
- **`\titlein{<lang>}{<text>}`** — register the main title for any
  language. `\title` / `\foreigntitle` keep their pt / en meaning.
- **`brazilianabstract` environment** — optional third abstract, used
  when the main language is neither `brazilian` nor `english` and a
  Portuguese resumo is needed for the banca.
- **`\usecoppelanguage{<lang>}`** — load a language pack at preamble
  time without making it main or foreign (third-slot use).
- **Manual** (`coppe.pdf`): new subsection 5.2 "Multilingual support"
  describing the architecture, the user-facing API, and how to author a
  new language pack.
- **Demo set** in `dist/`: `example_pt.pdf`, `example_en.pdf`,
  `example_es.pdf`, `example_fr.pdf`, `example_it.pdf` (cover + folha
  de rosto + abstracts + one chapter, ~13–15 pages each) and
  `covers_5languages.pdf` (one-page side-by-side montage).
- **Documentation in repository root**:
  `NORMA_COPPE_2026.md` (new draft CPGP norm),
  `MIGRATION_v3_to_v4.md` (existing thesis authors),
  `CONTRIBUTING.md` (guide for new language packs),
  `CARTA_CPGP.md` (cover letter for CPGP submission),
  `TODO.md` (open items toward final release).

### Changed

- **Class-wide string dispatcher** — `\copperdefstring`, `\coppestring`,
  `\coppemainstring`, `\coppeforeignstring` replace the scattered
  `\iflanguage{brazilian}{x}{y}` and `\if@english x \else y \fi`
  switches in `coppe.cls`, `coppe.bbx` and the bibliography drivers.
  Every previously inlined pt/en literal moved into a per-language
  table.
- **Babel load** rewritten to use the new `\coppe@mainlang` and
  `\coppe@foreignlang` registers (`[<foreign>,<main>]{babel}`).
- **`algorithm2e` language option** now read from the dispatcher
  (`algorithm2eopt` key per language).
- **`foreignabstract`** now uses `\begin{otherlanguage}{\coppe@foreignlang}`
  instead of hard-coding `english`.

### Fixed

- **Catalog-label writers crashed every Spanish-main document** with
  `! Emergency stop. <inserted text> }\endwrite` at `\mainmatter`.
  `\coppe@mainBegin` / `\coppe@bibBegin` / `\coppe@bibEnd` / `\coppe@hasLof`
  used `\roman{page}` inside `\immediate\write\@auxout{...}`, which
  Spanish babel redefines (via `\@roman` → `\es@scroman` →
  `\es@xlsc\uppercase\@firstofone`) to produce small-caps roman; that
  expansion contains an `\uppercase` group that is unbalanced inside
  `\write` and aborts pdfTeX. Fixed by switching the four writers to
  the raw e-TeX primitives `\romannumeral` and `\number` operating on
  `\c@page` (language-agnostic) and by wrapping the label names
  themselves in `\detokenize{...}` so the `:` and `.` they contain
  survive any future babel that activates them. `example_es.pdf` and
  the historical pt-main `example.pdf` now build cleanly again.

### Backward compatibility

- `\documentclass[english]{coppe}` and every pre-existing user API
  (`\title`, `\foreigntitle`, `\local@*`, `\foreign@*`, `\if@english`,
  `\iflanguage{brazilian}{...}{...}`, `\selectlanguage`, `\begin{
  foreignabstract}`, `\annex`, …) keeps the same behavior as in v3.x.
- pt-main `example.pdf` rebuild is **byte-identical** to a v3.8 build
  (page-by-page md5 diff is empty across all 75 rendered pages).
- en-main smoke document is byte-identical to the v3.8 rendering.
- The historical `\if@english` boolean is kept declared and mirrors
  "is main = english?" — user code that tested it still works.

### Implementation history on the branch

| Commit  | Subject                                                                  |
| ------- | ------------------------------------------------------------------------ |
| `775db80` | step 1 — multilingual scaffolding (no behavior change)                 |
| `a363bc6` | step 2 — migrate every iflanguage/ifenglish site to the dispatcher     |
| `466302a` | step 3 — Spanish/French/Italian language packs                         |
| `bfd0b5d` | docs — multilingual support section in coppe.pdf                        |
| `ac33c92` | repo hygiene — untrack InstrucoesClaude/ and specs/                    |
| `f6508ff` | README — register the nlinguas multilingual proposal for CPGP          |
| `426e8e7` | norm — NORMA_COPPE_2026.md (minimal new CPGP norm)                     |
| `a01eb63` | version — bump to v4.0 (2026/05/28), changelog entries in the .dtx     |

---

## [3.8] — 2026-05-25

Final v3.x snapshot from the `coppetec-4.0` queue (the "CoppeTeX 4.0
queue" naming preceded the actual v4.0 multilingual release on
`nlinguas`). All ABNT post-2020 review items closed; bibliography
engine fully on biblatex/biber; `coppe.pdf` manual brought to current
state.

For the cumulative pre-4.0 history see the `\changes` entries embedded
in `coppe.dtx` and the git log on the `coppetec-4.0` branch.

---

## [3.x] — 2020 – 2026

Successive ABNT-conformance fixes, the biblatex/biber migration, the
new caption-on-top floats (Quadro / Programa / Algoritmo), the post-
2020 NBR 6023 / NBR 10520 updates, addition of the `english` option,
and minor v3.0–v3.7 maintenance releases. See `coppe.dtx` `\changes`
for entries.

---

## [Pre-3.0] — 2008 – 2019

Original CoppeTeX by Vicente Helano and George Ainsworth Jr., maintained
on the bibtex-based v1.x and v2.x lines. Pre-3.0 history is preserved in
the `coppetex-1.0`, `coppetex-2.0`, `coppetex-2.1` and `coppetex-2.2`
git branches.
