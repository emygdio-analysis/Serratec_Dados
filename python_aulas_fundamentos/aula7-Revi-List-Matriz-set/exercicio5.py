"""
5)Faça um programa que receba a temperatura média de cada mês do ano e 
armazene-as em uma lista. Em seguida, calcule a média anual das temperaturas e
mostre a média calculada juntamente com todas as temperaturas acima da média anual, e em 
que mês elas ocorreram (mostrar o mês por extenso: 1 – Janeiro, 2 – Fevereiro, . . . ).
"""

temperaturas = [] #Recebe temperaturas

meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto",
    "Setembro", "Outubro", "Novembro", "Dezembro"]

#Receber as temperaturas

for i in range(12):

    temperatura = float(input(f"Digite a temperatura de {meses[i]}: ")) #Atribui o valor a temperaturas mas mostra o mês
    
    temperaturas.append(temperatura)

#Calcula a média
media = sum(temperaturas) / len(temperaturas)

print(f"A média anual foi: {media:.1f}°C")

#Identifica temperatura acima da média

for i in range(12):
    
    if temperaturas[i] > media:

        print(f"{meses[i]}: {temperaturas[i]:.1f}°C")


