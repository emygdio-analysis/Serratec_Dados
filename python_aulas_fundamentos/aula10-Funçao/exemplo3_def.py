def soma(a,b,c):
    #resultado = a+b+c
    return a+b+c

print(f"Resultado: {soma(20,40,10)}")


#Parâmetros nomeados
def cadastro(nome,idade):
    print(nome,idade)

cadastro(idade=20,nome="Roberto")


#Parâmetros com valor default
def saudar(nome="Visitante"):
    print(nome)

saudar()
saudar("Roni")

