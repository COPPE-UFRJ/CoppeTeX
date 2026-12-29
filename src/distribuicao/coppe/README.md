# CoppeTeX para a COPPE — teses e dissertações

**Esta pasta é tudo o que você precisa para escrever uma tese ou dissertação da
COPPE/UFRJ em LaTeX.** Esta é a CoppeTeX 5.1.1. Baixe só ela — ou o `.zip` do *release*, que é a mesma
coisa — e ignore o resto do repositório.

> Esta pasta é gerada. Não edite nada aqui dentro: a fonte está em `src/` no
> repositório <https://github.com/COPPE-UFRJ/CoppeTeX>, e a próxima geração
> apaga o que tiver sido mudado à mão.

> 🌐 **Site do projeto: <https://coppetex.coppe.ufrj.br>** — baixe tudo e leia
> os manuais no navegador.

## Em 30 segundos

1. Copie **os arquivos da raiz desta pasta e as pastas `coppetex/`,
   `capitulos/` e `imagens/`** para a pasta do seu trabalho.
2. **Comece pelo arquivo `inicio`**: o `iniciomsc.tex` para uma dissertação de
   mestrado, o `iniciodsc.tex` para uma tese de doutorado. É um trabalho
   completo — os capítulos estão em `capitulos/`, a figura em `imagens/` e as
   referências em `referencias.bib`. Compile-o como está, troque os dados pelos
   seus e escreva por cima dos capítulos.
3. Compile com `latexmk -pdf iniciomsc` (ou pdflatex → biber → pdflatex →
   pdflatex).

Dúvidas comuns — como mudar o que parece fixo no documento — estão nas
**[perguntas frequentes](https://coppe-ufrj.github.io/CoppeTeX/faq.html)** do site.

As duas primeiras linhas de todo trabalho da COPPE são:

```latex
\documentclass[dsc]{ufrj}   % dsc = tese; msc = dissertação
\usepackage{ufrj-coppe}
```

A classe `ufrj` implementa o Manual da UFRJ/SiBI; o estilo `ufrj-coppe` traz o
que é da COPPE — o nome do Instituto, os treze Programas, o logotipo e as frases
da Norma COPPE.

## A regra da arrumação

**Ao lado do seu `.tex` ficam só a classe, o estilo da COPPE e os exemplos; o
resto da classe mora em `coppetex/`, e a própria classe sabe procurar lá.**
Não há nada a mover, nem para escrever em inglês ou espanhol, e compila de
qualquer jeito: `pdflatex` à mão, o botão do seu editor, `latexmk` ou Overleaf.

| Pasta | O que é | O que fazer |
|---|---|---|
| **raiz** | Classe, estilo da COPPE, o seu arquivo `inicio`, exemplos em português, bases de referências | Copie para a pasta do trabalho. |
| `capitulos/` | Os capítulos, o apêndice e o anexo que o `inicio` inclui | Escreva o seu trabalho aqui. |
| `imagens/` | As figuras do trabalho | Ponha as suas aqui. |
| `coppetex/` | Estilos de bibliografia, os arquivos de **todo** idioma e os logotipos | Copie junto, sem abrir. |
| `manuais/` | Os PDFs para ler | Nada. |
| `exemplos/` | Exemplos em **inglês** e em **espanhol**, com o PDF de cada um | Para usar um, traga o `.tex` para a raiz. |

## Os arquivos da raiz

| Arquivo | Para que serve |
|---|---|
| `ufrj.cls` | A classe. |
| `ufrj-coppe.sty` | O estilo da COPPE, carregado logo depois da classe. |
| `ufrj.ist` | Ordenação das listas de siglas, abreviaturas e símbolos e do glossário. Fica na raiz porque quem o lê é o `makeindex`, e não o LaTeX. |
| `latexmkrc` | Receita de compilação para `latexmk` e Overleaf: monta as listas sozinho. |
| `iniciomsc.tex` / `iniciodsc.tex` | **Comece por aqui**: o documento principal de uma dissertação de mestrado ou de uma tese de doutorado, já arrumado em `capitulos/` e `imagens/`. |
| `referencias.bib` | A base de referências do `inicio`: troque pelas suas. |
| `coppe-min-exemplo.tex` | Só o que a norma exige, num arquivo só. |
| `coppe-max-exemplo.tex` | Tudo o que a classe oferece, comentado linha a linha. |
| `exemplo.bib` | Base de referências dos exemplos, com uma entrada de cada tipo do Manual. |
| `COPYING.txt` | Licença GNU GPL v3. |

Em `coppetex/` estão os estilos biblatex (`ufrj.dbx`, `ufrj.bbx`, `ufrj.cbx` e
os `ufrj-numeric`), os termos de bibliografia de cada idioma (`*-ufrj.lbx`),
os pacotes de idioma da classe (`ufrj-lang-*.def`) e, em `coppetex/logos/`, os
logotipos da UFRJ e da COPPE.

## A bibliografia (biblatex)

A classe já carrega o biblatex com os estilos `ufrj` — você **não** escreve
`\usepackage{biblatex}`. Basta declarar a base e imprimir:

```latex
\addbibresource{referencias/minha-tese.bib}   % pode ficar numa subpasta
...
\printbibliography
```

- **Autor-data** é o padrão: `\citet{chave}` → Silva (2020);
  `\citep{chave}` → (SILVA, 2020). Para o *apud*, `\citetapud` e `\citepapud`.
- **Numérico**: passe a opção `numbers` à classe, `\documentclass[dsc,numbers]{ufrj}`.
  O Manual não admite o sistema numérico em trabalho com notas de rodapé.
- **Tipos de entrada**: além dos do biblatex, há os do Manual — `@dscthesis`,
  `@mscthesis`, `@tcc`, patentes, documentos jurídicos, audiovisuais etc. — e
  os campos podem ser escritos em português (`@livro`, `autor`, `titulo`,
  `edicao`). O `exemplo.bib` traz um de cada, com a referência como o Manual a
  imprime.
- **Compilação**: o backend é o **biber** (não o BibTeX). Sem rodar o biber, as
  citações saem em negrito com a chave.
- Os `.bib` podem morar numa subpasta (`referencias/`), e é o recomendado: com o
  caminho escrito, o biber não pega por engano um arquivo de mesmo nome da
  instalação do TeX.

O capítulo de bibliografia do `manuais/ufrj.pdf` tem todos os tipos, campos e
comandos de citação.

## Outros idiomas

Os arquivos de todo idioma já estão em `coppetex/`: basta a opção na classe,
`\documentclass[dsc,english]{ufrj}` ou `[dsc,spanish]`.

- **Inglês**: o exemplo é o `exemplos/example_en.tex`; traga-o para a raiz para
  compilar.
- **Espanhol**: o exemplo é o `exemplos/example_es.tex`, também para trazer
  para a raiz. O trabalho tem três resumos: português, inglês e espanhol.
- **Francês e italiano** compõem, mas não são admitidos pelo art. 57 da Resolução
  CEPG n.º 302/2024; os pacotes existem como demonstração.

## Mudar a aparência sem mudar as regras

O Manual fixa margens, espaçamento, ordem das folhas e numeração, mas deixa
livres a forma do título do capítulo, o destaque de cada nível de seção, a
família de letra e o recuo da citação longa. Mude-os com `\ufrjsetup`, no
preâmbulo, logo depois do `\usepackage{ufrj-coppe}`:

```latex
\ufrjsetup{capitulo/forma=filete, fonte/texto=lmodern}
```

Sem o `\ufrjsetup`, a aparência é a de sempre. A lista inteira das chaves, com
os valores padrão, está comentada no preâmbulo do `coppe-max-exemplo.tex`.

A classe também traz a **errata** (ambiente `errata`), as expressões da citação
(`\grifonosso`, `\traducaonossa`, `\supressao`), as **notas de referência**
com *Ibid.* e *op. cit.* (`\citenota`), os atalhos de fonte das ilustrações
(`\fonteautor`, `\fonteadaptada`, `\nota`), a tabela do IBGE (`tabelaibge`),
as folhas separadoras de apêndices e anexos e a lombada (`\lombada`). E compõe
o projeto de pesquisa (`mscprojeto`, `dscprojeto`) e o relatório técnico
(`relatorio`) com a mesma aparência. Tudo está no manual da classe.

## Como compilar

```
latexmk -pdf coppe-max-exemplo
```

ou, à mão: `pdflatex` → `biber` → `pdflatex` → `pdflatex`. As listas de siglas,
símbolos, o glossário e o índice passam pelo `makeindex`, que a classe roda
sozinha. Se o pdfTeX reclamar de *No room for a new \write*, instale o pacote
`morewrites` ou compile com `lualatex`.

No **Overleaf**, suba os arquivos da raiz e a pasta `coppetex/` junto com o
seu `.tex`; o `latexmkrc` já diz o que fazer.

Para **instalar de vez**, ponha os arquivos em `tex/latex/ufrj` da sua árvore
local do TeX e rode `texhash` (TeX Live) ou `initexmf --update-fndb` (MiKTeX).

## Atualizar a classe no meio do trabalho

Use o [`dist-coppe-atualiza.zip`](https://github.com/COPPE-UFRJ/CoppeTeX/raw/HEAD/dist-coppe-atualiza.zip),
que traz só os arquivos da classe. **Não abra o `.zip` completo por cima do
trabalho**: ele apagaria os seus `capitulos/` e `referencias.bib`.

1. Guarde uma cópia da pasta e o último PDF.
2. Extraia o `.zip` de atualização na pasta do trabalho e aceite substituir. No
   Overleaf, extraia-o no computador e envie os arquivos e a pasta `coppetex/`.
3. Apague os auxiliares (`latexmk -C`), compile e compare com o PDF guardado.

Não edite os arquivos da classe: a atualização os substitui. Os seus comandos
ficam num `.sty` seu. Mais em
[Versões e atualização](https://coppe-ufrj.github.io/CoppeTeX/faq.html#versoes).

## Antes de depositar

- O PDF sai em **PDF/A-2b** por padrão, como exige o item 2.2(d) do Manual.
- Inclua a ficha catalográfica real, gerada em
  <http://fichacatalografica.sibi.ufrj.br/> ou pedida à biblioteca do Programa,
  **depois de convertê-la**: o PDF do gerador não embute as fontes e, incluído
  como vem, faz o trabalho deixar de ser PDF/A. Com o Ghostscript (`gs` no
  Linux e no macOS):

  ```
  gswin64c -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -dPDFSETTINGS=/prepress -dEmbedAllFonts=true -sOutputFile=ficha-pdfa.pdf ficha.pdf
  ```

  e então `\catalogcard{ficha-pdfa.pdf}`. Ou, mais simples, transforme a ficha
  numa imagem PNG a 300 dpi (`pdftoppm -png -r 300 -singlefile ficha.pdf ficha`) e
  inclua `\catalogcard{ficha.png}`. Veja as
  [perguntas frequentes](https://coppe-ufrj.github.io/CoppeTeX/faq.html#ficha-pdfa).
- A **folha adicional** sai logo depois da folha de rosto. Para levá-la ao fim
  do documento, use a opção de classe `folhaadicionalnofim`; para tirá-la,
  `semfolhaadicional` (em inglês `endcapesform` e `nocapesform`).
- **Declaração de uso de IA** (Portaria CAPES 494/2026): no fim do trabalho,
  `\begin{declaracaoia}` com um `\sistemaia{sistema}{finalidade}` para cada
  sistema. Quem não usou IA escreve `\semusodeia`. Sem um dos dois, a classe
  avisa no `.log`. As regras: [Uso de IA](https://coppe-ufrj.github.io/CoppeTeX/uso-de-ia.html).
- O trabalho termina com uma folha que reproduz o **aviso do Registro da
  COPPE**: a folha adicional com as informações para a Coleta CAPES está em
  <https://registro.daac.coppe.ufrj.br/deposito-de-defesas/depositos-2/> e é
  preenchida pela Coordenação do Programa. Para tirar essa folha, use a opção
  `semaviso` (ou `nowarning`): `\usepackage[semaviso]{ufrj-coppe}`.
- Confira a lista de verificação no fim do `manuais/manual.pdf`. A norma da
  COPPE está no repositório (em `specs/` e em `src/normas/`).

## Se der problema

| Sintoma | Causa |
|---|---|
| `File 'ufrj.bbx' not found` ou `Logotipo ... nao encontrado` | Faltou copiar a pasta `coppetex/` para junto do trabalho. |
| `Programa 'PESC' nao declarado` | Faltou `\usepackage{ufrj-coppe}` depois do `\documentclass`. |
| Citações em negrito com a chave | Não rodou o biber. |
| `Cannot find 'exemplo.bib'` | O `.bib` não está onde o `\addbibresource` diz. |
| `File 'capitulos/introducao.tex' not found` | Faltou copiar a pasta `capitulos/` para junto do `inicio`. |

## Pedidos e defeitos

O projeto mora no GitHub: <https://github.com/COPPE-UFRJ/CoppeTeX>.

Para **pedir uma melhoria** ou **avisar de um defeito**, abra uma *issue* em
<https://github.com/COPPE-UFRJ/CoppeTeX/issues>. Num defeito, diga a versão
da classe (a linha `Document Class: ufrj` do `.log`), mande o menor `.tex` que o
reproduz e, se houver, o `.log` da compilação.

## Licença

GNU General Public License, versão 3 (`COPYING.txt`). As fontes comentadas
(`.dtx`) de tudo o que está aqui estão em `src/` no repositório.
