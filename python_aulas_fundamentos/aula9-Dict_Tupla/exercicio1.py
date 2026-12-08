"""
1)Analise a tupla
numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
Faça um programa que informe:
Quantidade de elementos:
Maior número:
Menor número:
Soma:
Média:
Quantidade de pares:
Quantidade de ímpares:
Quantidade de números maiores que 20:
Quantidade de números menores que 10:
"""

numeros = (12, 7, 25, 8,42,15,30,3,18,21)

q_pares = 0
q_impares = 0
maior = 0
menor = 0

for i in numeros:
    if i % 2 == 0:
        q_pares+=1
    if i % 2 != 0:
        q_impares+=1  

for i in numeros : 
    match i:
        case i if i > 20:
            maior += 1
        case i if i < 10 :
            menor+= 1

print("Total de números: ",len(numeros))
print("Número máximo: ", max(numeros))
print("Número minimo: ", min(numeros))
print("Soma dos números: ",sum(numeros))
print("Média dos números: ",sum(numeros)/len(numeros))
print("Quantidade de números pares ",q_pares)
print("Quantidade de números impares ",q_impares)
print("Quantidade de números maiores que 20: ",maior)
print("Quantidade de números menores que 10: ",menor)


    