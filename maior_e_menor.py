numero = int(input('Digite a quantidade de números: '))

for i in range(numero):
    valor = int(input(f'Digite o número {i + 1}: '))
    if i == 0:
        maior = menor = valor
    else:
        if valor > maior:
            maior = valor
        if valor < menor:
            menor = valor

print(f'O maior número é: {maior}')
print(f'O menor número é: {menor}')
print(f'Soma dos números: {maior + menor}')