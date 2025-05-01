# Exercício - Lista de tarefas com desfazer e refazer
# Música para codar =)
# Everybody wants to rule the world - Tears for fears
# todo = [] -> lista de tarefas
# todo = ['fazer café'] -> Adicionar fazer café
# todo = ['fazer café', 'caminhar'] -> Adicionar caminhar
# desfazer = ['fazer café',] -> Refazer ['caminhar']
# desfazer = [] -> Refazer ['caminhar', 'fazer café']
# refazer = todo ['fazer café']
# refazer = todo ['fazer café', 'caminhar']
import os

def lista(lista):
    print('TAREFAS:')
    print(*lista, sep='\n')
    

def refazer(lista,lista_refazer):
    lista.append(lista_refazer[-1])
    lista_refazer.pop(-1)
    return

def desfazer(lista,lista_desfazer = []):
    remover_ultima_tarefa = lista.pop(-1)
    lista_desfazer.append(remover_ultima_tarefa)
    return 


lista_tarefas = []
lista_memoria = []
while True:
    print('\nComandos: listar, desfazer, refazer, clear')
    tarefa_comando = input('Digite uma tarefa ou comando:')
    if tarefa_comando == 'listar':
        lista(lista_tarefas)
    elif tarefa_comando == 'desfazer':
        if len(lista_tarefas) > 0:
            desfazer(lista_tarefas,lista_memoria)  
        else:
            print('Nenhuma tarefa para desfazer')
        lista(lista_tarefas)
    elif tarefa_comando == 'refazer':
        if len(lista_memoria) > 0:
            refazer(lista_tarefas,lista_memoria) 
        else:
            print('Nenhuma tarefa para refazer')
        lista(lista_tarefas)
    elif tarefa_comando == 'clear':
        os.system('cls')
    else:
        lista_tarefas.append(tarefa_comando)
        lista(lista_tarefas)
