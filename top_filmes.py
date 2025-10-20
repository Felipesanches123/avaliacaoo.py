import csv

with open('filmes_indicacao.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.reader(arquivo)
    next(leitor)  
    filmes = [[ano, titulo, float(nota)] for ano, titulo, nota in leitor]

filmes.sort(key=lambda x: -x[2])

print("🎬 Top Filmes Indicados:")
for ano, titulo, nota in filmes:
    print(f"{titulo} ({ano}) - Nota: {nota}")