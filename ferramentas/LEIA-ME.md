# Ferramentas do site

## gerar-en.py — versão inglesa do site
O site em inglês (`en/index.html`) é gerado a partir do português. **Nunca editar `en/index.html` à mão.**

1. Alterar `index.html` (português).
2. Se houver texto novo, juntar o par `("frase em português", "English sentence")` à lista `T` do script.
3. Na raiz do repositório: `python3 ferramentas/gerar-en.py .`
4. A linha `sem correspondência: [...]` tem de sair vazia. Se não sair, falta traduzir as frases listadas.

## gerar-cv-antigo.py — CVs em PDF
Versão antiga do gerador dos CVs, só como referência de desenho. O conteúdo está desatualizado (ver o cabeçalho do ficheiro).
Os CVs atuais estão em `cv/`.
