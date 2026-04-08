salario = float(input("Digite seu salário: "))
taxa_reajuste = float(input("Digite a taxa de reajuste (%): "))

aumento = salario * (taxa_reajuste / 100)
salario_reajustado = salario + aumento

print(f'O seu novo salário é: {salario_reajustado}')