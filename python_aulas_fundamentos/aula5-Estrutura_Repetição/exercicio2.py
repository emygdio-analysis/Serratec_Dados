"""
2)Leia a idade de uma determinada quantidade de pessoas que também deverá ser informada pelo usuário e diga no final quantos são de maior e menor idade.
"""

qtd_pessoas = int(input("Digite a quantidade de pessoas: "))

maiores = 0
menores = 0
contador = 0

while contador < qtd_pessoas:
    idade = int(input(f"Digite a idade da {contador + 1}ª pessoa: "))

    if idade >= 18:
        maiores += 1
    else:
        menores += 1

    contador += 1

print(f"Total de maiores de idade: {maiores}")
print(f"Total de menores de idade: {menores}")