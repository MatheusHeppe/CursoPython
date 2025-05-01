import os

numero = 1
lista_numeros = []

def multiplicacao(*args):
    resultado = 1
    for numeros in args:
        resultado *= int(numeros)
    return resultado


while numero:
    numero = input(f'Para encerrar pressione "Enter"\n{lista_numeros}\nDigite um numero inteiro para multiplicação:')
    os.system('cls')
    if numero.isdigit() and numero != '0':
        lista_numeros += numero
    else:
        if not numero.isdigit() and numero != '':
            print('Digite um número!')
        elif numero == '0':
            print('Qualquer número multiplicado por zero é igual a zero!')

if len(lista_numeros) >= 2:
    resultado_multi = multiplicacao(*lista_numeros)
    par_impar = resultado_multi % 2 == 0
    if par_impar == True:
        print(f'{lista_numeros}\nO resultado da multiplicação é {resultado_multi} e o resultado é (Par)')
    else:
        print(f'{lista_numeros}\nO resultado da multiplicação é ({resultado_multi}) e o resultado é (Impar)')
else:
    print('Não foi possivel realizar a multiplicação!')



