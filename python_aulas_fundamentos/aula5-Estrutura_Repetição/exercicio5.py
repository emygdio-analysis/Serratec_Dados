"""
5)Peça uma palavra ao usuário e conte quantas vogais ela possui.
"""

palavra = input("Digite uma palavra: ")

vogais = "aeiouáéíóúâêîôûãõà"
contador = 0

for letra in palavra.lower():
    if letra in vogais:
        contador += 1

print(f"A palavra '{palavra}' possui {contador} vogais.")