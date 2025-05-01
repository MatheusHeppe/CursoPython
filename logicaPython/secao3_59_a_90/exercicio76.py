import re

"""
Faça um jogo para o usuário adivinhar qual
a palavra secreta.
- Você vai propor uma palavra secreta
qualquer e vai dar a possibilidade para
o usuário digitar apenas uma letra.
- Quando o usuário digitar uma letra, você 
vai conferir se a letra digitada está
na palavra secreta.
    - Se a letra digitada estiver na
    palavra secreta; exiba a letra;
    - Se a letra digitada não estiver
    na palavra secreta; exiba *.
Faça a contagem de tentativas do seu
usuário.
"""
"""
exemplo MAtheus
import os
palavra_secreta = input('Escolha uma palavra secreta: ')
os.system('cls')
palavra_memoria = ''
tentativas = 0
sair = True
letras_digitadas = ''
for i in range(len(palavra_secreta)):
    palavra_memoria += str(i)

while sair:
    tentativas += 1
    letra = input('Digite uma letra: ')
    if len(letra) <= 1:
        letras_digitadas += '-'+letra
        os.system('cls')
        if letra in palavra_secreta:
            posi = palavra_secreta.find(letra)
            for j in range(len(palavra_secreta)):
                if letra == palavra_secreta[j]:
                    palavra_memoria = palavra_memoria.replace(str(j),letra)
        else:
            print('Essa letra não comtem!')
        exibir_palavra_memoria = palavra_memoria
        for k in range(len(palavra_secreta)):
            exibir_palavra_memoria = exibir_palavra_memoria.replace(str(k),'*')
        print(letras_digitadas)
        print(f'A palavra secreta : "{exibir_palavra_memoria}"-(Tentativas={tentativas})')
        if exibir_palavra_memoria == palavra_secreta:
            sair = False
    else:
        print('Digite apenas uma letra!')
        
"""
# Exemplo professor
import os

palavra_secreta = 'perfume'
letras_acertadas = ''
numero_tentativas = 0

while True:
    letra_digitada = input('Digite uma letra: ')
    numero_tentativas += 1

    if len(letra_digitada) > 1:
        print('Digite apenas uma letra.')
        continue

    if letra_digitada in palavra_secreta:
        letras_acertadas += letra_digitada

    palavra_formada = ''
    for letra_secreta in palavra_secreta:
        if letra_secreta in letras_acertadas:
            palavra_formada += letra_secreta
        else:
            palavra_formada += '*'

    print('Palavra formada:', palavra_formada)

    if palavra_formada == palavra_secreta:
        os.system('cls')
        print('VOCÊ GANHOU!! PARABÉNS!')
        print('A palavra era', palavra_secreta)
        print('Tentativas:', numero_tentativas)
        letras_acertadas = ''
        numero_tentativas = 0



        
    
        
        




