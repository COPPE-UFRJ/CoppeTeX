# CoppeTeX para a Escola Politécnica — Projeto de Graduação

**Esta pasta é tudo o que você precisa para escrever o Projeto de Graduação da
Escola Politécnica/UFRJ em LaTeX.** Baixe só ela — ou o `.zip` do *release* — e
ignore o resto do repositório.

> A norma da Escola em vigor ainda é o Anexo da Resolução n.º 05/2012. Esta
> distribuição segue o Manual da UFRJ/SiBI (2026) e a proposta de Norma 2026 da
> Escola (no repositório, em `specs/`). Confirme com a coordenação do seu Curso
> antes de depositar.

> Esta pasta é gerada. Não edite nada aqui dentro: a fonte está em `src/` no
> repositório <https://github.com/COPPE-UFRJ/CoppeTeX>.

> 🌐 **Site do projeto: <https://coppetex.coppe.ufrj.br>** — baixe tudo e leia
> os manuais no navegador.

## Em 30 segundos

1. Copie **os arquivos da raiz desta pasta e as pastas `coppetex/`,
   `capitulos/` e `imagens/`** para a pasta do seu trabalho.
2. **Comece pelo arquivo `inicio`**: o `iniciottc.tex`. É um Projeto de
   Graduação completo — os capítulos estão em `capitulos/`, a figura em
   `imagens/` e as referências em `referencias.bib`. Compile-o como está,
   troque os dados pelos seus e escreva por cima dos capítulos.
3. Compile com `latexmk -pdf iniciottc` (ou pdflatex → biber → pdflatex →
   pdflatex).

Dúvidas comuns — como mudar o que parece fixo no documento — estão nas
**[perguntas frequentes](https://coppe-ufrj.github.io/CoppeTeX/faq.html)** do site.

As primeiras linhas de todo Projeto de Graduação da Escola são:

```latex
\documentclass[grad]{ufrj}
\usepackage{ufrj-poli}          % ou [times] / [arial] para fixar a letra
...
\department{ECI}                % a sigla do seu Curso
```

A classe `ufrj` implementa o Manual da UFRJ/SiBI; o estilo `ufrj-poli` traz o
que é da Escola — a marca, os Cursos com o título que cada um confere e as
frases da norma. A lista das siglas aceitas por `\department` está no
`manuais/ufrj-poli.pdf` e no `manuais/poli-quickref.pdf`.

Se o seu trabalho começou com `\documentclass{poli}`, ele continua compilando:
pegue a `poli.cls` de compatibilidade no repositório (em `src/`) e traga-a para
a raiz; ela carrega a `ufrj` com o estilo `ufrj-poli`.

## A regra da arrumação

**Ao lado do seu `.tex` ficam só a classe, o estilo da Escola e os exemplos; o
resto da classe mora em `coppetex/`, e a própria classe sabe procurar lá.**
Não há nada a mover, nem para escrever em outro idioma, e compila de qualquer
jeito: `pdflatex` à mão, o botão do seu editor, `latexmk` ou Overleaf.

| Pasta | O que é | O que fazer |
|---|---|---|
| **raiz** | Classe, estilo da Escola, o seu `iniciottc.tex`, exemplos, bases de referências | Copie para a pasta do trabalho. |
| `capitulos/` | Os capítulos, o apêndice e o anexo que o `iniciottc.tex` inclui | Escreva o seu trabalho aqui. |
| `imagens/` | As figuras do trabalho | Ponha as suas aqui. |
| `coppetex/` | Estilos de bibliografia, os arquivos de **todo** idioma e os logotipos | Copie junto, sem abrir. |
| `manuais/` | Os PDFs para ler | Nada. |

## Os arquivos da raiz

| Arquivo | Para que serve |
|---|---|
| `ufrj.cls` | A classe. |
| `ufrj-poli.sty` | O estilo da Escola Politécnica. |
| `ufrj.ist` | Ordenação das listas de siglas, abreviaturas e símbolos. Fica na raiz porque quem o lê é o `makeindex`, e não o LaTeX. |
| `latexmkrc` | Receita de compilação para `latexmk` e Overleaf: monta as listas sozinho. |
| `iniciottc.tex` | **Comece por aqui**: o documento principal do Projeto de Graduação, já arrumado em `capitulos/` e `imagens/`. |
| `referencias.bib` | A base de referências do `iniciottc.tex`: troque pelas suas. |
| `poli-min-exemplo.tex` | Só o que a norma exige, num arquivo só. |
| `poli-max-exemplo.tex` | Tudo o que a classe oferece, comentado. |
| `exemplo.bib` | Base de referências dos exemplos, com uma entrada de cada tipo do Manual. |
| `COPYING.txt` | Licença GNU GPL v3. |

Em `coppetex/` estão os estilos biblatex (`ufrj.dbx`, `ufrj.bbx`, `ufrj.cbx` e
os `ufrj-numeric`), os termos de bibliografia de cada idioma (`*-ufrj.lbx`),
os pacotes de idioma da classe (`ufrj-lang-*.def`) e, em `coppetex/logos/`, os
logotipos da UFRJ e da Escola.

## A bibliografia (biblatex)

A classe já carrega o biblatex com os estilos `ufrj` — não escreva
`\usepackage{biblatex}`. Basta declarar a base e imprimir:

```latex
\addbibresource{referencias/meu-projeto.bib}
...
\printbibliography
```

- **Autor-data** é o padrão: `\citet{chave}` → Silva (2020); `\citep{chave}` →
  (SILVA, 2020). Para o *apud*, `\citetapud` e `\citepapud`.
- **Numérico**: `\documentclass[grad,numbers]{ufrj}`. Não use com notas de rodapé.
- **Tipos de entrada** do Manual (`@tcc`, `@mscthesis`, patentes, documentos
  jurídicos…) e campos em português (`@livro`, `autor`, `titulo`). Veja o
  `exemplo.bib`.
- O backend é o **biber**, não o BibTeX.

## Mudar a aparência sem mudar as regras

O Manual fixa margens, espaçamento, ordem das folhas e numeração, mas deixa
livres a forma do título do capítulo, o destaque de cada nível de seção, a
família de letra e o recuo da citação longa. Mude-os com `\ufrjsetup`, no
preâmbulo, logo depois do `\usepackage{ufrj-poli}`:

```latex
\ufrjsetup{capitulo/forma=filete, fonte/texto=lmodern}
```

Sem o `\ufrjsetup`, a aparência é a de sempre. As chaves mais usadas estão
comentadas no preâmbulo do `poli-max-exemplo.tex`; a lista inteira, no manual da classe.

A classe também traz a **errata** (ambiente `errata`), as expressões da citação
(`\grifonosso`, `\traducaonossa`, `\supressao`), as **notas de referência**
com *Ibid.* e *op. cit.* (`\citenota`), os atalhos de fonte das ilustrações
(`\fonteautor`, `\fonteadaptada`, `\nota`), a tabela do IBGE (`tabelaibge`),
as folhas separadoras de apêndices e anexos e a lombada (`\lombada`). Tudo está no manual da classe.

## Como compilar

```
latexmk -pdf poli-max-exemplo
```

ou `pdflatex` → `biber` → `pdflatex` → `pdflatex`. No **Overleaf**, suba os
arquivos da raiz e a pasta `coppetex/` junto com o seu `.tex`.

## Atualizar a classe no meio do trabalho

Use o [`dist-poli-atualiza.zip`](https://github.com/COPPE-UFRJ/CoppeTeX/raw/HEAD/dist-poli-atualiza.zip),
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

- **Declaração de uso de IA** (Portaria CAPES 494/2026): no fim do trabalho,
  `\begin{declaracaoia}` com um `\sistemaia{sistema}{finalidade}` para cada
  sistema. Quem não usou IA escreve `\semusodeia`. Sem um dos dois, a classe
  avisa no `.log`. As regras: [Uso de IA](https://coppe-ufrj.github.io/CoppeTeX/uso-de-ia.html).
- O PDF sai em **PDF/A-2b** por padrão (item 2.2(d) do Manual).
- Inclua a ficha catalográfica real, de <http://fichacatalografica.sibi.ufrj.br/>,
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

## Pedidos e defeitos

O projeto mora no GitHub: <https://github.com/COPPE-UFRJ/CoppeTeX>.

Para **pedir uma melhoria** ou **avisar de um defeito**, abra uma *issue* em
<https://github.com/COPPE-UFRJ/CoppeTeX/issues>. Num defeito, diga a versão
da classe (a linha `Document Class: ufrj` do `.log`), mande o menor `.tex` que o
reproduz e, se houver, o `.log` da compilação.

## Licença

GNU General Public License, versão 3 (`COPYING.txt`). As fontes comentadas
(`.dtx`) estão em `src/` no repositório.
