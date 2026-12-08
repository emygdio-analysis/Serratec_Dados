print("---------------")
print("Calculo de IMC")
print("---------------")

peso = float(input("Digite o seu peso: "))
altura = float(input("Digite sua altura: "))

if peso <= 0 or altura <= 0 :
      print("Entrada invalida")

else:

    imc = peso/(altura**2)

    match imc :
    
        case imc if imc >= 40 :
            print("Obesidade Classe III ")
    
        case imc if imc >= 35 and imc < 40 :
            print("Obesidade Classe II")
    
        case imc if imc >= 30 and imc < 35 :
            print("Obesidade CLasse I")
    
        case imc if imc >= 25 and imc < 30 :
            print("Excesso de peso")

        case imc if imc >= 18.5 and imc < 25 :
            print("Normal")

        case imc if imc < 18.5 :
            print("Abaixo do peso Normal")

print(f"Seu IMC é {imc:.2f}")





    