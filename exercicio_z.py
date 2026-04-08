num1 = int(input("Digite um número: "))
num2 = int(input("Digite outro número: "))

if num2 != 0:
    quadrado_da_divisao = (num1 / num2) ** 2
    print(f'O quadrado da divisão dos números é: {quadrado_da_divisao:.2f}')
else:
    print("Não é possível dividir por zero.")