# Teste de conversão da ficha catalográfica (#172)

Experimento local em Windows com MiKTeX. O script Lua chama o Ghostscript do MiKTeX para converter a ficha de exemplo do repositório. A classe CoppeTeX e o Overleaf não participam deste teste.

Na raiz do repositório, execute no PowerShell:

```powershell
$teste = New-Item -Force -ItemType Directory build/teste-ficha-pdfa
Copy-Item tests/ficha-pdfa-lua/converter-ficha.lua,tests/ficha-pdfa-lua/perfil.ps $teste
Copy-Item src/fichacatalografica/fichacatalografica.pdf (Join-Path $teste ficha.pdf)
Copy-Item (kpsewhich sRGB.icc) (Join-Path $teste sRGB.icc)
Push-Location $teste
try {
    texlua converter-ficha.lua
    if ($LASTEXITCODE) { throw 'Conversão falhou' }
    pdffonts ficha.pdf
    pdffonts ficha-pdfa.pdf
    & "$env:USERPROFILE/verapdf/verapdf.bat" --format text --flavour 2b ficha.pdf ficha-pdfa.pdf
} finally {
    Pop-Location
}
```

O caminho do veraPDF no exemplo é o da instalação usada no teste. Resultado esperado: FAIL para a entrada e PASS para a saída. Como a entrada é um controle negativo, leia o resultado individual de cada arquivo.

Na execução com Ghostscript 9.25, a entrada referenciava Helvetica e Courier sem incorporá-las. O conversor carregou Nimbus Sans e Nimbus Mono e incorporou subconjuntos. As 109 palavras extraídas com pdftotext permaneceram na mesma ordem. A renderização teve pequenas diferenças. O Ghostscript também informou que descartou o modo de sobreimpressão 1. O resultado cobre esta ficha isolada. A validação da tese com uma ficha fornecida pelo usuário da issue continua pendente.
