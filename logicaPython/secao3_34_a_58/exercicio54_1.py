"""
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número
inteiro, informe que não é um número inteiro.
"""
numero = input('Digitar um número inteiro: ')
try:
    numero_int = int(numero)
    if numero_int % 2 == 0:
        print(f'Esse número {numero_int} é (Par)')
    else:
        print(f'Esse número {numero_int} é (Impar)')
except:
    print('Não é um número inteiro')
