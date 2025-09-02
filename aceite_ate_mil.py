numero = int(input('Digite quantos números quer informar: '))

for i in range(numero):
    while True:
        valor = int(input(f'Digite o número {i + 1} entre 0 e 1000: '))
        if 0 <= valor <= 1000:
            break 
        print('Número inválido!')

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
