#Criar um algoritmo que leia uma idade e caso o usuário
#digite letra, idades negativas e acima 130
import traceback
try :
    idade = int(input("Digite uma idade: "))
    print("Idade correta")

    #if idade if idade > 130 or idade < 0
    raise ValueError("Idade deve ser entre 0 e 130 ")
        
except ValueError :
    traceback.print_exc()#mostra a pilha de erro/caminho
    print("Entrada invalida, não pode letra")
except ZeroDivisionError:
    print("Entrada invalida, nao pode zero ")
except Exception :
    print("Ocorreu um erro inerperado!")



#Criar um algoritmo que leia uma idade e caso o usuário
#digite letra, idades negativas e acima 130
import traceback
try:
    idade = int(input("Digite a idade:"))
    if idade < 0  or idade > 130:
         raise ValueError("Idade deve ser entre 0 e 130!")
    print("idade correta!")
    print("Continuando programa......")
except ValueError as erro:
     print("Erro:", erro)
     #traceback.print_exc()



#Criar um algoritmo que leia uma idade e caso o usuário
#digite letra, idades negativas e acima 130
import traceback
try:
    idade = int(input("Digite a idade:"))
    if idade < 0  or idade > 130:
         raise ValueError("Idade deve ser entre 0 e 130!")
    print("idade correta!")
    print("Continuando programa......")
except ValueError as erro:
     if "invalid literal for int()" in str(erro):
         print("Você digitou um caracter")
     else:
        print("Erro:", erro)
               
     #traceback.print_exc()