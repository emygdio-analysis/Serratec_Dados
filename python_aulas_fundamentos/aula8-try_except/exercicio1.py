"""
Exercício
1)Crie um programa em Python que solicite ao usuário que digite uma temperatura em graus Celsius.
O programa deverá validar os dados digitados e apresentar mensagens diferentes conforme as condições abaixo.

Tratamento das exceptions
O programa deve aceitar apenas números inteiros.
    Se o usuário digitar uma temperatura menor que -50, deverá apresentar um erro.
    Se o usuário digitar uma temperatura maior que 60, deverá apresentar um erro.
    Se o usuário digitar letras ou caracteres inválidos, deverá apresentar uma mensagem informando que  somente números são permitidos.
Se a temperatura estiver entre -50 e 60, deverá exibir: "Temperatura válida!".
Utilize raise para lançar uma exceção quando a temperatura estiver fora dos limites permitidos.
Utilize try/except para tratar os erros.
"""

try:
    temp = int(input("Digite a temperatura: "))
    if temp < -50 or temp >60:
        if temp <-50:
            print ("Temperatura abaixo de -50°C")
        elif temp >60:
            print ("Temperatura acima de 60°C")
            
        raise ValueError ("Digite uma temperatura válida (entre -50°C e 60°C)")

    print (f"Temperatura: {temp}°C")
    print ("temperatura válida")
except ValueError as erro :
    if "invalid literal for int()" in str(erro):
        print ("temperatura deve ser número")
    else:
        print ("Erro:", erro)



