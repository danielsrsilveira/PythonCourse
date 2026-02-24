nome = 'Universidade Nerd'
lista = [1, 3, 5, 7, 9, 11, 13]
numeros = range(1, 10)

for letra in nome:
    print(letra)

for numero in lista:
    print(numero)

for numero in range(1, 10):
    print(numero)

"""
Enumerate:

"""

for valor in enumerate(nome):
    print(valor[1])

qtd = int(input('Quantas vezes esse loop deve rodar? '))
soma = 0

for n in range(1, qtd+1):
    num = int(input(f'Informe o {n}/{qtd} valor: '))
    soma = soma + num
print(f'A soma é {soma}')