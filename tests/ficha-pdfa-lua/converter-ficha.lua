local ok = os.execute("mgs -dBATCH -dNOPAUSE -dPDFA=2 -dPDFACompatibilityPolicy=1 -sDEVICE=pdfwrite -sColorConversionStrategy=RGB -sOutputFile=ficha-pdfa.pdf perfil.ps ficha.pdf")
assert(ok == true or ok == 0)


