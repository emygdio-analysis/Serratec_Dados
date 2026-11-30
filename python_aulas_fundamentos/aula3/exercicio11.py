"""
11) Faça um algoritmo que leia a idade de uma pessoa e de acordo com a idade exiba a seguintes mensagens:
Menor que 16 anos - não pode votar
Entre 16 e 18 anos e maior que 70 anos - voto opcional
Entre 18 e 70 anos - voto obrigatório
"""

idade = int(input("Qual a sua idade? "))

if idade <= 0 :
    print("Entrada inválida")

else:

    match idade :
        case idade if idade >= 18 and idade <= 70:
            print("Voto obrigatório")

        case idade if idade >=16 or idade > 70 :
            print("Voto Opcional")

        case idade if idade < 16 :
            print("Não pode Votar")

            