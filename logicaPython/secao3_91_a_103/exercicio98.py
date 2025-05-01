"""
Calculo do primeiro dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF
multiplicando cada um dos valores por uma
contagem regressiva começando de 10

Ex.:  746.824.890-70 (746824890)
   10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0
   70  36 48 56 12 20 32 27 0

Somar todos os resultados: 
70+36+48+56+12+20+32+27+0 = 301
Multiplicar o resultado anterior por 10
301 * 10 = 3010
Obter o resto da divisão da conta anterior por 11
3010 % 11 = 7
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O primeiro dígito do CPF é 7

---------------------------
Calculo do segundo dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF,
MAIS O PRIMEIRO DIGITO,
multiplicando cada um dos valores por uma
contagem regressiva começando de 11

Ex.:  746.824.890-70 (7468248907)
   11 10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0  7 <-- PRIMEIRO DIGITO
   77 40 54 64 14 24 40 36  0 14

Somar todos os resultados:
77+40+54+64+14+24+40+36+0+14 = 363
Multiplicar o resultado anterior por 10
363 * 10 = 3630
Obter o resto da divisão da conta anterior por 11
3630 % 11 = 0
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O segundo dígito do CPF é 0
"""
indice_1 = 10
indice_2 = 11
soma_1 = 0
soma_2 = 0 

cpf = input('Seguindo esse formato: Ex(000.000.000.-00)\nDigite um CPF: ')
try:
    if len(cpf) == 14:
        cpf_primeiro_nove_numeros = cpf[:11].split('.')
        cpf_primeiro_nove_numeros = ''.join(cpf_primeiro_nove_numeros)
        cpf_primeiro_nove_numeros = cpf_primeiro_nove_numeros.strip()
        lista_primeros_nove_numero = list(cpf_primeiro_nove_numeros)
        for numero in lista_primeros_nove_numero:
            if numero.isdigit() and len(lista_primeros_nove_numero) == 9:
                numero_int_1 = int(numero)
                soma_1 += numero_int_1 * indice_1
                indice_1 -= 1
            else:
                print('CPF ínvalido!')
                break
        if numero.isdigit() and len(lista_primeros_nove_numero) == 9:    
            penultimo_numero = (soma_1 * 10) % 11
            penultimo_numero = penultimo_numero if penultimo_numero <=9 else 0
            if int(cpf[12]) == penultimo_numero:
                lista_primeiro_dez_numeros = lista_primeros_nove_numero.copy()
                lista_primeiro_dez_numeros.append(str(penultimo_numero))
                for numero in lista_primeiro_dez_numeros:
                    if numero.isdigit() and len(lista_primeiro_dez_numeros) == 10:
                        numero_int_2 = int(numero)
                        soma_2 += numero_int_2 * indice_2
                        indice_2 -= 1
                    else:
                        print('CPF ínvalido')
                        break
                if numero.isdigit() and len(lista_primeiro_dez_numeros) == 10:
                    ultimo_numero = (soma_2 * 10) % 11
                    ultimo_numero = ultimo_numero if ultimo_numero <=9 else 0
                    if int(cpf[-1]) == ultimo_numero:
                        print(f'CPF ({cpf}) válido, os dois últimos digitos são: "{penultimo_numero}{ultimo_numero}"')
            else:
                print('CPF ívalido!')
    else:
        print('CPF ínvalido!')
except AttributeError:
    print('CPF ínvalido!')
except:
    print('Erro desconhecido!')


