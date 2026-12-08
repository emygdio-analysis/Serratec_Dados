"""
Faça um exercício para leitura de dados de uma eleição

1- Candidato - X
2- Candidato - Y
3- Branco
0- Encerrar Votação

Qualquer opção diferente anulará o voto

No final deverá ser exibido o total de votos e o percentual de voto de todos candidatos.
"""

candidato_x = 0
candidato_y = 0
branco = 0
nulo = 0
while True :
    print("Eleição")
    print("""Para candidato x - digite 1
    Para candidato Y - digite 2
    Voto em Branco digite - 3
    Encerrar a Votação digite - 0""")
    candidato = int(input("Digite seu CAnditado: "))

    match candidato:
        case 1:
            candidato_x += 1
        case 2:
            candidato_y += 1
        case 3:
            branco += 1
        case 0:
            print("Encerrar votação")
            break
        case _:
            nulo += 1

total = candidato_x + candidato_y + branco + nulo
if total == 0 :
    print("Nenhum voto contado")    
else :    
    percen_x = (candidato_x/total) *100
    percen_y = (candidato_y/total) *100
    percen_bran = (branco/total) * 100
    percen_nulo = (nulo/total) * 100
    
    print(f"""Total de Votos:{total}
    Candidato X recebeu {candidato_x} votos {percen_x:.2f}%.
    Candidato Y recebeu {candidato_y} votos {percen_y:.2f}%.
    {branco} votos em Branco {percen_bran:.2f}%.
    {nulo} votos nulos {percen_nulo:.2f}%.""")    
