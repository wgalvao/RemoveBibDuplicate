#!/usr/bin/env python3
"""
BibTeX Duplicate Remover

Este script lê um arquivo BibTeX e remove referências duplicadas baseado em
critérios como título, autores e ano de publicação.
"""

import bibtexparser
import argparse
import sys
from typing import List, Dict, Set, Tuple
from collections import defaultdict


class BibDeduplicator:
    """Classe para remover duplicatas de arquivos BibTeX."""
    
    def __init__(self):
        self.parser = bibtexparser.bparser.BibTexParser()
        self.parser.ignore_nonstandard_types = False
        self.parser.homogenise_fields = True
    
    def read_bibtex_file(self, filepath: str) -> List[Dict]:
        """
        Lê um arquivo BibTeX e retorna uma lista de entradas.
        
        Args:
            filepath: Caminho para o arquivo BibTeX
            
        Returns:
            Lista de dicionários contendo as entradas BibTeX
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as bibtex_file:
                bib_database = bibtexparser.load(bibtex_file, parser=self.parser)
                return bib_database.entries
        except FileNotFoundError:
            print(f"Erro: Arquivo '{filepath}' não encontrado.")
            sys.exit(1)
        except Exception as e:
            print(f"Erro ao ler arquivo: {e}")
            sys.exit(1)
    
    def normalize_text(self, text: str) -> str:
        """
        Normaliza texto para comparação, removendo espaços extras,
        convertendo para minúsculas e removendo caracteres especiais.
        
        Args:
            text: Texto a ser normalizado
            
        Returns:
            Texto normalizado
        """
        if not text:
            return ""
        
        # Remove espaços extras e converte para minúsculas
        normalized = ' '.join(text.lower().split())
        
        # Remove caracteres especiais comuns em títulos
        special_chars = ['{', '}', '\\', '&', '--', '—', '–']
        for char in special_chars:
            normalized = normalized.replace(char, ' ')
        
        # Remove espaços extras novamente
        normalized = ' '.join(normalized.split())
        
        return normalized
    
    def extract_authors(self, entry: Dict) -> Set[str]:
        """
        Extrai e normaliza os autores de uma entrada BibTeX.
        
        Args:
            entry: Entrada BibTeX
            
        Returns:
            Conjunto de autores normalizados
        """
        authors = set()
        
        # Tenta diferentes campos de autor
        author_fields = ['author', 'editor', 'bookauthor']
        
        for field in author_fields:
            if field in entry and entry[field]:
                # Divide por 'and' e normaliza cada autor
                author_list = entry[field].split(' and ')
                for author in author_list:
                    # Remove espaços extras e converte para minúsculas
                    normalized_author = ' '.join(author.strip().lower().split())
                    if normalized_author:
                        authors.add(normalized_author)
        
        return authors
    
    def calculate_similarity(self, entry1: Dict, entry2: Dict, exact_match: bool = False) -> float:
        """
        Calcula a similaridade entre duas entradas BibTeX.
        
        Args:
            entry1: Primeira entrada
            entry2: Segunda entrada
            exact_match: Se True, só retorna 1.0 para entradas exatamente iguais
            
        Returns:
            Score de similaridade entre 0 e 1
        """
        if exact_match:
            return self.calculate_exact_similarity(entry1, entry2)
        
        score = 0.0
        total_weight = 0.0
        
        # Compara título (peso 0.4)
        if 'title' in entry1 and 'title' in entry2:
            title1 = self.normalize_text(entry1['title'])
            title2 = self.normalize_text(entry2['title'])
            if title1 and title2:
                if title1 == title2:
                    score += 0.4
                elif title1 in title2 or title2 in title1:
                    score += 0.3
            total_weight += 0.4
        
        # Compara autores (peso 0.3)
        authors1 = self.extract_authors(entry1)
        authors2 = self.extract_authors(entry2)
        if authors1 and authors2:
            intersection = len(authors1.intersection(authors2))
            union = len(authors1.union(authors2))
            if union > 0:
                jaccard_similarity = intersection / union
                score += 0.3 * jaccard_similarity
            total_weight += 0.3
        
        # Compara ano (peso 0.2)
        if 'year' in entry1 and 'year' in entry2:
            if entry1['year'] == entry2['year']:
                score += 0.2
            total_weight += 0.2
        
        # Compara tipo de publicação (peso 0.1)
        if 'ENTRYTYPE' in entry1 and 'ENTRYTYPE' in entry2:
            if entry1['ENTRYTYPE'] == entry2['ENTRYTYPE']:
                score += 0.1
            total_weight += 0.1
        
        # Retorna score normalizado
        return score / total_weight if total_weight > 0 else 0.0
    
    def calculate_exact_similarity(self, entry1: Dict, entry2: Dict) -> float:
        """
        Calcula similaridade exata entre duas entradas BibTeX.
        Só retorna 1.0 se as entradas forem exatamente iguais.
        
        Args:
            entry1: Primeira entrada
            entry2: Segunda entrada
            
        Returns:
            1.0 se exatamente iguais, 0.0 caso contrário
        """
        # Campos obrigatórios para comparação exata
        required_fields = ['title', 'author', 'year']
        
        for field in required_fields:
            if field in entry1 and field in entry2:
                val1 = self.normalize_text(entry1[field])
                val2 = self.normalize_text(entry2[field])
                if val1 != val2:
                    return 0.0
            elif field in entry1 or field in entry2:
                # Se um tem o campo e o outro não, não são iguais
                return 0.0
        
        # Compara tipo de entrada
        if entry1.get('ENTRYTYPE') != entry2.get('ENTRYTYPE'):
            return 0.0
        
        # Se chegou até aqui, são exatamente iguais
        return 1.0
    
    def find_duplicates(self, entries: List[Dict], threshold: float = 0.8, exact_match: bool = False) -> List[Tuple[int, int]]:
        """
        Encontra duplicatas em uma lista de entradas BibTeX.
        
        Args:
            entries: Lista de entradas BibTeX
            threshold: Limiar de similaridade para considerar duplicata
            exact_match: Se True, só detecta entradas exatamente iguais
            
        Returns:
            Lista de tuplas (índice1, índice2) de duplicatas encontradas
        """
        duplicates = []
        n = len(entries)
        
        for i in range(n):
            for j in range(i + 1, n):
                similarity = self.calculate_similarity(entries[i], entries[j], exact_match)
                if similarity >= threshold:
                    duplicates.append((i, j))
        
        return duplicates
    
    def remove_duplicates(self, entries: List[Dict], threshold: float = 0.8, exact_match: bool = False) -> List[Dict]:
        """
        Remove duplicatas de uma lista de entradas BibTeX.
        
        Args:
            entries: Lista de entradas BibTeX
            threshold: Limiar de similaridade para considerar duplicata
            exact_match: Se True, só remove entradas exatamente iguais
            
        Returns:
            Lista de entradas sem duplicatas
        """
        duplicates = self.find_duplicates(entries, threshold, exact_match)
        
        # Cria conjunto de índices a serem removidos
        to_remove = set()
        for i, j in duplicates:
            # Mantém a entrada com mais campos preenchidos
            if len(entries[i]) >= len(entries[j]):
                to_remove.add(j)
            else:
                to_remove.add(i)
        
        # Remove duplicatas
        filtered_entries = [entry for idx, entry in enumerate(entries) if idx not in to_remove]
        
        return filtered_entries
    
    def write_bibtex_file(self, entries: List[Dict], filepath: str):
        """
        Escreve entradas BibTeX em um arquivo.
        
        Args:
            entries: Lista de entradas BibTeX
            filepath: Caminho do arquivo de saída
        """
        try:
            bib_database = bibtexparser.bibdatabase.BibDatabase()
            bib_database.entries = entries
            
            with open(filepath, 'w', encoding='utf-8') as bibtex_file:
                bibtexparser.dump(bib_database, bibtex_file)
        except Exception as e:
            print(f"Erro ao escrever arquivo: {e}")
            sys.exit(1)


def main():
    """Função principal do programa."""
    parser = argparse.ArgumentParser(
        description="Remove duplicatas de arquivos BibTeX",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  python bib_deduplicator.py input.bib output.bib
  python bib_deduplicator.py input.bib output.bib --threshold 0.9
  python bib_deduplicator.py input.bib output.bib --exact
  python bib_deduplicator.py input.bib output.bib --verbose
        """
    )
    
    parser.add_argument('input_file', help='Arquivo BibTeX de entrada')
    parser.add_argument('output_file', help='Arquivo BibTeX de saída')
    parser.add_argument('--threshold', type=float, default=0.8,
                       help='Limiar de similaridade para duplicatas (0.0-1.0, padrão: 0.8)')
    parser.add_argument('--exact', action='store_true',
                       help='Só remove entradas exatamente iguais (ignora threshold)')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Mostra informações detalhadas sobre duplicatas encontradas')
    
    args = parser.parse_args()
    
    # Valida threshold
    if not 0.0 <= args.threshold <= 1.0:
        print("Erro: Threshold deve estar entre 0.0 e 1.0")
        sys.exit(1)
    
    # Cria deduplicator
    deduplicator = BibDeduplicator()
    
    # Lê arquivo de entrada
    print(f"Lendo arquivo: {args.input_file}")
    entries = deduplicator.read_bibtex_file(args.input_file)
    print(f"Encontradas {len(entries)} entradas")
    
    # Encontra duplicatas
    if args.exact:
        print("Procurando duplicatas exatas...")
        duplicates = deduplicator.find_duplicates(entries, threshold=1.0, exact_match=True)
    else:
        print(f"Procurando duplicatas com threshold {args.threshold}...")
        duplicates = deduplicator.find_duplicates(entries, args.threshold)
    
    if args.verbose and duplicates:
        print(f"\nDuplicatas encontradas:")
        for i, j in duplicates:
            entry1 = entries[i]
            entry2 = entries[j]
            title1 = entry1.get('title', 'Sem título')[:50]
            title2 = entry2.get('title', 'Sem título')[:50]
            print(f"  - {title1}... (índice {i})")
            print(f"    {title2}... (índice {j})")
            print()
    
    # Remove duplicatas
    if args.exact:
        filtered_entries = deduplicator.remove_duplicates(entries, threshold=1.0, exact_match=True)
    else:
        filtered_entries = deduplicator.remove_duplicates(entries, args.threshold)
    removed_count = len(entries) - len(filtered_entries)
    
    print(f"Removidas {removed_count} duplicatas")
    print(f"Restaram {len(filtered_entries)} entradas únicas")
    
    # Escreve arquivo de saída
    print(f"Escrevendo arquivo: {args.output_file}")
    deduplicator.write_bibtex_file(filtered_entries, args.output_file)
    print("Concluído!")


if __name__ == "__main__":
    main()
