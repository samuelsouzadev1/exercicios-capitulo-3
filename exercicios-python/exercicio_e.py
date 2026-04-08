valor = float(input("Digite o valor da prestação: "))
taxa = float(input("Digite o valor da taxa: "))
tempo = float(input("Digite o tempo em meses: "))

prestacao = valor + (valor * (taxa/100) * tempo)

print(f'O valor da sua prestação em atraso é {prestacao:.2f}')