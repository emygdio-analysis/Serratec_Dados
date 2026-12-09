#zip - Combina duas listas .

nomes = ['Carlos','Adriano','Maria']
idades = [11,21,45]
dicionario = dict(zip(nomes,idades)) #dict- transformar em dicionario || Uniao de listas
tupla = tuple(zip(nomes,idades)) # tuple - transformar em tupla
lista = list(zip(nomes,idades)) # list - transformar em lista
print(dicionario)