a = {1,2,3,4}
b = {3,4,5,6}

print(a | b) #une sem repetir valores
print(a.union(b))

print(b-a) 
print(b.difference(a))

print(a&b)
print(a.intersection(b))

print(a^b)
print(a.symmetric_difference)

print(a<=b) #Verifica se todos elementos de a estão em b
print(a.issubset(b))

print(a>=b) # Verifica se todos os elementos de b está contido em a
print(a.issuperset(b))



"""
print(a | b) #une sem repetir valores
print(a.union(b)) #une sem repetir valores repetidos
print(a-b) #retorna os valores que não estão presentes no B
print(b-a) #retorna os valores que não estão presentes no A
print(b.difference(a)) #faz o mesmo comando
print(a&b) #valores iguais entre A e B
print(a.intersection(b)) #valores iguais entre A e B

"""