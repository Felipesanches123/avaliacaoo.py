import csv

with open('filmes_avaliacao.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.reader(arquivo)
    next(leitor)  
    filmes = [[ano, titulo, float(nota)] for ano, titulo, nota in leitor]

filmes.sort(key=lambda x: (-x[2], x[1]))

top_filmes = filmes[:5]

with open('filmes_indicacao.csv', 'w', newline='', encoding='utf-8') as arquivo_saida:
    escritor = csv.writer(arquivo_saida)
    escritor.writerow(['Ano', 'Título', 'Nota'])
    escritor.writerows(top_filmes)

print("✅ Arquivo 'filmes_indicacao.csv' gerado com sucesso!")