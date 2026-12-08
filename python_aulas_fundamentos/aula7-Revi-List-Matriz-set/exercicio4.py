"""
4)Ler uma lista com 4 notas, em seguida o programa deve exibir as notas e a média.

"""

nota1 = float(input("Digite sua primeira nota: "))
nota2 = float(input("Digite sua segunda nota: "))
nota3 = float(input("Digite sua terceira nota: "))
nota4 = float(input("Digite sua quarta nota: "))

notas = [nota1, nota2, nota3, nota4]
media = sum(notas) / 4

print(f"Suas notas foram, respectivamente:\n{nota1:.1f}, {nota2:.1f}, {nota3:.1f}, {nota4:.1f}\nE sua média foi:\n{media:.1f}")