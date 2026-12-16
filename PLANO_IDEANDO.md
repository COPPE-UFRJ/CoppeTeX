# Plano de trabalho do branch `ideando`

Branch criado a partir do `master` em 2026-12-09, sobre a CoppeTeX 5.0.2. Este
arquivo é o roteiro de quem for programar (eu, numa sessão futura): diz **o que**
fazer, **onde** no código atual, **como** as macros novas funcionam por dentro e
**quais testes** provam que nada do que funciona hoje quebrou.

A origem é o documento *CoppeTeX: novos recursos a partir do abnTeX2 e das normas
ABNT recentes* (09/12/2026). Entram os grupos **E, A, C, D, B, E (resto) e F**, nesta
ordem. **G** (compatibilidade com o abnTeX2) e **H** (pandoc) **não entram**.

---

## 0. Regras que valem para todas as fases

1. **Tudo no `.dtx`.** Código, documentação, exemplos e quickrefs saem de
   `src/ufrj.dtx`, `src/ufrj-coppe.dtx` e `src/ufrj-poli.dtx` (e dos `.ins`). Nada
   de editar arquivo gerado. Só ficam fora do `.dtx` os testes (`tests/`), as
   ferramentas (`tools/`), os READMEs, o FAQ do site e este plano.
2. **O padrão de hoje é o padrão de amanhã.** Todo comando e toda chave novos têm
   como valor padrão **exatamente** o comportamento da 5.0.2. Um documento que não
   usa nada novo tem de sair **idêntico** — conferido pelo teste "nada muda" da
   Fase 0, palavra por palavra e posição por posição.
3. **Aparência, nunca norma.** As chaves só mudam o que o Manual da UFRJ deixa
   livre. O que ele fixa — corpo 12, preto, margens 3/3/2/2, espaçamento 1,5, ordem
   das folhas (3.1.2), caixa-alta da seção primária, numeração, sumário grafado
   como o corpo (2.6, NBR 6027) — continua com a classe. Valor fora da norma:
   `\ClassWarning` e o valor é **ignorado** (fica o padrão).
4. **Atenção ao `\source`.** Já existem `\source`, `\fonte` (sinônimos, criados só
   se ainda indefinidos, `ufrj.dtx` ~9180) e `\cpsource`/`\cpfonte` (a
   implementação, ~4688). **Nada novo redefine `\source`.** Os atalhos do grupo D
   chamam `\cpsource` por dentro, e seus nomes seguem o mesmo padrão
   `\@ifundefined{...}{\let...}{}` para não brigar com outro pacote.
5. **Um commit por arquivo editado**, no branch `ideando` (preferência do Jerry). O
   push é dele. Nada vai para o `master` sem ele pedir.
6. **Português primeiro, inglês como sinônimo** (como `folhaadicional`/`capesform`).
7. **Versão.** O branch não muda a versão. Ao fundir, sobe para **5.1.0** com
   `tools/versao.py --subir 2`.
8. **Cada fase termina verde:** `.\tools\prova.ps1` (196 passos), a suíte
   regressiva inteira pelo PowerShell, `tools/conferir-manual.py` (todo comando e
   opção documentados; tabela "onde ver" atualizada por
   `tools/atualizar-onde-ver.py`) e o teste "nada muda".

### Onde estão as coisas hoje (`src/ufrj.dtx`, linhas da 5.0.2)

| Assunto | Onde | Observação |
|---|---|---|
| Opções de classe (`\DeclareOption`) | ~5250–5420 | `\ProcessOptions` segue a ordem de **declaração**; use flags + decisão depois (como em `folhaadicional`). |
| Tipos de trabalho (`msc`, `dsc`, `grad`, exames) | ~5160–5250 | Cada um define `\ufrj@doctypekey`, `\ufrj@degkey`, `\local@doctype` etc. |
| Títulos (`\titleformat`) | ~4318–4485 | Capítulo `[hang]` negrito caixa-alta; apêndice/anexo `[block]` centrado via `\ufrj@appendixheadings`; sem número centrado; seção caixa-alta normal; subseção negrito; subsubseção negrito-itálico; `\paragraph` itálico. |
| `\@chapter` (entradas do sumário) | ~4405–4440 | Escreve `\numberline` e os prefixos de APÊNDICE/ANEXO. |
| Sumário (`\l@chapter`…`\l@paragraph`) | ~4564–4600 | `\ufrj@tocline{nível}{fonte}{texto}{página}`; destaque **fixo** em cada `\l@...`. |
| Legenda (`caption`) | ~4605 | `font=footnotesize, labelsep=emdash, raggedright`. |
| `\cpsource`, `\illustrationwidth` | ~4670–4700 | Fonte em `\footnotesize\singlespacing`, na largura da ilustração. |
| Citação longa | ~8560 | Ambiente `longquote[idioma]`, comprimento **público** `\recuolongquote` = 4 cm. |
| Ordem pré-textual | ~6720–6830 | `\ufrj@ordem{posto}{nome}{comando}`; postos 1 (rosto), 3 (aprovação)…13 (sumário). **Posto 2 = errata, livre.** |
| Família de letra | ~4160 (`lmodern`), ~5403/5478 (`semserifa`/`comserifa`) | Colofão lê `\familydefault` sozinho (~6989). |
| biblatex | ~9317 (`maxbibnames=99`…) | `maxcitenames` no padrão do biblatex (3): até 3 autores, todos; 4 ou mais, *et al.* |
| `\citetapud`/`\citepapud` | cbx ~122 | Citação de citação. |
| Sinônimos em português | ~9175–9185 e tabela ~1614 | `\let\largurailustracao\illustrationwidth` etc. |

---

## Fase 0 — Rede de segurança: o teste "nada muda"

**Por quê.** Todas as fases mexem em código que hoje funciona (títulos, sumário,
legendas, citações). O jeito de garantir a regra 2 é fotografar a saída atual e
comparar depois de cada mudança.

**O que fazer.**

1. `tools/gerar-referencia.py` (não distribuído): compila, **no `master` da 5.0.2**,
   um conjunto fixo de documentos e grava, para cada página, a lista de palavras
   com caixa (`pdftotext -bbox`, já usado por `medidas.py`), a fonte e o corpo de
   cada fragmento (`Documento.fragmentos`) e o número de páginas. Saída em
   `tests/regressivo/referencia/<doc>.json`.
   Documentos: `coppe-max-exemplo`, `coppe-min-exemplo`, `poli-max-exemplo`,
   `poli-min-exemplo`, `example_en`, `example_es`, `iniciomsc`, `iniciottc`, e os
   seis da `tests/adversativa/`.
2. `tests/regressivo/rtu22-nada-muda.py`: compila os mesmos documentos com a classe
   do branch e compara com o JSON: mesmo número de páginas; em cada página, mesma
   sequência de palavras; posição de cada palavra com tolerância de 0,02 cm; mesmo
   nome de fonte e corpo. A falha lista as dez primeiras diferenças, com página e
   palavra.
3. Regra: o JSON **só** é regerado se uma diferença for **intencional** e explicada
   no commit (não deveria acontecer neste branch, porque todos os padrões ficam).

> **Como ficou (16/12/2026).** Não há JSON nem cópia congelada: o `rtu22` tira a
> referência do git, o último commit do `master` que o branch contém
> (`git merge-base`), gera dela a classe e os documentos e compara. Fundir o
> `master` no branch atualiza a referência. `COPPETEX_REFERENCIA=<commit ou tag>`
> escolhe outra. Onde este plano diz "regerar a referência", não há mais o que
> regerar.

**Pronto quando:** `rtu22` passa no próprio `master` (prova que o teste é estável)
e no `ideando` recém-criado.

---

## Fase 1 (E, parte 1) — Errata

**Para que serve.** A errata é elemento pré-textual opcional da 3.1.2, entre a
folha adicional e a folha de aprovação. Hoje o aluno escreve um `\chapter*` à mão,
fora da conferência de ordem (comentário em ~6733: "Errata e agradecimentos nao tem
comando").

**Antes de programar:** ler no Manual (`specs/Manual … 2024.pdf`) a seção da errata
(forma, se leva a referência do trabalho no alto, se é tabela) e seguir o modelo
dele. A NBR 14724 manda a errata depois da folha de rosto, com a referência do
trabalho e o texto em quatro colunas (folha, linha, onde se lê, leia-se).

**Interface.**

```latex
\begin{errata}            % sinônimo: erratum
  \erro{12}{5}{auto-regulação}{autorregulação}
  \erro{30}{14}{1998}{1989}
\end{errata}
```

**Como funciona por dentro.**

- `\newenvironment{errata}`: chama `\ufrj@ordem{2}{errata}{\string\begin{errata}}`,
  depois `\chapter*{\ufrjstring{errata}}` (título sem número, centrado, já pelo
  `\titleformat` numberless), **sem** entrada no sumário (como as listas, salvo
  `listasnosumario`: conferir na 3.1.2.1.6 se a errata entra; a NBR 6027 diz que
  pré-textuais não entram).
- Se o Manual pedir, compõe a **referência do trabalho** no alto, reutilizando a
  macro que já monta a referência no alto do resumo (procurar `resumosemreferencia`
  e a macro que ela desliga).
- O corpo abre um `longtable` (pacote já carregado? conferir; senão `tabularx`) com
  quatro colunas e cabeçalho Folha | Linha | Onde se lê | Leia-se; `\erro{}{}{}{}`
  é uma linha `#1 & #2 & #3 & #4 \\`.
- Folha **contada** e sem fólio (pré-textual, 2.7) — o `\chapter*` dentro do
  `\frontmatter` já faz isso; conferir.
- Strings novas em `\ufrjstring`: `errata` (Errata / Errata / Fe de erratas /
  Errata / Errata) e as quatro colunas, nos cinco idiomas (`ufrj-lang-*.def` e o
  bloco do português/inglês).

**Testes novos.**

- `rtu23-errata.py`: (a) a errata sai na folha logo depois da folha adicional e
  antes da de aprovação; (b) título "ERRATA" centrado; (c) quatro colunas na ordem;
  (d) `\begin{errata}` depois do `\frontmatter` é **erro** de ordem com a mensagem
  certa; (e) não entra no sumário; (f) com `folhaadicionalnofim`, a errata vem
  logo depois da folha de rosto.
- `rtu22` continua verde (ninguém usa errata nos documentos de referência).

**Documentação.** `ufrj.dtx`: `\DescribeEnv{errata}` e `\DescribeMacro{\erro}` na
seção das folhas; acrescentar "errata" no comentário da ordem (~6733) e na
mensagem de erro (já cita). Quickref: duas linhas. Guias COPPE e Poli: um
parágrafo. Exemplo máximo da COPPE e da Poli: uma errata de duas linhas
**comentada**, para não mudar a referência do `rtu22` (ou: ligar e regerar a
referência dos exemplos máximos — decidir; prefiro comentada). FAQ: "Como faço a
errata?".

---

## Fase 2 (A) — Aparência dos títulos, com o sumário intocado

**Para que serve.** Mudar a forma do título do capítulo e o destaque de cada nível
sem reescrever `\titleformat`, sem quebrar a caixa-alta do sumário nem a gradação.

### 2.1 A porta de entrada: `\ufrjsetup`

- Implementar com **l3keys** (`\keys_define:nn {ufrj}`, kernel ≥ 2020), dentro de
  `\ExplSyntaxOn … \ExplSyntaxOff` no `.dtx`. É a mesma porta para os grupos A, B,
  C, D e E.
- `\ufrjsetup{<chave>=<valor>, ...}`: só no preâmbulo (`\@onlypreamble`); fora dele,
  erro claro. Sinônimo: `\ufrjconfig`.
- Chave desconhecida: erro com a lista das chaves do grupo. Valor fora da lista:
  `\ClassWarning`, mantém o padrão.
- Cada chave grava numa macro `\ufrj@<grupo>@<chave>` cujo **valor inicial é o de
  hoje**; o efeito é aplicado em `\AtBeginDocument` (ou na hora, quando for seguro),
  por uma macro `\ufrj@aplica<grupo>`.

### 2.2 Chaves dos títulos

```latex
\ufrjsetup{
  capitulo/forma    = linha,     % linha | numeroacima | filete | numerofilete
  capitulo/destaque = negrito,   % negrito | versalete
  capitulo/antes    = 10pt,      % espaço antes do título: 0pt a 2cm
  secao/destaque    = normal,    % normal | negrito | italico | negritoitalico | versalete
  subsecao/destaque = negrito,
  subsubsecao/destaque = negritoitalico,
  quinaria/destaque = italico,
  remissao          = capitulo,  % capitulo | secao: nome que \autoref usa
}
\estilodocapitulo{numerofilete}  % atalho = \ufrjsetup{capitulo/forma=...}
```

Os valores **padrão** acima são exatamente os de hoje (conferir `capitulo/antes`:
hoje `\titlespacing*{\chapter}{0pt}{10pt}{1.5\baselineskip}`).

### 2.3 Como funciona por dentro

- Trocar os `\titleformat` fixos de ~4332–4480 por **uma** macro
  `\ufrj@aplicatitulos` que os emite a partir das macros de estado:
  - `\ufrj@cap@forma` → forma do `titlesec`: `linha` = `[hang]` (hoje);
    `numeroacima` = `[display]` com o número numa linha e o título na seguinte;
    `filete` = `[hang]` + `\titlerule` depois; `numerofilete` = `[display]` +
    `\titlerule`. **Tudo em `\normalsize`.**
  - `\ufrj@cap@destaque` → `\bfseries` (hoje) ou `\scshape`; **a caixa-alta
    (`\MakeUppercase`) fica sempre** na primária.
  - `\ufrj@cap@antes` → primeiro comprimento do `\titlespacing*`.
- A variante de **apêndice/anexo** (`\ufrj@appendixheadings`, `[block]` centrado)
  e a de **sem número** (`numberless`, centrado) **não** recebem a forma (a 2.6 manda
  centrar o que não tem indicativo numérico); recebem só o destaque.
- O `\appendix`/`\annex` reemitem pela mesma macro, com a flag de apêndice.
- **Sumário.** Cada `\l@<nível>` passa a ler a **fonte** de uma macro
  `\ufrj@toc@<nível>` derivada do destaque do nível (`negrito`→`\bfseries` etc.),
  em vez do `\bfseries` fixo. É o que a 2.6/NBR 6027 manda: grafar no sumário como
  no corpo. A **forma** (número acima, filete, espaço) **não** vai para o sumário.
  Valores iniciais iguais aos de hoje → sumário idêntico.
- **Gradação (2.6).** Em `\AtBeginDocument`, comparar o par (caixa, destaque) dos
  cinco níveis; se dois níveis vizinhos ficarem iguais, `\ClassWarning` ("a 2.6 pede
  destaque gradativo"). Não bloqueia.
- **Remissão.** `remissao=secao` faz `\chapterautorefname` = `\ufrjstring{section}`
  ("Seção"), e a seção vira "Subseção"? — **conferir** na NBR 6024 os nomes
  (primária, secundária…) antes de decidir; o mínimo é o capítulo virar "Seção".
  Padrão: o de hoje (o do babel, "Capítulo").

### 2.4 Testes

- `rtu22` (nada muda) verde com os padrões.
- `rtu24-forma-do-capitulo.py`: para cada forma, (a) o número e o título estão
  onde devem (mesma linha; número na linha de cima; filete = há uma linha
  desenhada — medir com `pdftotext -bbox` a posição do título relativa ao número e,
  para o filete, procurar o retângulo no conteúdo da página com `pikepdf` ou pela
  distância entre título e primeira linha de texto); (b) corpo 12 em todos;
  (c) **o sumário é idêntico** entre as quatro formas (texto e fontes da folha do
  sumário iguais).
- `rtu25-destaque-dos-niveis.py`: muda o destaque de seção para `negrito` e confere,
  pelos fragmentos (`Fragmento.negrito`), que (a) o título no corpo saiu em negrito e
  (b) a entrada da seção **no sumário** também; e que o aviso de gradação aparece
  quando seção e subseção ficam iguais.
- `rtu26-remissao.py`: `\autoref` a um capítulo diz "Seção 2" com
  `remissao=secao` e "Capítulo 2" sem.
- `rtu27-ufrjsetup.py`: chave errada → erro com a lista; valor fora da lista →
  aviso e padrão; `\ufrjsetup` depois de `\begin{document}` → erro.
- Os testes atuais de título (`r..`/`rt42-espaco-depois-do-titulo`,
  `rt35-sumario-pos-textuais-na-coluna`, os de apêndice/anexo) continuam verdes.

### 2.5 Documentação e exemplos

`ufrj.dtx`: seção nova "Personalizar a aparência (sem sair da norma)", com
`\ufrjsetup` e a tabela de chaves (o que cada uma faz, valores, padrão, o que a
classe garante). Quickref `ufrj`: bloco "APPEARANCE". Guias: um parágrafo com
`\estilodocapitulo`. **Exemplo máximo da COPPE:** um bloco de `\ufrjsetup`
**comentado** no preâmbulo, com todas as chaves e seus padrões, e um comentário
"descomente para ver"; Poli idem. FAQ: a resposta de "Eu posso mudar o estilo do
texto?" passa a mostrar `\ufrjsetup`.

---

## Fase 3 (C) — Citações conforme a NBR 10520:2023

### 3.1 Ambiente `citacao`

- `\newenvironment{citacao}[1][default]` = `longquote` (~8560), mesmo argumento
  opcional de idioma. **`longquote` continua** (sinônimo).
- Chave `citacao/recuo` (padrão `4cm`, o de hoje e o do Manual 2.2b): faz
  `\setlength\recuolongquote{...}`. Aceita de `1cm` a `4cm`; fora disso, aviso e
  fica 4 cm. A NBR 10520:2023 tornou o recuo de 4 cm opcional; o Manual o
  **recomenda** — a documentação diz isso.

### 3.2 Expressões da citação

Macros de **texto** (para usar dentro do pós-nota da citação) localizadas por
`\ufrjstring`:

```latex
\cite[p.~5, \grifonosso]{x}        % (Silva, 2020, p. 5, grifo nosso)
\cite[p.~5, \grifodoautor]{x}      % grifo do autor
\cite[p.~5, \traducaonossa]{x}     % tradução nossa  (hoje o aluno digita)
\supressao                         % [...]
\interpolacao{texto}               % [texto]
```

Em inglês: *emphasis added*, *author's emphasis*, *our translation* — **conferir**
na seção do Manual sobre citação em língua estrangeira; se o Manual mandar sempre
em português, as strings não variam com o idioma.

### 3.3 *et al.*

- Chave `citacao/etal` (padrão `4`: *et al.* a partir de 4 autores — é o que o
  biblatex faz hoje com `maxcitenames=3`). Valores: `2`, `3`, `4`, …, `nunca`.
  Implementação: `\ExecuteBibliographyOptions{maxcitenames=<n-1>, mincitenames=1}`
  em `\AtBeginDocument`? **Não**: o biblatex só aceita essas opções no preâmbulo,
  antes do `\begin{document}`; aplicar dentro do próprio `\ufrjsetup`, que só
  existe no preâmbulo. `nunca` → `maxcitenames=99`.
- **Não** muda a lista de referências (`maxbibnames=99`, 4.3.1.3).

### 3.4 Notas de referência com Idem, Ibidem, op. cit.

- **Antes de programar:** ler no Manual a seção de notas de referência (há texto
  sobre "a nota que se refere a uma fonte citada anteriormente"). Hoje a classe
  **não tem** o sistema de citação em nota de rodapé.
- Interface: `\citenota[pós]{chave}` (sinônimo `\footcite` do biblatex, se não
  conflitar) e a chave `notas/repeticao = nao | sim` (padrão `nao` = hoje).
- Com `sim`: usar os rastreadores do biblatex (`ibidtracker=constrict`,
  `idemtracker=constrict`, `opcittracker=context`, `loccittracker=context`) e
  `\DeclareCiteCommand` próprio no `.cbx` que escreve *Idem*, *Ibidem*, *op. cit.*,
  *loc. cit.*, *passim* em itálico, conforme o Manual. A primeira citação de uma
  obra em nota é a referência completa (formato da 6023), as seguintes, abreviadas.
- É o item mais caro da fase; se o Manual não pedir, fica para depois (marcar no
  TODO), sem bloquear o resto do branch.

### 3.5 Testes

- `rtu28-ambiente-citacao.py`: `citacao` e `longquote` dão a mesma saída; recuo de
  4 cm (medido); com `citacao/recuo=2cm`, 2 cm; `5cm` → aviso e 4 cm; idioma muda
  a hifenização (conferir pelo `\languagename` no log, como já fazem testes de
  idioma).
- `rtu29-expressoes.py`: o texto de cada macro no PDF, em português e em inglês.
- `rtu30-etal.py`: com 4 autores, padrão → "Silva et al." (como hoje); `etal=nunca`
  → os quatro; `etal=3` → *et al.* já com 3; a lista de referências igual nos três.
- `rtu31-notas.py` (só se 3.4 for feita): sequência de três notas à mesma obra →
  completa, *Ibidem*, *Ibidem*; outra obra no meio → *op. cit.*
- Testes atuais de citação (`rt39`, `rt56`, `rt62`, `rt64`,
  `conferir-referencias.py`) verdes.

### 3.6 Documentação e exemplos

`ufrj.dtx`: subseção nova na parte de citações (ao lado de "Página citada, tradução
nossa, e apud", ~2837); quickref; guias (um parágrafo e o ambiente `citacao`);
**exemplo máximo**: a citação longa passa a usar `citacao` (o ambiente `longquote`
some do exemplo, mas a saída é idêntica — `rtu22` prova); um exemplo de
`\grifonosso` e um de `\supressao` **acrescentados** numa seção nova do exemplo (ver
"Exemplos", adiante). Exemplos em cinco idiomas: trocar `longquote` por `citacao`
onde houver. FAQ: "Como marco grifo nosso / tradução nossa?".

---

## Fase 4 (D) — Ilustrações: fonte, nota e alinhamento

### 4.1 Atalhos de fonte (sobre `\cpsource`, sem tocar no `\source`)

```latex
\fonteautor                   % Fonte: Elaboração própria.
\fonteadaptada{silva2020}     % Fonte: Adaptada de Silva (2020).
\fonteadaptada[p.~12]{silva2020}
```

- `\newcommand\cpfonteautor{\cpsource{\ufrj@ilustr@autor}}` e
  `\@ifundefined{fonteautor}{\let\fonteautor\cpfonteautor}{}` — mesmo padrão do
  `\source` (~9180). Sinônimo inglês: `\sourceauthor`.
- Texto padrão: **"Elaboração própria."** — a forma da NBR 14724:2024 que não
  precisa concordar com figura/tabela/quadro. Chave `ilustracoes/fonteautor`
  aceita qualquer texto (ex.: `Elaborada pelo autor.`). **Conferir** o texto do
  Manual (~linha 629 do texto extraído: "elaborada pelo próprio autor" ou
  "elaboração própria").
- `\fonteadaptada[pós]{chave}` → `\cpsource{\ufrjstring{adaptedfrom} \textcite[pós]{chave}.}`.
  O `\textcite` dentro do `\cpsource` funciona desde a 5.0.1 (a correção do
  `\ufrj@ilwidth`); o teste cobre.

### 4.2 Nota da ilustração

- `\cpnota{texto}` e `\@ifundefined{nota}{\let\nota\cpnota}{}`: "Nota: texto.",
  depois da fonte, no **mesmo** estilo do `\cpsource` (corpo menor, espaço simples,
  largura da ilustração quando há `\illustrationwidth`). Fatorar o corpo do
  `\cpsource` numa macro interna `\ufrj@linhailustracao{rótulo}{texto}` usada pelas
  duas — o `\cpsource` passa a chamá-la **sem mudar a saída** (`rtu22`).
- Conferir na 2.10 do Manual a ordem fonte → nota e o rótulo ("Nota:").

### 4.3 Alinhamento único

- Chave `ilustracoes/alinhamento = livre | centro | esquerda` (padrão `livre` = hoje:
  cada `figure` faz o que o autor escreveu).
- `centro`/`esquerda`: `\AtBeginEnvironment{figure}{\ufrj@ilalign}` (e `table`,
  `quadro`, os `\newufrjfloat`, `algorithm`?) com `\centering` ou `\raggedright`. O
  autor que escrever `\centering` dentro não muda nada com `centro`; com
  `esquerda`, o `\centering` do autor ganharia — documentar ("tire os `\centering`")
  e, no `\AtEndDocument`, nada a medir (não dá para saber o alinhamento do autor de
  forma barata); o aviso fica só na documentação.

### 4.4 Tabela no padrão IBGE

```latex
\begin{tabelaibge}{lrr}
  Região & 2020 & 2026 \\ \ibgemeio
  Norte  & 10   & 12   \\
\end{tabelaibge}
```

- Ambiente sobre `tabular`: filete no topo, filete depois do cabeçalho
  (`\ibgemeio`), filete no fim; sem filetes verticais; laterais abertas. Conferir
  nas Normas de Apresentação Tabular do IBGE, que o Manual cita na 2.11.

### 4.5 Testes

- `rtu32-fonte-autor-e-adaptada.py`: texto de `\fonteautor`, chave
  `ilustracoes/fonteautor`, `\fonteadaptada` com e sem página, dentro de figura com
  e sem `\illustrationwidth`; e que `\source` continua igual (o mesmo documento com
  `\source{Elaboração própria.}` dá a mesma página).
- `rtu33-nota-da-ilustracao.py`: nota abaixo da fonte, mesmo corpo, mesma largura.
- `rtu34-alinhamento.py`: com `centro`, o centro da imagem coincide com o centro
  da mancha; com `esquerda`, a borda esquerda na margem; com `livre`, igual a hoje.
- `rtu35-tabela-ibge.py`: três filetes horizontais, nenhum vertical (contar
  retângulos finos no conteúdo da página).
- Atuais: `r18-legenda-em-cima-fonte-embaixo`, `rt45-legenda-na-largura`,
  `rtu…` da fonte; `rtu22`.

### 4.6 Documentação e exemplos

`ufrj.dtx` na seção de ilustrações (~2208, ao lado de `\illustrationwidth`):
`\fonteautor`, `\fonteadaptada`, `\nota`, a chave de alinhamento e `tabelaibge`;
tabela de sinônimos (~1614). Quickref. Guias: a figura do exemplo usa
`\fonteautor`. **Capítulo `proposta.tex` do modelo inicio** (gerado de `ufrj.dtx`):
trocar `\source{Elaborada pelo autor.}` por `\fonteautor`? — **não**: mudaria o
texto do `iniciomsc` na referência do `rtu22`. Decidir junto: ou fica `\source`
com o texto de hoje, ou muda e regera a referência **só** do inicio, explicando.
Exemplo máximo: figura com `\fonteadaptada` e `\nota`, e uma `tabelaibge`, numa
seção nova. FAQ: "Qual a fonte de uma figura que eu fiz?".

---

## Fase 5 (B) — Fontes, sem mexer em tamanhos

### 5.1 Família

```latex
\ufrjsetup{
  fonte/texto   = lmsans,     % lmsans (padrão) | lmodern | tgheros | tgtermes | libertinus
  fonte/titulos = texto,      % texto (padrão) | ou uma família da lista
  fonte/codigo  = lmtt,       % lmtt (padrão) | inconsolata | sourcecodepro
}
```

- Padrão = hoje: `lmodern` carregado (~4160) e `\familydefault=\sfdefault` por
  `semserifa` (~5478). `comserifa` continua valendo e equivale a
  `fonte/texto=lmodern`.
- Cada valor é um par (pacote, ajuste de `\familydefault`), carregado na hora do
  `\ufrjsetup` (preâmbulo). Matemática: manter `lmodern` para a matemática (ou o
  par matemático da família, se existir e for vetorial — `newtxmath` com `tgtermes`).
- **Lista fechada** de famílias testadas no veraPDF (todas Type1/OpenType
  vetoriais, embutidas). Família fora da lista: aviso e padrão.
- `fonte/titulos`: aplica a família só dentro do `\ufrj@aplicatitulos` (Fase 2) e
  das entradas do sumário (2.6 manda o sumário igual ao corpo do título).
- O colofão já lê `\familydefault` (~6989): conferir que mostra o nome bonito da
  família nova (tabela de nomes ~6990).

### 5.2 Fonte menor e uniforme

- Chave `fonte/menor = 10pt | 11pt` (padrão `10pt` = `\footnotesize` hoje).
- Criar `\ufrj@menor` e trocar o `\footnotesize` literal **onde a 2.2(b) fala de
  fonte menor**: `\captionsetup{font=…}` (~4605, via `\DeclareCaptionFont{ufrjmenor}`),
  `\cpsource`, `longquote`/`citacao`, notas de rodapé (o `\footnotesize` do
  `\@footnotetext` — redefinir `\@makefntext`? **cuidado**: a forma da nota está
  testada em `rt37-notas-de-rodape`), paginação (o fólio já é 10 pt: conferir se é
  `\footnotesize`), ficha (não: a ficha é do SiBI).
- Uniforme: **um só** tamanho para todos esses lugares, como manda a 2.2(b).

### 5.3 Testes

- `rtu36-familia.py`: para cada família, `pdffonts` mostra a família, **todas
  embutidas**, nenhuma Type3; veraPDF (quando disponível — o `build-check` já roda)
  conforme; colofão cita a família.
- `rtu37-fonte-menor.py`: com `11pt`, legenda, fonte, citação longa e nota em 11 pt
  (corpo pelos fragmentos); com o padrão, 10 pt (como hoje).
- Atuais: `test_comserifa`, `rt37`, `r09`…; `rtu22`.

### 5.4 Documentação

`ufrj.dtx`: chaves de fonte na seção nova de aparência; a opção `comserifa`
documentada como atalho. FAQ: "Eu posso mudar o estilo do texto?" passa a apontar
`fonte/texto` em vez de `\usepackage{tgtermes}` à mão (que continua funcionando).
Exemplo máximo: chaves comentadas.

---

## Fase 6 (E, parte 2) — Folhas separadoras, referências por apêndice, lombada

### 6.1 Folhas separadoras

- `\folhadeapendices` e `\folhadeanexos` (sinônimos `\appendixsheet`,
  `\annexsheet`): uma folha com "APÊNDICES"/"ANEXOS" centrado na altura, sem
  número de capítulo; **opcional** (padrão: não existe, como hoje). Entrada no
  sumário: conferir a 3.1.2.1.6/NBR 6027 (o abnTeX2 põe; se a norma não pedir,
  chave `apendices/separadoranosumario = nao`).
- Teste `rtu38-folhas-separadoras.py`.

### 6.2 Referências dentro do apêndice (NBR 14724:2024)

- **Antes de programar:** conferir se o **Manual da UFRJ** adotou a regra. Se não
  adotou, fica como opção desligada.
- Chave `apendices/referencias = juntas | separadas` (padrão `juntas` = hoje).
- `separadas`: no `\appendix` e no `\annex`, cada `\chapter` abre um
  `\newrefsegment`; o comando `\referenciasdoapendice` (sinônimo
  `\appendixreferences`) compõe, no fim do apêndice, `\printbibliography[segment=\therefsegment, heading=ufrjapendice]`
  com o título "Referências" sem número e **fora** do sumário. A lista geral
  continua com tudo (padrão do biblatex) — **conferir** se a norma quer as obras
  citadas só no apêndice **fora** da lista geral; se quiser, filtrar a lista geral
  com `\DeclareBibliographyCategory` marcando as citadas no texto principal.
- Teste `rtu39-referencias-do-apendice.py`: obra citada só no apêndice aparece na
  lista do apêndice; obra citada no texto, só na geral (ou nas duas, conforme a
  decisão); padrão = hoje.

### 6.3 Lombada (NBR 12225:2023) — prioridade baixa

- **Antes:** ler a NBR 12225:2023 (direção do texto, elementos: autor, título,
  volume, ano, logotipo?).
- A classe grava os dados em `\jobname.lom` (autor, título, ano, volume) no fim da
  compilação; o `.ins` gera `ufrj-lombada.tex`, um documento `standalone` que lê
  o `.lom` e compõe a lombada girada. **Não** entra no PDF/A do depósito.
  Comando do aluno: compilar `ufrj-lombada.tex` (o FAQ explica).
- Teste `rtu40-lombada.py`: o `.lom` sai; a lombada compila; texto na ordem da
  norma.

### 6.4 Documentação

`ufrj.dtx` (pós-textuais), quickref, guias, exemplo máximo (folha de apêndices
**comentada**; `\referenciasdoapendice` comentado), FAQ.

---

## Fase 7 (F) — Outros documentos com a mesma classe

**Antes de cada item:** obter e ler a norma (NBR 10719 para relatório; NBR
15287:2025 para projeto; NBR 6022:2018 para artigo). Cada item pode ser cortado
sem afetar os outros.

### 7.1 Relatório técnico (`relatorio`) — o mais útil para a COPPE

- Novo tipo em ~5160, no molde do `grad`: `\ufrj@doctypekey{rel}`, sem grau, sem
  banca, sem folha de aprovação; capa e folha de rosto com o **número do
  relatório** (`\reportnumber{ES-123/2026}`, sinônimo `\numerorelatorio`), a
  instituição, o local e a data.
- Elementos da NBR 10719: errata (Fase 1), agradecimentos, resumo, listas, sumário;
  a ficha catalográfica conforme a norma (folha adicional sem a Coleta CAPES).
- A unidade declara a série (PESC: "Relatório Técnico ES-") por
  `\ufrjdefunitstring`.
- Strings nos cinco idiomas.
- Testes `rtu41-relatorio.py`: capa, rosto com número, sem folha de aprovação,
  ordem; `rtu22` intocado.

### 7.2 Projeto de pesquisa (`projeto`, NBR 15287:2025)

- Tipo novo: capa, folha de rosto com "Projeto de pesquisa apresentado a…",
  sumário, texto (tema, problema, objetivos…), referências, cronograma (sugerir um
  ambiente `cronograma` simples). Sem resumo obrigatório? — conferir.
- Diferença para `dscexam`: o exame é da classe e da COPPE; o projeto é a forma da
  NBR 15287. Avaliar se não é o mesmo documento com outra folha de rosto.
- Teste `rtu42-projeto.py`.

### 7.3 Artigo (`artigo`, NBR 6022:2018) — prioridade baixa

- Sem capa nem folhas pré-textuais; título, autores com afiliação em nota,
  resumo e palavras-chave no início, texto, referências. Talvez em duas colunas
  (opção `twocolumn` já existe para a classe? conferir o que ela faz hoje).
- Teste `rtu43-artigo.py`.

### 7.4 Documentação e exemplos

`ufrj.dtx`: tipos novos na tabela de tipos e no quickref. **Exemplos novos**:
`coppe-relatorio-exemplo.tex` (e talvez `coppe-projeto-exemplo.tex`) gerados por
`ufrj-coppe.ins`, entram em `tools/distribuicoes.py` (lista da `dist-coppe`) e na
página do site. Guia COPPE: seção "Outros documentos".

---

## Exemplos: o que muda em cada um

| Arquivo (gerado de) | Muda |
|---|---|
| `coppe-max-exemplo.tex` (`ufrj-coppe.dtx`, módulo `maxexemplo`) | **O principal.** (1) Preâmbulo: bloco `\ufrjsetup{...}` comentado com **todas** as chaves e os padrões. (2) Capítulo novo "Recursos de aparência e de norma (5.1)" demonstrando, **ligados**: `citacao`, `\grifonosso`, `\supressao`, `\fonteautor`, `\fonteadaptada`, `\nota`, `tabelaibge`. (3) Errata e folhas separadoras comentadas. Como o capítulo novo muda o exemplo, a referência do `rtu22` deste arquivo é regerada **uma vez**, num commit próprio, depois que a Fase 2 provar que, **sem** o capítulo novo, a saída é idêntica. |
| `poli-max-exemplo.tex` (`ufrj-poli.dtx`) | O mesmo bloco comentado e o capítulo novo, menor. |
| `coppe-min-exemplo.tex`, `poli-min-exemplo.tex` | Só um comentário apontando `\ufrjsetup` e a errata. |
| `example_pt/en/es/fr/it.tex` | `longquote` → `citacao` onde houver; um `\fonteautor`; strings novas aparecem nos cinco idiomas (teste de idioma). |
| `iniciomsc/iniciodsc/iniciottc.tex` e `capitulos/*.tex` | Comentário no preâmbulo listando as chaves mais pedidas (forma do capítulo, família). Texto dos capítulos: decidir na Fase 4 se `\fonteautor` entra. |
| `covers_5languages.tex` | Nada. |

## Manuais e documentos: o que muda

| Documento | Fases |
|---|---|
| `ufrj.pdf` (manual da classe, `ufrj.dtx`) | Todas: seção nova "Personalizar a aparência", errata, citações 2023, ilustrações, pós-textuais, tipos novos; tabela de sinônimos; `\changes{v5.1.0}`. |
| `ufrj-quickref.pdf` | Todas: blocos novos. |
| `ufrj-coppe.pdf`, `coppe-quickref.pdf`, `coppe-guia.pdf` | Errata, `\estilodocapitulo`, `citacao`, `\fonteautor`, relatório. |
| `ufrj-poli.pdf`, `poli-quickref.pdf`, `poli-guia.pdf` | Idem, sem relatório. |
| `manual.pdf` (`src/manual.tex`) | Onde fala de liberdade de estilo (família, citação, ilustração), apontar as chaves; errata. |
| `README.md`, `src/distribuicao/*/README.md` | Um parágrafo "Personalizar sem sair da norma". |
| `docs/faq.html` | Perguntas: estilo do texto (reescrita), errata, grifo nosso, fonte de figura própria, relatório técnico. |
| `CHANGELOG.md`, `TODO.md` | Entrada 5.1.0; o que ficou para depois. |

## Ordem de execução e pontos de parada

1. Fase 0 → commit dos JSON de referência **no `master`**? Não: no `ideando`,
   gerados a partir do `master` (o script faz `git worktree` do `master` num
   diretório temporário, ou compila antes de qualquer mudança).
2. Fase 1 (errata) → prova + regressivo + `rtu22`. **Ponto de parada 1:** mostrar ao
   Jerry o PDF da errata.
3. Fase 2 (títulos + `\ufrjsetup`) → **ponto de parada 2:** PDF com as quatro
   formas lado a lado para escolher/aprovar.
4. Fase 3 (citações; 3.4 só se o Manual pedir).
5. Fase 4 (ilustrações).
6. Fase 5 (fontes) → veraPDF em cada família.
7. Fase 6 (separadoras, referências por apêndice — depende do Manual; lombada).
8. Fase 7 (relatório; projeto e artigo só com a norma em mãos) → **ponto de
   parada 3:** exemplo de relatório técnico do PESC.
9. Fechamento: exemplos e manuais finais, `versao.py --subir 2` (5.1.0) **só
   quando o Jerry decidir fundir**, `distribuicoes.py --montar --zip --site`.

## Riscos conhecidos

- **`l3keys` e o `\ProcessOptions`**: `\ufrjsetup` é de documento, não substitui as
  opções de classe; as opções antigas (`comserifa`, `numeracaoporcapitulo`…)
  continuam e não ganham sinônimo em chave nesta versão, para não haver duas
  fontes de verdade.
- **biblatex só no preâmbulo**: `citacao/etal` tem de agir dentro do `\ufrjsetup`.
  Se o aluno chamar `\ufrjsetup` antes do biblatex estar carregado (não acontece: a
  classe o carrega), guardar e aplicar no `\AtEndPreamble`.
- **`\footnotesize` nas notas** (Fase 5.2): mexer no tamanho das notas pode
  quebrar `rt37`; fazer por último e só por chave.
- **Referência do `rtu22` instável** entre MiKTeX e TeX Live (fontes, hifenização):
  gerar e conferir sempre no MiKTeX do Jerry, que é o ambiente-alvo; no Linux,
  rodar o `rtu22` só como aviso.
- **Overleaf**: `l3keys` e `titlesec` estão lá; confirmar com um projeto de teste
  antes de fundir.
