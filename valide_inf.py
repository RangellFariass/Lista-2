while True:
    nome = input("Digite seu nome mais de três caracteres: ")
    if len(nome) > 3:
        break
    print("Nome inválido! Deve ter mais de três caracteres.")

while True:
    idade = int(input("Digite sua idade 0 a 150: "))
    if 0 <= idade <= 150:
        break
    print("Idade inválida! Deve estar entre 0 e 150.")

while True:
    salario = float(input("Digite seu salário (maior que 0): "))
    if salario > 0:
        break
    print("Salário inválido! Deve ser maior que 0.")

while True:
    sexo = input("Digite seu sexo ('f' ou 'm'): ").lower()
    if sexo in ['f', 'm']:
        break
    print("Sexo inválido! Digite 'f' ou 'm'.")

while True:
    estado_civil = input("Digite seu estado civil ('s', 'c', 'v', 'd'): ").lower()
    if estado_civil in ['s', 'c', 'v', 'd']:
        break
    print("Estado civil inválido! Digite 's', 'c', 'v' ou 'd'.")

print(f"Nome: {nome}")
print(f"Idade: {idade}")
print(f"Salário: {salario}")
print(f"Sexo: {sexo}")
print(f"Estado Civil: {estado_civil}")
