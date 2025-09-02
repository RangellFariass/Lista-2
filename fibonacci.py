numero1 = 0
numero2 = 1

while True:
    print(f'Fibonacci: {numero1}')
    proximo = numero1 + numero2
    numero1 = numero2
    numero2 = proximo
    
    if numero1 > 500:
        break