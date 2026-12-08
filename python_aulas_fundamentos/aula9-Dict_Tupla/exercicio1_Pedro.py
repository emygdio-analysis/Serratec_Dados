numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

# Quantidade de elementos:

quantidade = len(numeros)

print("Quantidade de elementos:", quantidade)

# Maior número:

maior = max(numeros)

print("Maior número:", maior)

# Menor número:

menor = min(numeros)

print("Menor número:", menor)

# Soma:

soma = sum(numeros)

print("Soma:", soma)

# Média

media = sum(numeros) / len(numeros)

print("Média:", media)

# Quantidade de pares:

quantidade_pares = 0

for numero in numeros:
    
    if numero % 2 == 0:
        
        quantidade_pares += 1

print("Quantidade de pares:", quantidade_pares)

# Quantidade de impares:

quantidade_impares = 0

for numero in numeros: 

    if numero % 2 != 0:

        quantidade_impares += 1

print("Quantidade de impares:", quantidade_impares)

# Quantidade de números maiores que 20:

maiores_20 = 0

for numero in numeros:

    if numero > 20:

        maiores_20 += 1

print("Números maiores que 20:", maiores_20)

# Quantidade de números menores que 10:

maiores_10 = 0

for numero in numeros:

    if numero > 10:

        maiores_10 += 1

print("Números maiores que 10:", maiores_10)