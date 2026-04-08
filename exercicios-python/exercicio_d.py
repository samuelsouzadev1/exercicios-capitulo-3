tempo = float(input("Digite o tempo gasto: "))
velocidade = float(input("Digite a velocidade média: "))
distancia = tempo * velocidade
litros_usados = distancia / 12

print(f"Tempo gasto: {tempo} horas")
print(f"Velocidade média: {velocidade} km/h")
print(f"Distância percorrida: {distancia:.2f} km")
print(f'A quantidade de combustível gasta na viagem foi: {litros_usados:.2f} litros')