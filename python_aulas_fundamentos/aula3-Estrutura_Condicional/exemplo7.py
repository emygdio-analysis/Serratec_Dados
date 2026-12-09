#informe: 
#Menor de 12 anos - Criança
#de 12-17 anos - Adolescente
#18 anos ou mais - Adulto

idade = int(input("Qual a sua idade ? "))

match idade :
    case idade if idade >=18:
        print("Adulto")
    case idade if idade >=12 and idade<=17:
        print("Adolescente")
    case idade if idade < 12:
        print("Criança")
        
            

