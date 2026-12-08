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

    
    