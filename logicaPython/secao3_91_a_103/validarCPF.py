
import re
import os


indice_1 = 10
indice_2 = 11
soma_1 = 0
soma_2 = 0 

cpf = input('Seguindo esse formato: Ex(000.000.000.-00)\nDigite um CPF: ')
try:
    if len(cpf) == 14:
        cpf_semponto_traco = re.sub(r'[^0-9]','',cpf)
        if cpf_semponto_traco != cpf_semponto_traco[0] * len(cpf_semponto_traco):
            cpf_primeiro_nove_numeros = cpf_semponto_traco[:9]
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
                if int(cpf[-2]) == penultimo_numero:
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
                            os.system('cls')
                            print(f'CPF ({cpf}) é válido, os dois últimos digitos são: "{penultimo_numero}{ultimo_numero}"')
            else:
                print('CPF ívalido!')
        else:
            print('CPF ívalido!')
    else:
        print('CPF ínvalido!')
except AttributeError:
    print('CPF ínvalido!')
except:
    print('Erro desconhecido!')


