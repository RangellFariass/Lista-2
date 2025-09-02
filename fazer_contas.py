print('Operação - Adição!')
print('')

numero1 = int(input('Digite um número: '))
numero2 = int(input('Digite outro número: '))

resultado = numero1 + numero2
print(f'{numero1} + {numero2} = {resultado}')

while True:
    print('')
    pergunta = input('Deseja fazer outra adição? (s ou n): ')
    print('Resposta:', pergunta)
    if pergunta.lower() == 's':
        print('')
        numero1 = int(input('Digite um número: '))
        numero2 = int(input('Digite outro número: '))
        print('')
        resultado = numero1 + numero2
        print(f'{numero1} + {numero2} = {resultado}')
    else: 
        print('Operação finalizada.')
        break
