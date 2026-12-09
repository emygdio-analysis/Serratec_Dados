"""
6) Faça um programa para que leia a idade e o nome de um jogador de futebol.
Categorias:
De 10-17: categorias de base
18-40: profissional
acima de 40: master
abaixo de 10: escolinha
A resposta deverá ser conforme exemplo abaixo:
Entrada:
nome: João
idade: 30
Categoria: Profissional
"""
nome = input("Digite o nome: ")
idade = int(input("Digite sua idade: "))

if idade <= 0 :
    print("Entrada invalida")
else:

    match idade:
        case idade if idade < 10 :
            categoria= "Escolinha"
        case idade if idade <=17 :
            categoria= "Categorias de base"
        case idade if idade >=18 or idade <= 40:
            categoria = "Profissional"
        case idade if idade > 40 :
            categoria = "Master"
    

print(f"Nome:{nome}\nIdade:{idade}\nCategoria:{categoria}")

    
    