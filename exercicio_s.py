num1 = float(input("Digite um número: "))
num2 = float(input("Digite um outro número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2

print(f'A soma entre os valores {num1} e {num2} é {soma}')
print(f'A subtração entre os valores {num1} e {num2} é {subtracao}')
print(f'A multiplicação entre os valores {num1} e {num2} é {multiplicacao:.2f}')

if num2 != 0:
    divisao = num1 / num2
    print(f'A divisão entre {num1} e {num2} é {divisao:.2f}')
else:
    print("Não é possível dividir por zero.")