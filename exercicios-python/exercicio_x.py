radicando = float(input("Digite o radicando: "))
indice = float(input("Digite o índice: "))

if indice == 0:
    print("O índice não pode ser zero.")
elif radicando < 0 and indice % 2 == 0:
    print("Não é possível calcular raiz par de número negativo.")
else:
    raiz = radicando ** (1 / indice)
    print(f'O resultado da raiz de índice {indice} de {radicando} é: {raiz}')