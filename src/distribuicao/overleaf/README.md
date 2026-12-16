# CoppeTeX no Overleaf — tese ou dissertação da COPPE

**Este `.zip` é um projeto do Overleaf pronto.** Ele tem a classe, o estilo da
COPPE, os estilos de bibliografia, os logotipos e um trabalho completo para
você começar a escrever por cima — o arquivo `inicio`.

> Esta pasta é gerada. A fonte está em `src/`, no repositório
> <https://github.com/COPPE-UFRJ/CoppeTeX>, e a próxima geração apaga o que
> tiver sido mudado à mão aqui dentro. Versão @VERSAO@.

> 🌐 **Site do projeto: <https://coppetex.coppe.ufrj.br>**

## Em 30 segundos

1. No Overleaf: **New Project → Upload Project** e solte este `.zip`.
2. **Comece pelo arquivo `inicio`**: em *Menu → Main document*, escolha o
   `iniciomsc.tex` (dissertação de mestrado) ou o `iniciodsc.tex` (tese de
   doutorado).
3. Compile-o como está; depois troque os dados pelos seus e escreva por cima
   dos capítulos, em `capitulos/`. As figuras ficam em `imagens/`, e as
   referências, em `referencias.bib`.

Dúvidas comuns estão nas **[perguntas frequentes](https://coppe-ufrj.github.io/CoppeTeX/faq.html)** do site.

As duas primeiras linhas de todo trabalho da COPPE são:

```latex
\documentclass[dsc]{ufrj}   % dsc = tese; msc = dissertação
\usepackage{ufrj-coppe}
```

A classe `ufrj` implementa o Manual da UFRJ/SiBI; o estilo `ufrj-coppe` traz o
que é da COPPE — o nome do Instituto, os treze Programas, o logotipo e as
frases da Norma COPPE.

## O que o Overleaf precisa saber

**O compilador é o pdfLaTeX**, que já é o padrão. Em *Menu → Compiler*,
confirme `pdfLaTeX`; em *Menu → TeX Live version*, use a mais recente.

**A bibliografia é biblatex com biber**, e o Overleaf escolhe o biber sozinho
quando vê o `\addbibresource`. O `latexmkrc` deste projeto é quem manda as
listas de siglas, de símbolos, o glossário e o índice passarem pelo
`makeindex` — sem ele essas listas saem vazias. Não apague esse arquivo.

**O que é da classe está em `coppetex/`** — estilos de bibliografia, os
arquivos de todo idioma e os logotipos —, e a classe sabe procurar ali. Não
mexa nessa pasta; o seu trabalho e as suas figuras ficam fora dela.

## Os documentos do projeto

- `iniciomsc.tex` e `iniciodsc.tex` — **o ponto de partida**: um trabalho
  completo, com os capítulos em `capitulos/`;
- `coppe-min-exemplo.tex` — só o que a norma exige, num arquivo só;
- `coppe-max-exemplo.tex` — tudo o que a classe oferece — listas, glossário,
  índice, PDF/A, folha adicional da CAPES —, comentado linha a linha, para
  consultar.

O Overleaf compila **um** deles, o *documento principal*. Confira em
*Menu → Main document* que é o seu `inicio` (ou o seu trabalho, se você
renomeá-lo); para ver um exemplo, troque ali e compile.

## A declaração de uso de IA

A Portaria CAPES 494/2026 manda declarar no trabalho os sistemas de IA usados e a
finalidade. O `inicio` já traz o ambiente `declaracaoia` no fim: preencha um
`\sistemaia{sistema}{finalidade}` para cada sistema ou, se não usou nenhum,
troque o ambiente por `\semusodeia`. As regras estão em
[Uso de IA](https://coppe-ufrj.github.io/CoppeTeX/uso-de-ia.html).

## A folha adicional e o aviso do Registro

A folha adicional (ficha catalográfica) sai logo depois da folha de rosto; as
opções de classe `folhaadicionalnofim` e `semfolhaadicional` a levam para o fim
ou a tiram. O trabalho termina com uma folha que reproduz o aviso do Registro
da COPPE sobre a folha da Coleta CAPES; a opção `semaviso` a tira.

## Outros idiomas

Os arquivos de todo idioma já estão em `coppetex/`. Escrever em outro idioma é
só trocar a opção da classe:

```latex
\documentclass[dsc,english]{ufrj}
```

## Os manuais

Os manuais em PDF estão na pasta `manuais/` deste projeto: o `ufrj.pdf` (o
manual da classe, com toda opção e todo comando), o `ufrj-coppe.pdf` (o que é
da COPPE), o `manual.pdf` (a norma demonstrada por um documento que a
obedece), as duas folhas de consulta rápida (`ufrj-quickref.pdf` e
`coppe-quickref.pdf`) e os dois exemplos já compilados. Nenhum documento
depende dessa pasta; apague-a se quiser um projeto mais leve.

## Pedidos e defeitos

O projeto mora no GitHub: <https://github.com/COPPE-UFRJ/CoppeTeX>.

Para **pedir uma melhoria** ou **avisar de um defeito**, abra uma *issue* em
<https://github.com/COPPE-UFRJ/CoppeTeX/issues>. Num defeito, diga a versão
da classe (a linha `Document Class: ufrj` do `.log`), mande o menor `.tex` que o
reproduz e, se houver, o `.log` da compilação.

## Licença

GNU General Public License versão 3 — veja o `COPYING.txt`.
