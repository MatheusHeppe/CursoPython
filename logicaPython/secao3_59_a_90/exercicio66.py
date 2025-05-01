#Calculadora
import os

continuar = True
while continuar:
    operador_valido = False
    os.system('cls')
    n1 = input('Digite o primeiro número: ')
    n2 = input('Digite o segundo número: ')

    try:
        while operador_valido == False:
            operador = input('Escolha um operador \
(+), (-), (*), (/). (**), (%) : ')
            os.system('cls')

            n1_int = float(n1)
            n2_int = float(n2)
            resultado = 0
            if operador == '+':
                resultado = n1_int + n2_int
                operador_valido = True
                print(f'{n1} + {n2} = {resultado:.2f}')
            elif operador == '-':
                resultado = n1_int - n2_int
                operador_valido = True
                print(f'{n1} - {n2} = {resultado:.2f}')
            elif operador == '*':
                resultado = n1_int * n2_int
                operador_valido = True
                print(f'{n1} * {n2} = {resultado:.2f}')
            elif operador == '/':
                resultado = n1_int / n2_int
                operador_valido = True
                print(f'{n1} / {n2} = {resultado:.2f}')
            elif operador == '**':
                resultado = n1_int ** n2_int
                operador_valido = True
                print(f'{n1} ** {n2} = {resultado:.2f}')
            elif operador == '%':
                resultado = n1_int % n2_int
                operador_valido = True
                print(f'{n1} % {n2} = {resultado:.2f}')
            else:
                os.system('cls')
                operador_valido = False
                print('Escolha um operador valido')
    except:
        os.system('cls')
        print('Digite um número!')

    sair_continuar = None
    while sair_continuar != 's' and sair_continuar != 'c':
        sair_continuar = input('"[c]ontinuar" ou "[s]air": ').lower()
        os.system('cls')
        if sair_continuar == 's':
            continuar = False
        elif sair_continuar == 'c':
            continuar = True
        else:
            print('Aceito somente "c" para continuar ou "s" para sair!')
