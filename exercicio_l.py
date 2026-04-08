saldo = float(input("Digite o valor em reais (R$): "))
cotacao_dolar = float(input("Digite a cotação do dólar: "))

conversao = saldo / cotacao_dolar

print(f'O seu saldo em dólar é: US$ {conversao}')