# paises = ["Brasil", "Argentina", "Chile", "Colômbia", "Peru"]
# pais = input ("Digite o país que será removido: ").capitalize()

# paises.remove(pais)
# print(paises)

#outra forma, com if, mais completo:
paises = [ "Brasil", "Estados Unidos", "China", "Chile", "Bolivia"]
pais = input("Insira o país que sera removido da lista: ")

if pais in paises: #if pais.lower() in [p.lower() for p in paises]:
    paises.remove(pais)
    print(f"O país {pais} foi removido da lista.")
else:
    print("O país informado não está na lista.")


#outro modo:
import unicodedata

paises = ['Brasil', 'Estados Unidos', 'China', 'Bolívia']

print(paises)

pais = input("Insira o país que será removido da lista: ").title() # converte para primeira letra maiúscula, resto minusculo

for i in paises:
    
    if i == pais:
        
        paises.remove(pais.title())

        break

else:
    print("País não encontrado.")

print(paises)


paises = ["Brasil", "Estado Unidos", "China", "Chile", "Bolívia"]
print (paises)
pais = input("Insira o pais que será removido da lista: ")

for i in paises:
    if i.upper() == pais.upper():
        paises.remove(pais)
        break
else:    
    print ("país nao encontrado")
print(paises)