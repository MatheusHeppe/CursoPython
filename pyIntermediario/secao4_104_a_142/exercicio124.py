# Exercício - sistema de perguntas e respostas

import os

perguntas = [
    {
        'Pergunta': 'Quanto é 2+2?',
        'Opções': ['1', '3', '4', '5'],
        'Resposta': '4',
    },
    {
        'Pergunta': 'Quanto é 5*5?',
        'Opções': ['25', '55', '10', '51'],
        'Resposta': '25',
    },
    {
        'Pergunta': 'Quanto é 10/2?',
        'Opções': ['4', '5', '2', '1'],
        'Resposta': '5',
    },
]
 
resposta = True
acerto = 0
respondido = ''

def exibir_perguntas_alternativas(indice):
    print(perguntas[indice]['Pergunta']+'\n')
    
    for identificador, alternativa in enumerate(perguntas[indice]['Opções']):
        print(f'{identificador}) {alternativa}')

for i in range(len(perguntas)):
    resposta = True
    exibir_perguntas_alternativas(i)
    
    while resposta:
        resposta = input('Escolha uma opção: ')
        
        if resposta.isdigit():
            
            if resposta in '0123':
                os.system('cls')
                
                for identificador, alternativa in enumerate(perguntas[i]['Opções']):
                    
                    if identificador == int(resposta):
                        
                        if perguntas[i]['Resposta'] == alternativa:
                            acerto +=1
                            print('Acertou!')
                        else:
                            print('Errou!')
                        resposta = False
                        
            else:
                os.system('cls')
                print('Escolha números de 1 a 4!')
                exibir_perguntas_alternativas(i)
                resposta = True

        else:
            os.system('cls')
            print('Somente números de 1 a 4!')
            exibir_perguntas_alternativas(i)
            resposta = True

print(f'Você acertou {acerto} de {len(perguntas)} perguntas!')
        

