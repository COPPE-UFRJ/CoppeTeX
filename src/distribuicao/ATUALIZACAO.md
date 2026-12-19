# Atualização da CoppeTeX para a versão @VERSAO@

Este `.zip` traz só os arquivos da classe. Não há nele nenhum capítulo, figura
ou base de referências: pode ser aberto por cima do seu trabalho.

1. Guarde uma cópia da pasta do trabalho e o último PDF.
2. **No seu computador**, extraia o `.zip` na pasta do trabalho e aceite
   substituir os arquivos. **No Overleaf**, extraia-o no computador e envie os
   arquivos e a pasta `coppetex/` para a raiz do projeto, aceitando substituir.
3. Apague os auxiliares (`latexmk -C`, ou recompile do zero no Overleaf) e
   compile.
4. Compare com o PDF guardado e leia os avisos novos do `.log`.

São substituídos: a classe (`ufrj.cls`), o estilo da sua unidade
(`ufrj-coppe.sty` ou `ufrj-poli.sty`), `ufrj.ist`, `latexmkrc` e `coppetex/`. Se
você mudou algum deles, refaça a mudança num `.sty` seu.

O que mudou: <https://github.com/COPPE-UFRJ/CoppeTeX/blob/master/CHANGELOG.md>
