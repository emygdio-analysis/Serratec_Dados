#resolver e aplicar o upper e lower



produtos = []
quantidades = []
total_estoque = 0
resposta = "s"
contador = 0;
parar = True;

while parar != False:
    if resposta != "n" or resposta != "N":
        try:
            produtos.append(input("Digite o produto que deseja adicionar: ")) 
            if produtos[contador] == " ":
                raise ValueError("Valores vazios não são aceitos")   
            quantidades.append(int(input(f"Digite a quantidade do produto:")))
            if quantidades[contador] <= 0:
                raise ValueError("A quantidade não pode ser zero ou negativa") 
            elif quantidades >= 1000:
                raise ValueError("A quantidade não pode ser maior que 1000") 
            elif quantidades == " ":
                raise ValueError("A quantidade não pode ser vazia") 
            else:
                print(f"Cadastrado com sucesso! {produtos[contador]} e {quantidades[contador]} unidades")
        except  ValueError as erro:
            if "invalid literal for int()" in str(erro):
               print("")
            else:
                print("Erro:", erro)
    
        contador += 1
    else:
        parar == False;
    
#printar todo o estoque
for i in range(produtos):
    print(f"Produto: {produtos[i]}\n Quantidade: {quantidades[i]}")
    
#printar o total do estoque
for quantidade in range(quantidades):
    total_estoque = total_estoque + quantidade
    
print(f"Total de produtos em estoque é de {total_estoque}")