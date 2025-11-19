# Peça a quantidade q (q>0). Leia q inteiros e armazene em uma lista.
# Exiba: maior, menor, média com 2 casas, quantos pares e quantos ímpares.
# Ex.: [5, 2, 9, 2] → maior=9, menor=2, média=4.50, pares=2, ímpares=2.



numeros = []
quantidade = int(input("Quantos números você deseja adicionar? "))

for i in range(quantidade):
    numero = int(input("Digite o número inteiro: "))
    numeros.append(numero)

par = []
impar = []
for numero in numeros:
    if numero % 2 == 0:
        par.append(numero)
    else:
        impar.append(numero)

print(f"O maior número da lista é: {max(numeros)}") 

print(f"O menor número da lista é: {min(numeros)}") 

print(f"A média da lista é: {sum(numeros) / len(numeros):.2f}") 

print(f"A quantidade de números pares são: {len(par)}")

print(f"A quantidade de números impares são: {len(impar)}")






