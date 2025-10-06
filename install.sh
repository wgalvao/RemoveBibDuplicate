#!/bin/bash

# Script de instalação para o BibTeX Duplicate Remover

echo "=== BibTeX Duplicate Remover - Instalação ==="
echo

# Verifica se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "Erro: Python 3 não está instalado."
    echo "Por favor, instale Python 3 antes de continuar."
    exit 1
fi

echo "Python 3 encontrado: $(python3 --version)"
echo

# Instala dependências
echo "Instalando dependências..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependências instaladas com sucesso!"
else
    echo "✗ Erro ao instalar dependências."
    exit 1
fi

echo
echo "=== Instalação Concluída ==="
echo
echo "Para usar o programa:"
echo "  python3 bib_deduplicator.py arquivo_entrada.bib arquivo_saida.bib"
echo
echo "Para ver todas as opções:"
echo "  python3 bib_deduplicator.py --help"
echo
echo "Para testar com o exemplo:"
echo "  python3 exemplo_uso.py"
echo
