"""
O Try é um comando que evita que o programa crache 
"""

# tratamento de erros com try-except

while True:
    try:
        num = int(input('Número: '))
        if (num) < 0:
            break
    except ValueError:
        print('Entrada Inválida! Por favor digite um Número')

