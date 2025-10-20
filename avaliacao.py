import csv

with open('filmes.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.reader(arquivo)
    filmes = list(leitor)

filmes_avaliados = []

for ano, titulo in filmes:
    while True:
        try:
            nota = float(input(f'Dê uma nota de 0 a 10 para "{titulo}" ({ano}): '))
            if 0 <= nota <= 10:
                filmes_avaliados.append([ano, titulo, nota])
                break
            else:
                print("⚠️ A nota deve estar entre 0 e 10.")
        except ValueError:
            print("⚠️ Digite um número válido.")

with open('filmes_avaliacao.csv', 'w', newline='', encoding='utf-8') as arquivo_saida:
    escritor = csv.writer(arquivo_saida)
    escritor.writerow(['Ano', 'Título', 'Nota'])
    escritor.writerows(filmes_avaliados)

print("✅ Arquivo 'filmes_avaliacao.csv' salvo com sucesso!")