#!/usr/bin/env python3
"""
Exemplo de uso do BibDeduplicator
"""

from bib_deduplicator import BibDeduplicator

def main():
    # Cria uma instância do deduplicator
    deduplicator = BibDeduplicator()
    
    # Lê o arquivo de exemplo
    print("=== Exemplo de Uso do BibDeduplicator ===\n")
    
    entries = deduplicator.read_bibtex_file('exemplo.bib')
    print(f"Total de entradas no arquivo: {len(entries)}")
    
    # Mostra as entradas originais
    print("\n=== Entradas Originais ===")
    for i, entry in enumerate(entries):
        title = entry.get('title', 'Sem título')
        author = entry.get('author', 'Sem autor')
        year = entry.get('year', 'Sem ano')
        print(f"{i+1}. {title} - {author} ({year})")
    
    # Encontra duplicatas
    print(f"\n=== Procurando Duplicatas ===")
    duplicates = deduplicator.find_duplicates(entries, threshold=0.7)
    print(f"Encontradas {len(duplicates)} pares de duplicatas:")
    
    for i, j in duplicates:
        entry1 = entries[i]
        entry2 = entries[j]
        title1 = entry1.get('title', 'Sem título')
        title2 = entry2.get('title', 'Sem título')
        print(f"  - '{title1}' (índice {i})")
        print(f"    '{title2}' (índice {j})")
        print()
    
    # Remove duplicatas
    print("=== Removendo Duplicatas ===")
    filtered_entries = deduplicator.remove_duplicates(entries, threshold=0.7)
    removed_count = len(entries) - len(filtered_entries)
    
    print(f"Removidas {removed_count} duplicatas")
    print(f"Restaram {len(filtered_entries)} entradas únicas")
    
    # Demonstra o modo exato
    print("\n=== Modo Exato (só entradas exatamente iguais) ===")
    exact_duplicates = deduplicator.find_duplicates(entries, threshold=1.0, exact_match=True)
    print(f"Duplicatas exatas encontradas: {len(exact_duplicates)}")
    
    for i, j in exact_duplicates:
        entry1 = entries[i]
        entry2 = entries[j]
        title1 = entry1.get('title', 'Sem título')
        title2 = entry2.get('title', 'Sem título')
        print(f"  - '{title1}' (índice {i})")
        print(f"    '{title2}' (índice {j})")
        print()
    
    exact_filtered = deduplicator.remove_duplicates(entries, threshold=1.0, exact_match=True)
    exact_removed = len(entries) - len(exact_filtered)
    print(f"Removidas {exact_removed} duplicatas exatas")
    print(f"Restaram {len(exact_filtered)} entradas únicas")
    
    # Mostra as entradas após remoção
    print("\n=== Entradas Após Remoção ===")
    for i, entry in enumerate(filtered_entries):
        title = entry.get('title', 'Sem título')
        author = entry.get('author', 'Sem autor')
        year = entry.get('year', 'Sem ano')
        print(f"{i+1}. {title} - {author} ({year})")
    
    # Salva o resultado
    output_file = 'exemplo_sem_duplicatas.bib'
    deduplicator.write_bibtex_file(filtered_entries, output_file)
    print(f"\nResultado salvo em: {output_file}")

if __name__ == "__main__":
    main()
