
# frase = 'O Python é uma linguagem de programação ' \
#     'multiparadigma. ' \
#     'Python foi criado por Guido van Rossum'
frase = 'aaooooooo                        '

i=0
quant_apareceu_mais_vezes = 0 
letra_que_apareceu_mais_vezes = ''
while i < len(frase):
    letra_atual = frase[i]

    # if letra_atual == ' ':
    #     i += 1
    #     continue
    
    quant_atual = frase.count(letra_atual)

    if quant_apareceu_mais_vezes < quant_atual and \
        letra_atual != ' ':
        quant_apareceu_mais_vezes = quant_atual
        letra_que_apareceu_mais_vezes = letra_atual
    
    i += 1

print(f'A letra que apareceu mais vezes foi "{letra_que_apareceu_mais_vezes}", {quant_apareceu_mais_vezes}')