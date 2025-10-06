# BibTeX Duplicate Remover

Um projeto Python para ler arquivos BibTeX e remover referências duplicadas automaticamente.

## Características

- **Detecção Inteligente de Duplicatas**: Compara títulos, autores, ano e tipo de publicação
- **Algoritmo de Similaridade**: Usa múltiplos critérios para identificar duplicatas
- **Normalização de Texto**: Remove espaços extras e caracteres especiais para melhor comparação
- **Flexibilidade**: Permite ajustar o limiar de similaridade
- **Interface de Linha de Comando**: Fácil de usar via terminal
- **Modo Verboso**: Mostra detalhes sobre duplicatas encontradas

## Instalação

1. Clone ou baixe este repositório
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Uso

### Via Linha de Comando

```bash
# Uso básico
python bib_deduplicator.py input.bib output.bib

# Com threshold personalizado (0.0 a 1.0)
python bib_deduplicator.py input.bib output.bib --threshold 0.9

# Modo exato (só remove entradas exatamente iguais)
python bib_deduplicator.py input.bib output.bib --exact

# Modo verboso (mostra duplicatas encontradas)
python bib_deduplicator.py input.bib output.bib --verbose

# Ajuda
python bib_deduplicator.py --help
```

### Via Código Python

```python
from bib_deduplicator import BibDeduplicator

# Cria uma instância
deduplicator = BibDeduplicator()

# Lê arquivo
entries = deduplicator.read_bibtex_file('meu_arquivo.bib')

# Remove duplicatas (modo normal)
filtered_entries = deduplicator.remove_duplicates(entries, threshold=0.8)

# Remove duplicatas (modo exato)
exact_filtered = deduplicator.remove_duplicates(entries, threshold=1.0, exact_match=True)

# Salva resultado
deduplicator.write_bibtex_file(filtered_entries, 'arquivo_limpo.bib')
```

## Exemplo

Execute o exemplo incluído:

```bash
python exemplo_uso.py
```

Este script demonstra como usar o deduplicator com o arquivo `exemplo.bib` incluído.

## Algoritmo de Detecção

O algoritmo usa os seguintes critérios para detectar duplicatas:

1. **Título** (peso: 0.4): Compara títulos normalizados
2. **Autores** (peso: 0.3): Usa similaridade de Jaccard entre conjuntos de autores
3. **Ano** (peso: 0.2): Compara anos de publicação
4. **Tipo de Entrada** (peso: 0.1): Compara tipos (@article, @book, etc.)

### Normalização de Texto

- Remove espaços extras
- Converte para minúsculas
- Remove caracteres especiais ({, }, \, &, --, —, –)
- Trata autores separados por "and"

## Parâmetros

- **threshold**: Limiar de similaridade (0.0-1.0)
  - 0.0: Muito permissivo (poucas duplicatas detectadas)
  - 1.0: Muito restritivo (apenas duplicatas exatas)
  - **Padrão**: 0.8 (recomendado)

- **--exact**: Modo exato - só remove entradas exatamente iguais
  - Ignora o parâmetro threshold
  - Compara título, autor, ano e tipo de entrada
  - Mais conservador, só remove duplicatas perfeitas

## Arquivos do Projeto

- `bib_deduplicator.py`: Classe principal e script CLI
- `exemplo_uso.py`: Exemplo de uso programático
- `exemplo.bib`: Arquivo BibTeX de exemplo com duplicatas
- `requirements.txt`: Dependências Python
- `README.md`: Esta documentação

## Dependências

- `bibtexparser`: Para leitura e escrita de arquivos BibTeX

## Limitações

- Funciona melhor com entradas em inglês
- Pode não detectar duplicatas com diferenças significativas na formatação
- Requer que as entradas tenham pelo menos título ou autores para comparação

## Contribuições

Sinta-se à vontade para contribuir com melhorias, correções de bugs ou novas funcionalidades!
