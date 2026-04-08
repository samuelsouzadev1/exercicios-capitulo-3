# Entrada de dados
a = int(input("Votos do candidato A: "))
b = int(input("Votos do candidato B: "))
c = int(input("Votos do candidato C: "))
nulos = int(input("Votos nulos: "))
brancos = int(input("Votos em branco: "))

total = a + b + c + nulos + brancos

if total == 0:
    print("Não há votos para calcular.")
else:
    validos = a + b + c

    perc_validos = (validos / total) * 100
    perc_a = (a / total) * 100
    perc_b = (b / total) * 100
    perc_c = (c / total) * 100
    perc_nulos = (nulos / total) * 100
    perc_brancos = (brancos / total) * 100

    print("\nTotal de eleitores:", total)
    print(f"Percentual de votos válidos: {perc_validos:.2f}%")
    print(f"Percentual do candidato A: {perc_a:.2f}%")
    print(f"Percentual do candidato B: {perc_b:.2f}%")
    print(f"Percentual do candidato C: {perc_c:.2f}%")
    print(f"Percentual de votos nulos: {perc_nulos:.2f}%")
    print(f"Percentual de votos em branco: {perc_brancos:.2f}%")