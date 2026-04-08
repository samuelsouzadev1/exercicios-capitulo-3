distancia = float(input("Digite a distância (km): "))
tempo = float(input("Digite o tempo (min): "))

if tempo != 0:
    velocidade = (distancia * 1000) / (tempo * 60)
    print(f'A velocidade do projétil foi: {velocidade:.2f} m/s')
else:
    print("Não é possível calcular com tempo igual a zero.")