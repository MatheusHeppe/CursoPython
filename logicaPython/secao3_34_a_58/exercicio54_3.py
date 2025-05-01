
"""
Faça um programa que peça o primeiro nome do usuário. Se o nome tiver 4 letras ou 
menos escreva "Seu nome é curto"; se tiver entre 5 e 6 letras, escreva 
"Seu nome é normal"; maior que 6 escreva "Seu nome é muito grande". 
"""

nome = input('Digite seu primeiro nome: ')
quant_letra = len(nome)
if nome and quant_letra > 1:
    if quant_letra <= 4:
        print(f'Seu nome "{nome}" é curto, ele contem {quant_letra} letras')
    elif quant_letra >= 5 and quant_letra <= 6:
        print(f'Seu nome "{nome}" é normal, ele contem {quant_letra} letras')
    elif quant_letra > 6:
        print(f'Seu nome "{nome}" é muito grande, ele contem {quant_letra} letras')
else:
    print('Valor inválido')
