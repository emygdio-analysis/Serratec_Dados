"""
Peça o nome de uma pessoa e 4 notas de 0 a 10.
Calcule a média e exiba o nome, a média com uma casa decimal e a situação.
A partir de 7 , a pessoa está aprovada. Entre 5 e menos de 7 , está de recuperação.
Abaixo de 5 , está reporovada. Para este exercício, considere que as notas são digitadas.
"""


notas = []

while True :
    try :
        nome = input("Qual o seu nome? ")  
        if nome.strip() =="" :
            raise ValueError("O nome não pode ficar vazio!")
        #if nome == float :
            #raise ValueError("O nome não pode conter números")
        for i in range (4):
            nota = float(input("Qual a sua nota? "))      
            if nota < 0 :
                raise ValueError("A nota não pode ser menor que 0")
            if nota > 10:
                raise ValueError("A nota não pode ser maior que 10")
            notas.append(nota)

    except  ValueError as erro:
        print(f"Erro:{erro}\n")
        continue

    while True:
        try:
            opcao = input("Deseja digitar outra notas? (S/N): ").upper()

            if opcao not in ["S", "N"]:
                raise ValueError("Digite apenas S ou N!")

            break

        except ValueError as erro:
            print("Erro:", erro)

    if opcao == "N":
        break

media = sum(notas)/len(notas)

print(f"Aluno: {nome}")

match media :
    case media if media >= 7:
        print(f"Aluno Aprovado. Com média {media:.1f}. ")
    case media if media < 7 and media >= 5 :
        print(f"Aluno está de recuperação. Com média {media:.1f}. ")
    case media if media < 5 :
        print(f"Aluno reprovado. Com média {media:.1f} ")
    

#print(media)
#print(notas)