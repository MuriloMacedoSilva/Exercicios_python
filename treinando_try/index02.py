
continuar = True

while continuar:
    try:
        n1 = int(input('Número 1: '))
        n2 = int(input('Número 2: '))
        div = n1/n2
        print(f'a divisão entre {n1} e {n2} é: {div}')
    except ZeroDivisionError:
        print('Divisão por ZERO!')
    except ValueError:
        print('Use apenas Numeros')
    finally:
        teste = (input('Continuar? y/n  '))
        if teste != "y":
            continuar = False


