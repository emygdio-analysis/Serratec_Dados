"""
2) Criar um algoritmo que receba quatro notas e calcule a média. Se a média for maior que 7 deverá ser exibida a mensagem aprovadocaso contrário deverá ser exibida a mensagem reprovado.
"""
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))

if (nota1 > 10 or nota1 < 0) or (nota2 > 10 or nota2 < 0) or (nota3 > 10 or nota3 < 0) or (nota4 > 10 or nota4 < 0) :
    print("Entrada Ivalida")

else: 
    media = (nota1 + nota2 + nota3 + nota4)/4

    if media >= 7:
        print(f"Média: {media}. Aprovado")
    else:
        print(f"Média: {media}. Reprovado")